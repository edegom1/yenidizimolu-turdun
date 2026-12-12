#!/usr/bin/env python3
"""Karakter görsellerinin arka planını ücretsiz rembg (isnet-anime) ile temizler.

Kullanım:  python tools/make_cutouts.py girdi1.png [girdi2.png ...] --out assets/characters
Çıktı: aynı adla şeffaf PNG. Kenarlar hafifçe yumuşatılır.
Gerekli: pip install "rembg[cpu]"
"""
import argparse
from pathlib import Path

from PIL import Image, ImageFilter
from rembg import new_session, remove


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", default="assets/characters")
    a = ap.parse_args()
    sess = new_session("isnet-anime")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for p in map(Path, a.inputs):
        im = Image.open(p).convert("RGB")
        cut = remove(im, session=sess, post_process_mask=True)
        alpha = cut.getchannel("A").filter(ImageFilter.GaussianBlur(0.8))
        cut.putalpha(alpha)
        cut.save(out / p.name)
        print("kesildi:", out / p.name)


if __name__ == "__main__":
    main()
