"""Müzik, efekt ve miks (tamamı numpy + ffmpeg, telifsiz).

- Müzik: üretilmiş yılbaşı çelestası + yumuşak pad + zil; konuşma sırasında ducking.
- Efektler: whoosh, pop, sting, kapı zili.
- Ses zinciri: hafif oda yankısı (reverb), ev ortamı oda tonu, -14 LUFS normalizasyon.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np

from .common import SR, PipelineError, log, run


def _env(n: int, a: float, d: float) -> np.ndarray:
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def _note(freq: float, dur: float, kind: str) -> np.ndarray:
    n = int(dur * SR)
    t = np.arange(n) / SR
    if kind == "celesta":
        s = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2 * t) + 0.12 * np.sin(2 * np.pi * freq * 4.01 * t)
        return s * _env(n, 0.004, 0.45)
    if kind == "pad":
        s = sum(np.sin(2 * np.pi * freq * k * t + k) / k for k in (1, 2, 3))
        att = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.6)
        return s * att * (1 + 0.15 * np.sin(2 * np.pi * 4.5 * t))
    if kind == "bass":
        return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t)) * _env(n, 0.01, 0.6)
    raise ValueError(kind)


def _midi(m: float) -> float:
    return 440.0 * 2 ** ((m - 69) / 12)


def music(dur: float, seed: int = 1) -> np.ndarray:
    rng = np.random.default_rng(seed)
    bpm, beat = 96, 60 / 96
    out = np.zeros(int((dur + 2) * SR), np.float32)

    def put(x: np.ndarray, t: float, g: float) -> None:
        i = int(t * SR)
        j = min(len(out), i + len(x))
        if i < len(out):
            out[i:j] += (g * x[: j - i]).astype(np.float32)

    prog = [(60, [0, 4, 7]), (57, [0, 3, 7]), (53, [0, 4, 7]), (55, [0, 4, 7])]  # C Am F G
    bar = 4 * beat
    t, k = 0.0, 0
    while t < dur + 1:
        root, tri = prog[k % 4]
        for iv in tri:
            put(_note(_midi(root + iv - 12), bar, "pad"), t, 0.05)
        put(_note(_midi(root - 24), bar, "bass"), t, 0.18)
        put(_note(_midi(root - 24), bar, "bass"), t + 2 * beat, 0.12)
        pat = [0, 2, 1, 2, 0, 2, 1, 2] if k % 2 == 0 else [2, 1, 0, 1, 2, 1, 0, 1]
        for s, idx in enumerate(pat):
            m = root + 12 + tri[idx] + (12 if rng.random() < 0.15 else 0)
            put(_note(_midi(m), 1.2, "celesta"), t + s * beat / 2, 0.16 * (0.85 + 0.3 * rng.random()))
        for s in range(8):  # zil (sleigh bell) — yüksek geçiren gürültü patlaması
            n = int(0.09 * SR)
            b = rng.standard_normal(n) * _env(n, 0.002, 0.03)
            b = np.diff(b, prepend=0)
            put(b.astype(np.float32), t + s * beat / 2 + beat / 4, 0.05 if s % 2 else 0.03)
        t += bar
        k += 1
    out = out[: int(dur * SR)]
    fade = int(1.2 * SR)
    out[-fade:] *= np.linspace(1, 0, fade)
    return out / (np.abs(out).max() + 1e-9) * 0.5


def sfx(name: str) -> np.ndarray:
    rng = np.random.default_rng(7)
    if name == "whoosh":
        n = int(0.38 * SR)
        x = rng.standard_normal(n)
        t = np.arange(n) / n
        # kayan bant geçiren: basit tek kutuplu filtrelerin farkı, frekansı zamanla artar
        y = np.zeros(n)
        lp1 = lp2 = 0.0
        for i in range(n):
            a1 = 0.02 + 0.25 * t[i]
            lp1 += a1 * (x[i] - lp1)
            lp2 += 0.6 * a1 * (lp1 - lp2)
            y[i] = lp1 - lp2
        y *= np.sin(np.pi * t) ** 1.5
        return (y / np.abs(y).max() * 0.5).astype(np.float32)
    if name == "pop":
        n = int(0.12 * SR)
        t = np.arange(n) / SR
        f = 900 * np.exp(-t * 25) + 300
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.001, 0.03) * 0.6).astype(np.float32)
    if name == "sting":
        x = sum(_note(_midi(m), 1.4, "celesta") for m in (48, 55, 60, 63))
        x = x + 0.5 * _note(_midi(36), 1.4, "bass")
        return (x / np.abs(x).max() * 0.5).astype(np.float32)
    if name == "doorbell":
        a = _note(659.25, 0.9, "celesta")
        b = _note(523.25, 1.3, "celesta")
        out = np.zeros(int(1.8 * SR))
        out[: len(a)] += a
        out[int(0.45 * SR): int(0.45 * SR) + len(b)] += b
        return (out / np.abs(out).max() * 0.55).astype(np.float32)
    raise PipelineError(f"bilinmeyen efekt: {name}")


def room_tone(dur: float) -> np.ndarray:
    rng = np.random.default_rng(3)
    n = int(dur * SR)
    w = rng.standard_normal(n)
    b = np.cumsum(w)
    b -= np.convolve(b, np.ones(4800) / 4800, mode="same")  # yüksek geçiren (DC kaymasını kes)
    b /= np.abs(b).max() + 1e-9
    return (b * 0.02).astype(np.float32)


def write_wav(path: Path, x: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        str(path)], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), capture_output=True)
    if p.returncode:
        raise PipelineError(f"wav yazılamadı: {p.stderr.decode()[-200:]}")


def mix(voice: np.ndarray, music_x: np.ndarray, sfx_x: np.ndarray, duck_db: float, workdir: Path) -> Path:
    n = len(voice)
    music_x = np.pad(music_x, (0, max(0, n - len(music_x))))[:n]
    sfx_x = np.pad(sfx_x, (0, max(0, n - len(sfx_x))))[:n]
    # ducking: konuşma zarfına göre müziği kıs
    win = int(0.05 * SR)
    env = np.sqrt(np.convolve(voice ** 2, np.ones(win) / win, mode="same"))
    active = (env > 0.01).astype(np.float32)
    att = int(0.25 * SR)
    smooth = np.convolve(active, np.ones(att) / att, mode="same")
    gain = 10 ** ((duck_db * np.clip(smooth * 1.5, 0, 1)) / 20)
    bed = music_x * 0.55 * gain + room_tone(n / SR)
    vpath, bpath, spath = workdir / "voice.wav", workdir / "bed.wav", workdir / "sfx.wav"
    write_wav(vpath, voice)
    write_wav(bpath, bed)
    write_wav(spath, sfx_x)
    pre = workdir / "mix_pre.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(vpath), "-i", str(bpath), "-i", str(spath), "-filter_complex",
         "[0]highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,"
         "aecho=0.85:0.5:28|46:0.10|0.06,equalizer=f=3500:t=q:w=1:g=2[v];"
         "[v][1][2]amix=inputs=3:weights=1 1 0.8:normalize=0[m]",
         "-map", "[m]", "-ar", str(SR), str(pre)], "ön miks")
    # iki geçişli loudnorm (-14 LUFS, -1 dBTP)
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(pre), "-af",
                        "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    import json
    import re
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        raise PipelineError("loudnorm ölçümü okunamadı")
    j = json.loads(m.group(0))
    final = workdir / "mix.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
         f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
         f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",
         "-ar", str(SR), str(final)], "loudnorm")
    log.info("miks hazır (-14 LUFS hedef): %s", final.name)
    return final
