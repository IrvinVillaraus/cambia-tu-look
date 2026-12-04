#!/usr/bin/env python3
"""Corta su video en tramos de hasta --max segundos, en los silencios (nunca a media palabra), para editarlos en Flow.

Uso: python3 scripts/tramos.py <video> <carpeta_salida> [--max 9.5]
Deja tramo-01.mp4, tramo-02.mp4… en la carpeta.
"""
import re, subprocess, sys
from pathlib import Path

args = sys.argv[1:]
maxi = 9.5
if "--max" in args:
    i = args.index("--max"); maxi = float(args[i + 1]); del args[i:i + 2]
video, salida = Path(args[0]), Path(args[1])
salida.mkdir(parents=True, exist_ok=True)

dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]))
log = subprocess.run(["ffmpeg", "-i", str(video), "-af", "silencedetect=n=-32dB:d=0.15", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
ini_s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
fin_s = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
cortes = [(a + b) / 2 for a, b in zip(ini_s, fin_s)]  # mitad de cada silencio


def partir(dur, cortes, maxi):
    tramos, ini = [], 0.0
    while dur - ini > maxi:
        cand = [c for c in cortes if ini + 2.0 <= c <= ini + maxi]
        fin = max(cand) if cand else ini + maxi  # sin silencio: corte al máximo
        tramos.append((ini, fin)); ini = fin
    tramos.append((ini, dur))
    if len(tramos) > 1 and tramos[-1][1] - tramos[-1][0] < 4:  # Flow no acepta clips de menos de 4 s
        (a, _), (_, b) = tramos[-2], tramos[-1]
        medio = (a + b) / 2
        tramos[-2:] = [(a, medio), (medio, b)]
    return tramos


assert partir(20, [4, 9, 15], 9.5) == [(0, 9), (9, 15), (15, 20)]  # autoprueba
assert all(b - a >= 4 for a, b in partir(19.3, [7.4, 15.9], 9.5))  # sin tramos cortos

for n, (a, b) in enumerate(partir(dur, cortes, maxi), 1):
    f = salida / f"tramo-{n:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", str(video), "-t", f"{b - a:.3f}",
                    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", str(f)], check=True)
    print(f"{f.name}: {a:6.2f} → {b:6.2f} ({b - a:.1f} s)")
