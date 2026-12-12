"""Kare kare görüntü: Ken Burns arka plan + karakter katmanı + zarf tabanlı ağız animasyonu.

GPU gerekmez (Pillow + numpy). Kareler doğrudan ffmpeg'e borulanır; altyazılar (ASS)
ve miks ses aynı geçişte eklenir.
"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from . import assets
from .common import FPS, H, SR, W, PipelineError, log

LAYOUT = {
    # (karakter yüksekliği, x merkezi, alt kenar)
    "single_wide": [(1240, 540, 1920 + 40)],
    "single_close": [(1640, 540, 1920 + 170)],
    "duo_wide": [(1060, 800, 1920 + 40), (1320, 330, 1920 + 120)],  # [arka/sağ, ön/sol]
    "cta": [(1500, 540, 1920 + 260)],
}


class CharLayer:
    def __init__(self, name: str, height: int, rig: dict):
        im = assets.character(name)
        s = height / im.height
        self.img = im.resize((round(im.width * s), height), Image.LANCZOS)
        r = rig.get(name) or rig.get(assets.ascii_name(name)) or {}
        m = r.get("mouth")
        self.mouth = (m[0] * s, m[1] * s, m[2] * s) if m else None
        self.skin = tuple(r.get("mouth_color", [70, 22, 26]))


def _vignette(strength: float) -> Image.Image:
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    v = np.clip(1 - strength * np.clip(d - 0.55, 0, None) ** 1.6, 0, 1)
    return Image.fromarray((v * 255).astype(np.uint8), "L")


def _envelope(audio: np.ndarray) -> np.ndarray:
    hop = SR // FPS
    n = len(audio) // hop + 1
    a = np.pad(audio, (0, n * hop - len(audio)))
    rms = np.sqrt((a.reshape(n, hop) ** 2).mean(axis=1))
    rms = rms / (np.percentile(rms, 95) + 1e-6)
    sm = np.zeros_like(rms)
    v = 0.0
    for i, x in enumerate(rms):  # hızlı açılma, yumuşak kapanma
        v = x if x > v else v * 0.55 + x * 0.45
        sm[i] = v
    return np.clip(sm, 0, 1.2)


def _draw_mouth(img: Image.Image, mouth: tuple, open_: float, color: tuple) -> Image.Image:
    if open_ < 0.12:
        return img
    x, y, w = mouth
    w2 = w * (0.75 + 0.25 * open_)
    h = w * 0.85 * min(open_, 1.0)
    im = img.copy()
    d = ImageDraw.Draw(im)
    box = [x - w2 / 2, y - h * 0.35, x + w2 / 2, y + h * 0.65]
    d.ellipse(box, fill=color + (255,), outline=(40, 12, 14, 255), width=max(2, int(w * 0.06)))
    if h > w * 0.35:  # dil
        tb = [x - w2 * 0.3, y + h * 0.25, x + w2 * 0.3, y + h * 0.62]
        d.ellipse(tb, fill=(196, 92, 96, 255))
    if h > w * 0.3:  # üst dişler
        d.rectangle([x - w2 * 0.28, y - h * 0.3, x + w2 * 0.28, y - h * 0.18], fill=(250, 246, 240, 255))
    return im


def render(plan: dict, ass: Path, audio: Path, out: Path) -> None:
    total = plan["total"]
    n_frames = int(math.ceil(total * FPS))
    import os
    if os.environ.get("ANNE_PREVIEW_SEC"):  # hızlı önizleme
        n_frames = min(n_frames, int(float(os.environ["ANNE_PREVIEW_SEC"]) * FPS))
    rig = assets.rig()
    bgs: dict[str, Image.Image] = {}
    layers: dict[tuple, CharLayer] = {}
    vig_soft, vig_hard = _vignette(0.55), _vignette(1.1)
    envs = {L["id"]: _envelope(L["audio"]) for L in plan["lines"]}

    def layer(name: str, h: int) -> CharLayer:
        k = (name, h)
        if k not in layers:
            layers[k] = CharLayer(name, h, rig)
        return layers[k]

    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", str(audio), "-vf", f"ass={ass.as_posix()}", "-c:v", "libx264", "-preset", "medium",
           "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
           "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    log.info("render: %d kare (%.1f sn)", n_frames, total)
    try:
        for f in range(n_frames):
            t = f / FPS
            sh = next(s for s in plan["shots"] if s["t0"] <= t < s["t1"] or s is plan["shots"][-1])
            p = (t - sh["t0"]) / max(0.01, sh["t1"] - sh["t0"])
            pe = p * p * (3 - 2 * p)
            # arka plan Ken Burns
            if sh["bg"] not in bgs:
                bgs[sh["bg"]] = assets.background(sh["bg"]).resize((W, H), Image.LANCZOS)
            bg = bgs[sh["bg"]]
            z = max(1.015, sh["kb"][0] + (sh["kb"][1] - sh["kb"][0]) * pe)
            if f < 4 and sh is plan["shots"][0]:
                z += 0.04 * (4 - f)  # açılışta mini punch
            px = sh["pan"][0] + (sh["pan"][1] - sh["pan"][0]) * pe
            cw, ch = W / z, H / z
            cx = W / 2 + px * W
            shake = (0, 0)
            speaking = None
            for L in plan["lines"]:
                if L["t0"] <= t < L["t0"] + L["dur"]:
                    speaking = L
            if speaking and speaking.get("shake"):
                e = envs[speaking["id"]][min(len(envs[speaking["id"]]) - 1, int((t - speaking["t0"]) * FPS))]
                shake = (8 * e * math.sin(t * 61), 6 * e * math.cos(t * 47))
            x0 = min(max(cx - cw / 2 + shake[0], 0), W - cw)
            y0 = min(max(H / 2 - ch / 2 + shake[1], 0), H - ch)
            box = (x0, y0, x0 + cw, y0 + ch)
            frame = bg.resize((W, H), Image.BILINEAR, box=box).convert("RGBA")
            if sh.get("layout") == "cta":
                frame = frame.filter(ImageFilter.GaussianBlur(6))
            # karakterler
            for slot, who in enumerate(sh["cast"]):
                hgt, xc, bottom = LAYOUT[sh["layout"]][slot]
                expr = plan["expr_at"](who, t, sh)
                if expr is None:
                    continue
                L = layer(f"{who}_{expr}.png", hgt)
                img = L.img
                open_ = 0.0
                if speaking and speaking["who"] == who and not speaking.get("offscreen"):
                    ev = envs[speaking["id"]]
                    open_ = float(ev[min(len(ev) - 1, int((t - speaking["t0"]) * FPS))])
                    if L.mouth:
                        img = _draw_mouth(img, L.mouth, open_, L.skin)
                breathe = 1 + 0.007 * math.sin(2 * math.pi * t / 3.1 + slot)
                swap = plan["swap_at"](who, t)
                pop = 1 + 0.035 * max(0.0, 1 - (t - swap) / 0.18) if swap is not None else 1
                s = breathe * pop
                iw, ih = int(img.width * s), int(img.height * s)
                if s != 1:
                    img = img.resize((iw, ih), Image.BILINEAR)
                bob = -10 * min(open_, 1.0)
                x = int(xc - iw / 2 + shake[0] * 0.5)
                y = int(bottom - ih + bob)
                frame.alpha_composite(img, (max(x, -iw + 1), y) if x >= 0 else (0, y), (0, 0) if x >= 0 else (-x, 0))
            # sinematik vinyet
            dark = Image.new("RGBA", (W, H), (10, 8, 20, 255))
            vig = vig_hard if sh.get("tint") == "dramatic" else vig_soft
            frame = Image.composite(frame, dark, vig)
            if sh.get("layout") == "cta":
                frame = Image.blend(frame, Image.new("RGBA", (W, H), (0, 0, 0, 255)), 0.35)
            if t < 0.12:  # açılış flaşı
                frame = Image.blend(frame, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.6 * (1 - t / 0.12))
            proc.stdin.write(frame.convert("RGB").tobytes())
            if f % (FPS * 5) == 0:
                log.info("  kare %d/%d", f, n_frames)
        proc.stdin.close()
        err = proc.stderr.read().decode()
        if proc.wait() != 0:
            raise PipelineError(f"ffmpeg render başarısız:\n{err[-800:]}")
    except BrokenPipeError as e:
        err = proc.stderr.read().decode()
        raise PipelineError(f"ffmpeg beklenmedik şekilde kapandı:\n{err[-800:]}") from e
