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


VENV = RAIZ / ".venv"
PYV = VENV / ("Scripts/python.exe" if WIN else "bin/python")


def medidor():
    return PYV.exists() and subprocess.run([str(PYV), "-c", "import mediapipe, cv2"], capture_output=True).returncode == 0


def instalar_medidor():
    py = next((c for c in (["py", "-3.12"], ["py", "-3.11"], ["python3.12"], ["python3.11"], ["python3.10"], [sys.executable])
               if shutil.which(c[0]) and subprocess.run(c + ["-c", "import sys; assert (3,9) <= sys.version_info[:2] <= (3,12)"], capture_output=True).returncode == 0), None)
    if not py:
        print("   Falta Python 3.9 a 3.12 para el medidor de rasgos: " + ("winget install -e --id Python.Python.3.12" if WIN else "brew install python@3.12"))
        return
    subprocess.run(py + ["-m", "venv", str(VENV)], check=True)
    subprocess.run([str(PYV), "-m", "pip", "install", "-q", "--upgrade", "pip"], check=True)
    subprocess.run([str(PYV), "-m", "pip", "install", "-q", "mediapipe>=0.10.14,<0.10.22", "opencv-python-headless<4.11"], check=True)


revisiones = [
    ("Python 3.9 o más nuevo", sys.version_info >= (3, 9), None),
    ("ffmpeg (para cortar y unir video)", shutil.which("ffmpeg") is not None,
     "winget install -e --id Gyan.FFmpeg" if WIN else "brew install ffmpeg"),
    ("Google Chrome", chrome(), "winget install -e --id Google.Chrome" if WIN else "brew install --cask google-chrome"),
    ("Medidor de rasgos de la cara", medidor(), "medidor"),
]

faltan = 0
for nombre, ok, cmd in revisiones:
    print(("✅ " if ok else "❌ ") + nombre)
    if ok:
        continue
    faltan += 1
    if cmd == "medidor":
        if FIX:
            print("   Instalando el medidor de rasgos (1-2 min)…"); instalar_medidor()
        continue
    if cmd and FIX:
        print(f"   Instalando: {cmd}")
        r = subprocess.run(cmd, shell=True)
        if r.returncode:
            print(f"   No se pudo solo. Pídele a la alumna aprobarlo o correrlo: {cmd}")
    elif cmd:
        print(f"   Se instala con: {cmd}")
print("Todo listo ✅" if not faltan else f"Faltan {faltan}.")
