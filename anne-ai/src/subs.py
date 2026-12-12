"""ASS altyazı: kelime kelime vurgulu (karaoke) + hook, başlık bandı ve CTA yazıları."""
from __future__ import annotations

import re
from pathlib import Path

from .common import H, W

FONT = "DejaVu Sans"


def tr_upper(s: str) -> str:
    return s.replace("i", "İ").replace("ı", "I").upper()


def _ts(t: float) -> str:
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _ass_color(hex_rgb: str) -> str:
    h = hex_rgb.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}&"


def _norm(s: str) -> str:
    return re.sub(r"[^0-9a-zçğıöşüâîû]", "", s.lower().replace("İ", "i").replace("I", "ı"))


def align_words(text: str, words: list[dict], dur: float) -> list[dict]:
    """Orijinal metin token'larını (noktalama dahil) edge-tts kelime zamanlarına hizalar."""
    toks = text.split()
    out: list[dict] = []
    wi = 0
    for tok in toks:
        target = _norm(tok)
        if not target:
            if out:
                out[-1]["w"] += " " + tok
            continue
        acc, s, e = "", None, None
        while wi < len(words) and len(acc) < len(target):
            w = words[wi]
            acc += _norm(w["w"])
            s = w["s"] if s is None else s
            e = w["e"]
            wi += 1
        out.append({"w": tok, "s": s, "e": e})
    # zaman bulunamayanları eşit dağıt
    known = [o for o in out if o["s"] is not None]
    last = known[-1]["e"] if known else 0.0
    missing = [o for o in out if o["s"] is None]
    if missing:
        step = max(0.15, (dur - last) / len(missing))
        for k, o in enumerate(missing):
            o["s"], o["e"] = last + k * step, last + (k + 1) * step
    return out


def build(path: Path, script: dict, timeline: list[dict], total: float, shots: list[dict]) -> None:
    st = script["subtitles"]
    hi = _ass_color(st.get("highlight_color", "#FFD34A"))
    maxw = int(st.get("max_words_per_line", 4))
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{FONT},76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,7,3,2,60,60,520,1
Style: Name,{FONT},40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,1,0,1,4,0,2,60,60,640,1
Style: Hook,{FONT},96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,9,4,8,40,40,210,1
Style: Accent,{FONT},84,&H00000000,&H00FFFFFF,{hi},{hi},1,0,0,0,100,100,0,0,3,14,0,8,40,40,470,1
Style: Header,{FONT},54,&H00FFFFFF,&H00FFFFFF,&H00B04CE0&,&H00B04CE0&,1,0,0,0,100,100,2,0,3,14,0,8,40,40,150,1
Style: Cta,{FONT},92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,9,4,5,50,50,0,1
Style: CtaBox,{FONT},64,&H00000000,&H00FFFFFF,{hi},{hi},1,0,0,0,100,100,1,0,3,16,0,5,50,50,0,1
Style: CtaSmall,{FONT},44,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,2,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev: list[str] = []

    def add(t0: float, t1: float, style: str, text: str, layer: int = 0) -> None:
        if t1 > t0:
            ev.append(f"Dialogue: {layer},{_ts(t0)},{_ts(t1)},{style},,0,0,0,,{text}")

    # HOOK (ilk saniyeler)
    hk = script.get("hook")
    if hk:
        t0, t1 = hk["t"]
        pop = r"{\fscx135\fscy135\t(0,180,\fscx100\fscy100)}"
        add(t0, t1, "Hook", pop + tr_upper(hk["top"]) + r"\N" + tr_upper(hk["top2"]), 3)
        add(t0 + 0.9, t1, "Accent", r"{\fscx140\fscy140\t(0,160,\fscx100\fscy100)}" + tr_upper(hk["accent"]), 3)

    # Anne AI başlık bandı (asistan arayüzü parodisi)
    for sh in shots:
        if sh.get("header") == "anne_ai":
            add(sh["t0"], sh["t1"], "Header", "ANNE AI  {\\c&H0040FF40&}●{\\c&H00FFFFFF&} çevrimiçi", 2)

    # CTA kartı
    cta = script.get("cta")
    cta_t0 = None
    if cta:
        line = next((x for x in timeline if x["id"] == cta["line"]), None)
        if line:
            cta_t0 = line["t0"] - 0.1
            add(cta_t0, total, "Cta", r"{\pos(540,560)\fscx130\fscy130\t(0,200,\fscx100\fscy100)}" + tr_upper(cta["big"]), 3)
            add(cta_t0 + 0.6, total, "CtaBox", r"{\pos(540,760)\fscx120\fscy120\t(0,160,\fscx100\fscy100)}" + tr_upper(cta["small"]), 3)
            add(cta_t0 + 1.0, total, "CtaSmall", r"{\pos(540,890)}" + cta["sub"], 3)
            for k in range(int((total - cta_t0 - 1.2) / 0.6)):  # zıplayan ok
                a = cta_t0 + 1.2 + k * 0.6
                add(a, a + 0.6, "Cta", r"{\pos(540,1010)\t(0,300,\fry0\fscy120)\t(300,600,\fscy100)}↓", 3)

    # Karaoke altyazılar
    for L in timeline:
        if L["id"] == (cta or {}).get("line"):
            continue  # CTA repliği zaten kartta, altyazıyı sadeleştir
        toks = align_words(L["text"], L["words"], L["dur"])
        groups: list[list[dict]] = []
        cur: list[dict] = []
        for tk in toks:
            cur.append(tk)
            if len(cur) >= maxw or re.search(r"[.!?…,]$", tk["w"]):
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
        for gi, g in enumerate(groups):
            g_end = g[-1]["e"]
            nxt = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else L["dur"] + 0.25
            g_end = nxt if nxt - g_end < 0.45 else g_end + 0.2
            for wi, wd in enumerate(g):
                s = L["t0"] + wd["s"]
                e = L["t0"] + (g[wi + 1]["s"] if wi + 1 < len(g) else g_end)
                if wi == 0:
                    s = L["t0"] + g[0]["s"] - 0.05
                parts = []
                for k, o in enumerate(g):
                    word = tr_upper(o["w"])
                    if k == wi:
                        parts.append(r"{\c" + hi + r"\fscx112\fscy112}" + word + r"{\c&H00FFFFFF&\fscx100\fscy100}")
                    else:
                        parts.append(word)
                pop = r"{\fscx108\fscy108\t(0,90,\fscx100\fscy100)}" if wi == 0 else ""
                add(s, e, "Sub", pop + " ".join(parts), 1)
        if L.get("offscreen"):
            add(L["t0"], L["t0"] + L["dur"], "Name", f"({L['display']} kapıda)", 1)

    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")
