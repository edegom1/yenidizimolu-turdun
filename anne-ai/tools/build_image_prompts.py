#!/usr/bin/env python3
"""characters.json + locations.json + scripts/001.json -> docs/image_prompts.md

Prompt'lar tek kaynaktan üretilir; böylece karakter tanım cümleleri (anchor_en)
her prompt'ta kelimesi kelimesine aynı kalır.

Kullanım:  python tools/build_image_prompts.py [--episode 001]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name: str) -> dict:
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def required_for_episode(ep: dict) -> tuple[list[str], list[str]]:
    chars: list[str] = []
    for item in ep.get("lines", []) + ep.get("reaction_frames", []):
        if item.get("expression"):
            f = f"{item['who']}_{item['expression']}.png"
            if f not in chars:
                chars.append(f)
    return chars, list(ep["location"]["backgrounds"])


def build(episode: str) -> str:
    chars = load("characters.json")
    locs = load("locations.json")
    ep = load(f"scripts/{episode}.json")
    style, neg = chars["style_anchor_en"], chars["negative_prompt_en"]
    req_chars, req_bgs = required_for_episode(ep)

    out: list[str] = []
    w = out.append
    w("# Anne AI — Görsel Prompt'ları (anime)\n")
    w("> Bu dosya `python tools/build_image_prompts.py` ile `characters.json` ve `locations.json` dosyalarından üretilir. Elle düzenlemeyin; kaynak dosyaları değiştirip yeniden üretin.\n")
    w("Görselleri ücretsiz bir araçta elle üretin: Bing Image Creator, Google ImageFX/Gemini, Leonardo ücretsiz planı ya da yerelde Stable Diffusion/Flux (ör. bir anime checkpoint'i). Sonra dosyaları aşağıdaki adlarla `assets/` altına koyun. **Görseller yerinde olmadan video adımları çalışmaz.** Eksik dosya varsa pipeline net bir hata verip durur.\n")
    w("## Kurallar")
    w("- Her prompt'u **olduğu gibi** kopyalayın. Karakter tanım cümleleri `characters.json` içindeki `anchor_en` ile birebir aynı; tutarlılık bu sayede sağlanır.")
    w("- Format: **dikey 9:16**, mümkünse 1080x1920 veya daha büyük.")
    w("- Karakter görselleri düz açık gri fonda. Böylece arka plan ücretsiz `rembg` ile kolayca temizlenir. Şeffaf PNG verirseniz daha da iyi.")
    w("- Aynı karakterin tüm mimiklerini **aynı seed** ile ya da önce `_nötr` görselini üretip onu karakter referansı olarak vererek üretin.")
    w(f"- Negatif prompt destekleniyorsa: `{neg}`")
    w("- Dosya adı biçimi: `<karakter>_<mimik>.png` (ör. `ebru_endişeli.png`). Türkçe karakterli adlar kullanılabilir; pipeline ASCII karşılıklarını da (ör. `ebru_endiseli.png`) kabul edecek.\n")

    w(f"## Bölüm {episode} için gereken dosyalar\n")
    w("`assets/characters/`: " + ", ".join(f"`{f}`" for f in req_chars))
    w("\n`assets/backgrounds/`: " + ", ".join(f"`{f}`" for f in req_bgs) + "\n")

    w("---\n\n## 1. Karakterler → `assets/characters/`\n")
    groups = [("Anne", ["ebru"]), ("Baba", ["emre"]), ("Çocuklar", ["ediz", "ege"]),
              ("Teyzeler (bölüme göre biri)", ["emel", "emine"]),
              ("Amcalar (bölüme göre biri)", ["furkan", "enes"])]
    for title, ids in groups:
        w(f"### {title}\n")
        for cid in ids:
            c = chars["characters"][cid]
            w(f"#### {c['display_name']} — {c['role']}\n")
            for expr, desc in c["expressions"].items():
                fname = f"{cid}_{expr}.png"
                mark = " ⭐ Bölüm " + episode if fname in req_chars else ""
                w(f"**{fname}**{mark}")
                w("```")
                w(f"{style}. Subject: {c['anchor_en']}. Expression and pose: {desc}.")
                w("```\n")

    w("---\n\n## 2. Mekânlar → `assets/backgrounds/`\n")
    bstyle = locs["background_style_en"]
    for lid, loc in locs["locations"].items():
        w(f"### {lid} — {loc['name']}\n")
        for kind in ("wide", "close"):
            fname = f"{lid}_{kind}.png"
            mark = " ⭐ Bölüm " + episode if fname in req_bgs else ""
            w(f"**{fname}**{mark}")
            w("```")
            w(f"{bstyle}, {loc[kind + '_en']}")
            w("```\n")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", default="001")
    a = ap.parse_args()
    dst = ROOT / "docs" / "image_prompts.md"
    dst.write_text(build(a.episode), encoding="utf-8")
    print(f"yazıldı: {dst.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
