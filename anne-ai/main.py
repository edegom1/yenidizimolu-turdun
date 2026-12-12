#!/usr/bin/env python3
"""Anne AI — tek komutla bölüm üretimi.

    python main.py --episode 001            # tam video
    python main.py --episode 001 --check    # sadece görsel/senaryo kontrolü
    python main.py --new                    # topics.csv'deki sıradaki konu için senaryo iskeleti

Adımlar: senaryo -> görsel kontrolü -> edge-tts -> zamanlama -> müzik/efekt/miks
-> ASS karaoke altyazı -> kare render + birleştirme -> YouTube metin dosyaları.
Ara çıktılar work/<bölüm>/ altında, final video output/ altında.
"""
from __future__ import annotations

import argparse
import csv
import random
import sys
import time

import numpy as np

try:  # yerel .env (isteğe bağlı)
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from src import assets, audio, render, subs
from src.common import OUTPUT, ROOT, SR, WORK, PipelineError, load_json, log, require_bin, save_json, setup_logging


def new_script() -> str:
    """topics.csv'de senaryosu olmayan ilk konu için düzenlenebilir bir iskelet yazar."""
    with (ROOT / "topics.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        p = ROOT / "scripts" / f"{r['id']}.json"
        if p.exists():
            continue
        cast = r["cast"].split("|")
        pool = r["phrase_pool"].split("|")
        sk = {
            "episode": r["id"], "title": r["theme"].capitalize(), "theme": r["theme"], "cast": cast,
            "_note": "OTOMATİK İSKELET — replikleri elle düzenleyin (sıcak aile mizahı; hakaret/siyaset/küfür yok).",
            "location": {"id": r["location"], "backgrounds": [f"{r['location']}_wide.png", f"{r['location']}_close.png"]},
            "music": {"duck_db": -18, "seed": int(r["id"])},
            "hook": {"t": [0, 3.4], "top": "ANNE AI'A SORDUM:", "top2": r["theme"].upper() + "...", "accent": "CEVABA BAK!"},
            "cta": {"line": "L99", "big": "SENİN ANNEN NE DERDİ?", "small": "YORUMA YAZ  •  TAKİP ET",
                    "sub": "Anne AI her gün yeni bir soruyu cevaplıyor"},
            "shots": [
                {"id": "S1", "bg": f"{r['location']}_wide.png", "kb": [1.10, 1.02], "pan": [0, 0], "layout": "single_wide"},
                {"id": "S2", "bg": f"{r['location']}_close.png", "kb": [1.0, 1.08], "pan": [0, 0], "layout": "single_close", "header": "anne_ai"},
                {"id": "S8", "bg": f"{r['location']}_close.png", "kb": [1.1, 1.14], "pan": [0, 0], "layout": "cta"}],
            "lines": [
                {"id": "L01", "who": "ediz", "emotion": "nötr", "shot": "S1", "expression": "umutlu", "text": r["question"]},
                {"id": "L02", "who": "ebru", "emotion": "endişeli", "shot": "S2", "expression": "endişeli", "sfx_before": "whoosh",
                 "text": f"{pool[0].capitalize()}... Ediz'im, emin misin?"},
                {"id": "L99", "who": "ebru", "emotion": "gururlu", "shot": "S8", "expression": "gururlu", "sfx_before": "pop",
                 "text": "Sizin anneniz ne derdi? Yorumlara yazın, takip edin. Hırkanızı da giyin!"}],
            "subtitles": {"max_words_per_line": 4, "highlight_color": "#FFD34A"},
            "youtube": {"title": f"Anne AI'a Sordum: {r['theme']} 😅 #shorts",
                        "description": r["question"] + "\n\nBu video kurgudur ve parodidir; karakterler hayal ürünüdür. "
                        "Görseller ve sesler yapay zekâ araçlarıyla üretilmiştir.\n\n#shorts #anneai #komedi",
                        "tags": ["anne ai", "türk annesi", "komedi", "shorts", "kurgumtv", r["theme"]]},
        }
        save_json(p, sk)
        return r["id"]
    raise PipelineError("topics.csv'deki tüm konuların senaryosu zaten var.")


def build_plan(script: dict, chars: dict, voiced: dict) -> dict:
    """Ses sürelerine göre replik ve plan zamanlarını çıkarır."""
    t = 0.25
    prev = None
    lines, sfx_cues = [], []
    for L in script["lines"]:
        v = voiced[L["id"]]
        if prev is not None:
            t += 0.16 if prev["who"] == L["who"] else 0.28
            if L.get("sfx_before") == "doorbell":
                sfx_cues.append(("doorbell", t))
                t += 0.85
            elif L.get("sfx_before"):
                sfx_cues.append((L["sfx_before"], t - 0.12))
                t += 0.1
        lines.append({**L, "t0": round(t, 3), "dur": v["dur"], "audio": v["audio"], "words": v["words"],
                      "display": chars[L["who"]]["display_name"]})
        t += v["dur"]
        prev = L
    total = t + 1.3
    shots = []
    for sh in script["shots"]:
        ls = [x for x in lines if x["shot"] == sh["id"]]
        if not ls:
            continue
        cast = [sh["right"], sh["left"]] if sh.get("layout") == "duo_wide" else \
            [next((x["who"] for x in ls if not x.get("offscreen")), ls[0]["who"])]
        shots.append({**sh, "t0": ls[0]["t0"] - 0.12, "cast": cast})
    shots[0]["t0"] = 0.0
    for a, b in zip(shots, shots[1:]):
        a["t1"] = b["t0"]
    shots[-1]["t1"] = total + 0.1

    # mimik zaman çizelgesi: (karakter) -> [(başlangıç, mimik)]
    events: dict[str, list] = {}
    for L in lines:
        if L.get("expression") and not L.get("offscreen"):
            events.setdefault(L["who"], []).append((L["t0"] - 0.12, L["expression"], L["shot"]))
    for rf in script.get("reaction_frames", []):
        if rf.get("after"):
            ref = next(x for x in lines if x["id"] == rf["after"])
            events.setdefault(rf["who"], []).append((ref["t0"] + ref["dur"] + 0.1, rf["expression"], rf["shot"]))
        else:
            sh = next(s for s in shots if s["id"] == rf["shot"])
            events.setdefault(rf["who"], []).append((sh["t0"], rf["expression"], rf["shot"]))
    for k in events:
        events[k].sort()

    def expr_at(who: str, t: float, sh: dict):
        evs = events.get(who, [])
        cur = None
        for (t0, e, s) in evs:
            if t0 <= t + 1e-6 and (s == sh["id"] or t0 <= t):
                cur = e
        if cur is None:  # planın ilk mimiği
            cur = next((e for (t0, e, s) in evs if s == sh["id"]), None)
        return cur

    def swap_at(who: str, t: float):
        best = None
        for (t0, e, s) in events.get(who, []):
            if t0 <= t:
                best = t0
        return best

    return {"lines": lines, "shots": shots, "total": round(total, 3), "sfx": sfx_cues,
            "expr_at": expr_at, "swap_at": swap_at}


def write_youtube(script: dict, outdir, plan) -> None:
    yt = script["youtube"]
    desc = yt["description"]
    if "kurgu" not in desc.lower():
        desc += "\n\nBu video kurgudur ve parodidir; karakterler hayal ürünüdür."
    if "#shorts" not in desc:
        desc += "\n#shorts"
    (outdir / f"anne_ai_{script['episode']}_youtube.txt").write_text(
        f"BAŞLIK:\n{yt['title']}\n\nAÇIKLAMA:\n{desc}\n\nETİKETLER:\n{', '.join(yt['tags'])}\n\n"
        f"NOT: YouTube Studio'da 'Değiştirilmiş veya sentetik içerik' bildirimini işaretleyin.\n"
        f"Süre: {plan['total']:.1f} sn\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Anne AI bölüm üretici")
    ap.add_argument("--episode", default=None)
    ap.add_argument("--check", action="store_true", help="sadece kontrol et, video üretme")
    ap.add_argument("--new", action="store_true", help="sıradaki konu için senaryo iskeleti oluştur")
    a = ap.parse_args()
    try:
        if a.new:
            ep = new_script()
            print(f"scripts/{ep}.json oluşturuldu — replikleri düzenleyip 'python main.py --episode {ep}' çalıştırın.")
            return 0
        if not a.episode:
            ap.error("--episode gerekli")
        ep = a.episode.zfill(3)
        logp = setup_logging(ep)
        t_start = time.time()
        script = load_json(ROOT / "scripts" / f"{ep}.json")
        cfg = load_json(ROOT / "characters.json")
        chars, emotions = cfg["characters"], cfg["emotion_map"]
        log.info("bölüm %s — %s", ep, script["title"])

        # 1) görsel kontrolü (eksikse burada durur)
        assets.check(script)
        if a.check:
            log.info("kontrol tamam.")
            return 0
        require_bin("ffmpeg")
        work = WORK / ep
        work.mkdir(parents=True, exist_ok=True)

        # 2) seslendirme
        from src import tts
        tts._patch_tls()
        rng = random.Random(int(ep))
        voiced = {}
        for L in script["lines"]:
            voiced[L["id"]] = tts.synth_line(L, chars, emotions, work / "tts", rng, script.get("tempo", "+0%"))
            log.info("ses %s (%s, %s): %.2f sn", L["id"], L["who"], L.get("emotion"), voiced[L["id"]]["dur"])

        # 3) zamanlama
        plan = build_plan(script, chars, voiced)
        lo, hi = script.get("target_duration_sec", [25, 45])
        log.info("toplam süre: %.1f sn (hedef %s–%s)", plan["total"], lo, hi)
        if plan["total"] > 59:
            raise PipelineError(f"Video çok uzun ({plan['total']:.1f} sn). Replikleri kısaltın.")
        save_json(work / "timeline.json", {
            "total": plan["total"],
            "lines": [{k: v for k, v in L.items() if k != "audio"} for L in plan["lines"]],
            "shots": plan["shots"], "sfx": plan["sfx"]})

        # 4) ses miksi
        n = int(plan["total"] * SR)
        voice = np.zeros(n, np.float32)
        for L in plan["lines"]:
            i = int(L["t0"] * SR)
            x = L["audio"][: max(0, n - i)]
            voice[i:i + len(x)] += x
        fx = np.zeros(n, np.float32)
        for name, t in [("pop", 0.0)] + plan["sfx"]:
            x = audio.sfx(name)
            i = max(0, int(t * SR))
            x = x[: max(0, n - i)]
            fx[i:i + len(x)] += x * (0.5 if name == "whoosh" else 0.8)
        mus = audio.music(plan["total"], script.get("music", {}).get("seed", 1))
        mixp = audio.mix(voice, mus, fx, script.get("music", {}).get("duck_db", -18), work)

        # 5) altyazı
        assp = work / "subs.ass"
        subs.build(assp, script, plan["lines"], plan["total"], plan["shots"])
        log.info("altyazı: %s", assp.relative_to(ROOT))

        # 6) render + birleştirme
        OUTPUT.mkdir(exist_ok=True)
        out = OUTPUT / f"anne_ai_{ep}.mp4"
        render.render(plan, assp, mixp, out)

        # 7) YouTube metinleri
        write_youtube(script, OUTPUT, plan)
        log.info("BİTTİ: %s (%.1f sn video, %.0f sn işlem) — log: %s", out.relative_to(ROOT), plan["total"],
                 time.time() - t_start, logp.relative_to(ROOT))
        return 0
    except PipelineError as e:
        log.error("%s", e) if log.handlers else print(f"HATA: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
