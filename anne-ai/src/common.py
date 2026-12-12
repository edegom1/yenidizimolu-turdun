"""Ortak yardımcılar: yollar, JSON yükleme, loglama, hata tipi."""
from __future__ import annotations

import json
import logging
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "output"
WORK = ROOT / "work"
LOGS = ROOT / "logs"

W, H, FPS, SR = 1080, 1920, 30, 48000

log = logging.getLogger("anne_ai")


class PipelineError(RuntimeError):
    """Kullanıcıya gösterilecek, anlaşılır pipeline hatası."""


def setup_logging(episode: str) -> Path:
    LOGS.mkdir(exist_ok=True)
    path = LOGS / f"episode_{episode}.log"
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(message)s", "%H:%M:%S")
    log.setLevel(logging.INFO)
    log.handlers.clear()
    for h in (logging.StreamHandler(sys.stdout), logging.FileHandler(path, encoding="utf-8")):
        h.setFormatter(fmt)
        log.addHandler(h)
    return path


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise PipelineError(f"Dosya bulunamadı: {path.relative_to(ROOT)}") from e
    except json.JSONDecodeError as e:
        raise PipelineError(f"JSON hatası: {path.relative_to(ROOT)} satır {e.lineno}: {e.msg}") from e


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


_TR = str.maketrans("çğıöşüÇĞİÖŞÜâîû", "cgiosuCGIOSUaiu")


def ascii_name(name: str) -> str:
    return name.translate(_TR)


def require_bin(name: str) -> str:
    p = shutil.which(name)
    if not p:
        raise PipelineError(f"'{name}' bulunamadı. Kurulum: sudo apt-get install -y {name}")
    return p


def run(cmd: list[str], what: str) -> None:
    log.debug("komut: %s", " ".join(map(str, cmd)))
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        tail = "\n".join(r.stderr.strip().splitlines()[-15:])
        raise PipelineError(f"{what} başarısız (kod {r.returncode}):\n{tail}")
