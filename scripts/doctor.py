#!/usr/bin/env python3
"""Revisa (y con --fix instala) lo que necesita «Cambia tu look». Mac y Windows. Solo usa Python y ffmpeg.

Uso: python3 scripts/doctor.py [--fix]
"""
import os, platform, shutil, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WIN = platform.system() == "Windows"
FIX = "--fix" in sys.argv


def chrome():
    if WIN:
        rutas = [os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
                 os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe")]
    else:
        rutas = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    return any(Path(r).exists() for r in rutas)


revisiones = [
    ("Python 3.9 o más nuevo", sys.version_info >= (3, 9), None),
    ("ffmpeg (para cortar y unir video)", shutil.which("ffmpeg") is not None,
     "winget install -e --id Gyan.FFmpeg" if WIN else "brew install ffmpeg"),
    ("Google Chrome", chrome(), "winget install -e --id Google.Chrome" if WIN else "brew install --cask google-chrome"),
]

faltan = 0
for nombre, ok, cmd in revisiones:
    print(("✅ " if ok else "❌ ") + nombre)
    if ok:
        continue
    faltan += 1
    if cmd and FIX:
        print(f"   Instalando: {cmd}")
        r = subprocess.run(cmd, shell=True)
        if r.returncode:
            print(f"   No se pudo solo. Pídele a la alumna aprobarlo o correrlo: {cmd}")
    elif cmd:
        print(f"   Se instala con: {cmd}")
print("Todo listo ✅" if not faltan else f"Faltan {faltan}.")
