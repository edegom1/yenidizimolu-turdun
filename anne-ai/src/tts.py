"""edge-tts ile replik seslendirme (ücretsiz, anahtar gerekmez).

- Duygu etiketi -> rate/pitch/volume (characters.json emotion_map), karakterin temel değerlerine eklenir.
- Her cümle ayrı üretilir; cümleler arasına duyguya göre 150–400 ms rastgele boşluk konur.
- Cümle başına küçük rastgele tonlama farkı (±%2 hız, ±2 Hz perde) robotik tekdüzeliği kırar.
- edge-tts WordBoundary zamanları karaoke altyazı için kaydedilir.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import random
import re
import subprocess
from pathlib import Path

import numpy as np

from .common import SR, WORK, PipelineError, log

FX = {
    "telephone": "highpass=f=320,lowpass=f=3300,volume=1.4",
    "door": "lowpass=f=2200,aecho=0.8:0.6:35:0.25,volume=0.9",
}


def _patch_tls() -> None:
    """Kurumsal proxy arkasında (CA dosyası verilmişse) aiohttp'nin o CA'yı kullanmasını sağlar."""
    ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if ca and Path(ca).exists():
        import certifi
        certifi.where = lambda: ca  # type: ignore[assignment]


def _add(base: str, delta: str, unit: str) -> str:
    v = int(re.sub(r"[^\-\d]", "", base) or 0) + int(re.sub(r"[^\-\d]", "", delta) or 0)
    return f"{v:+d}{unit}"


def split_sentences(text: str) -> list[str]:
    parts = re.findall(r"[^.!?…]+(?:\.\.\.|[.!?…]+)?", text)
    out: list[str] = []
    for p in (x.strip() for x in parts):
        if not p:
            continue
        if out and len(p.split()) == 0:
            out[-1] += p
        elif out and re.fullmatch(r"[.!?…\s]+", p):
            out[-1] += p
        else:
            out.append(p)
    return out or [text]


async def _synth(text: str, voice: str, rate: str, pitch: str, volume: str, mp3: Path) -> list[dict]:
    import edge_tts

    com = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, volume=volume,
                               boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY") or None)
    words: list[dict] = []
    with mp3.open("wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                words.append({"w": ch["text"], "s": s, "e": s + ch["duration"] / 1e7})
    return words


def _decode(mp3: Path, fx: str | None) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error", "-i", str(mp3)]
    if fx:
        cmd += ["-af", FX[fx]]
    cmd += ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise PipelineError(f"ses çözümlenemedi: {mp3.name}: {r.stderr.decode()[-300:]}")
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def synth_line(line: dict, chars: dict, emotions: dict, outdir: Path, rng: random.Random, tempo: str = "+0%") -> dict:
    who = line["who"]
    if who not in chars:
        raise PipelineError(f"{line['id']}: bilinmeyen karakter '{who}' (characters.json)")
    v = chars[who]["voice"]
    emo = emotions.get(line.get("emotion", "nötr"))
    if emo is None:
        raise PipelineError(f"{line['id']}: bilinmeyen duygu '{line.get('emotion')}' (emotion_map)")
    voice = os.environ.get("VOICE_FEMALE" if v["voice"] == "tr-TR-EmelNeural" else "VOICE_MALE") or v["voice"]
    fx = line.get("fx") or v.get("fx") if line.get("fx") != "none" else None
    cache = outdir / "cache"
    cache.mkdir(parents=True, exist_ok=True)

    pcm_parts: list[np.ndarray] = []
    words: list[dict] = []
    t = 0.0
    sentences = split_sentences(line["text"])
    for i, sent in enumerate(sentences):
        rate = _add(_add(_add(v["base_rate"], emo["rate"], "%"), tempo, "%"), f"{rng.randint(-2, 2)}", "%")
        pitch = _add(_add(v["base_pitch"], emo["pitch"], "Hz"), f"{rng.randint(-2, 2)}", "Hz")
        volume = emo.get("volume", "+0%")
        key = hashlib.sha1(json.dumps([sent, voice, rate, pitch, volume]).encode()).hexdigest()[:16]
        mp3, wj = cache / f"{key}.mp3", cache / f"{key}.json"
        if not (mp3.exists() and wj.exists()):
            for attempt in range(4):
                try:
                    ws = asyncio.run(_synth(sent, voice, rate, pitch, volume, mp3))
                    break
                except Exception as e:  # ağ hataları: tekrar dene
                    if attempt == 3:
                        raise PipelineError(f"edge-tts başarısız ({line['id']}): {e}") from e
                    log.warning("edge-tts tekrar deneniyor (%s): %s", line["id"], e)
            wj.write_text(json.dumps(ws, ensure_ascii=False))
        ws = json.loads(wj.read_text())
        pcm = _decode(mp3, fx)
        # baş/son sessizliği kırp (kelime zamanlarını koruyarak)
        thr = 0.01
        nz = np.flatnonzero(np.abs(pcm) > thr)
        lead = max(0, (nz[0] if nz.size else 0) - int(0.03 * SR))
        tail = min(len(pcm), (nz[-1] if nz.size else len(pcm)) + int(0.12 * SR))
        pcm = pcm[lead:tail]
        off = t - lead / SR
        words += [{"w": w["w"], "s": round(w["s"] + off, 3), "e": round(w["e"] + off, 3)} for w in ws]
        pcm_parts.append(pcm)
        t += len(pcm) / SR
        if i < len(sentences) - 1:
            gap = rng.randint(*emo["gap_ms"]) / 1000
            pcm_parts.append(np.zeros(int(gap * SR), np.float32))
            t += gap
    audio = np.concatenate(pcm_parts)
    return {"id": line["id"], "audio": audio, "dur": len(audio) / SR, "words": words,
            "voice": voice}
