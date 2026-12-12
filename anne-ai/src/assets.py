"""Görsel kontrolü: arka planlar ve karakter katmanları.

Eksik görsel varsa net bir liste ile durur. Karakter görselleri şeffaf PNG değilse
ücretsiz 'rembg' (isnet-anime) kuruluysa arka planı otomatik temizler.
"""
from __future__ import annotations

import os
from pathlib import Path

from PIL import Image

from .common import ASSETS, WORK, PipelineError, ascii_name, load_json, log

CHAR_DIR = ASSETS / "characters"
BG_DIR = ASSETS / "backgrounds"


def find(dirpath: Path, name: str) -> Path | None:
    for cand in (name, ascii_name(name)):
        p = dirpath / cand
        if p.exists():
            return p
    return None


def required(script: dict) -> tuple[list[str], list[str]]:
    chars: list[str] = []
    for item in script["lines"] + script.get("reaction_frames", []):
        if item.get("expression") and not item.get("offscreen"):
            f = f"{item['who']}_{item['expression']}.png"
            if f not in chars:
                chars.append(f)
    bgs = sorted({s["bg"] for s in script["shots"]})
    return chars, bgs


def check(script: dict) -> None:
    chars, bgs = required(script)
    missing = [f"assets/backgrounds/{b}" for b in bgs if not find(BG_DIR, b)]
    missing += [f"assets/characters/{c}" for c in chars if not find(CHAR_DIR, c)]
    if missing and os.environ.get("ANNE_PREVIEW_SEC"):
        log.warning("ÖNİZLEME: eksik görseller atlanıyor: %s", ", ".join(missing))
        return
    if missing:
        raise PipelineError(
            "Eksik görseller var, video üretilmedi:\n  - " + "\n  - ".join(missing)
            + "\nPrompt'lar: docs/image_prompts.md (python tools/build_image_prompts.py)")
    log.info("görsel kontrolü tamam: %d arka plan, %d karakter görseli", len(bgs), len(chars))


def _has_alpha(im: Image.Image) -> bool:
    return im.mode == "RGBA" and im.getchannel("A").getextrema()[0] < 250


def character(name: str) -> Image.Image:
    """Şeffaf RGBA karakter katmanını döndürür (gerekirse rembg ile keser, önbelleğe alır)."""
    src = find(CHAR_DIR, name)
    if src is None:
        raise PipelineError(f"Karakter görseli yok: assets/characters/{name}")
    im = Image.open(src)
    if _has_alpha(im):
        return im.convert("RGBA")
    cache = WORK / "cutouts" / ascii_name(name)
    if cache.exists() and cache.stat().st_mtime >= src.stat().st_mtime:
        return Image.open(cache).convert("RGBA")
    try:
        from rembg import new_session, remove
    except ImportError as e:
        raise PipelineError(
            f"{src.name} şeffaf değil ve 'rembg' kurulu değil. Ya şeffaf PNG koyun ya da: pip install 'rembg[cpu]'") from e
    log.info("arka plan temizleniyor (rembg isnet-anime): %s", src.name)
    out = remove(im.convert("RGB"), session=new_session("isnet-anime"))
    cache.parent.mkdir(parents=True, exist_ok=True)
    out.save(cache)
    return out.convert("RGBA")


def rig() -> dict:
    """assets/characters/rig.json: her görsel için ağız konumu {"mouth": [x, y, genişlik]}."""
    p = CHAR_DIR / "rig.json"
    return load_json(p) if p.exists() else {}


def background(name: str) -> Image.Image:
    p = find(BG_DIR, name)
    if p is None:
        raise PipelineError(f"Arka plan yok: assets/backgrounds/{name}")
    return Image.open(p).convert("RGB")
