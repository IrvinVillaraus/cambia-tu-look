#!/usr/bin/env python3
"""Arma el video final: antes y después (con su voz original) y, al final, su avatar diciendo el cierre con su voz clonada.

Uso: python3 scripts/armar.py <proyecto> [--grande original|nuevo] [--solo-nuevo]
En <proyecto>: tramos/tramo-NN.mp4 (su video cortado), flow/tramo-NN.mp4 (lo que devolvió Flow),
y opcional avatar/avatar-final.mp4. Deja <proyecto>/final.mp4 (1080x1920).
"""
import subprocess, sys, tempfile
from pathlib import Path

args = sys.argv[1:]
grande = "original"
if "--grande" in args:
    i = args.index("--grande"); grande = args[i + 1]; del args[i:i + 2]
solo = "--solo-nuevo" in args
proy = Path([a for a in args if a != "--solo-nuevo"][0])
tmp = Path(tempfile.mkdtemp())
LLENO = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
SALIDA = ["-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-ac", "2"]


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


piezas = []
for o in sorted((proy / "tramos").glob("tramo-*.mp4")):
    n = proy / "flow" / o.name
    if not n.exists():
        sys.exit(f"Falta {n}: baja ese tramo de Flow primero.")
    dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(o)]).decode().strip()
    g, c = ("0", "1") if grande == "original" else ("1", "0")
    fc = (f"[1:v]{LLENO}[v]" if solo else
          f"[{g}:v]{LLENO}[bg];[{c}:v]fps=30,scale=330:-2,pad=iw+10:ih+10:5:5:white[sm];[bg][sm]overlay=(W-w)/2:H-h-280[v]")
    p = tmp / o.name
    ff("-i", str(o), "-i", str(n), "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-t", dur, *SALIDA, str(p))
    piezas.append(p)

av = proy / "avatar" / "avatar-final.mp4"
if av.exists():
    p = tmp / "zz-avatar.mp4"
    ff("-i", str(av), "-vf", LLENO, *SALIDA, str(p))
    piezas.append(p)

lista = tmp / "lista.txt"
lista.write_text("".join(f"file '{p}'\n" for p in piezas))
ff("-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(tmp / "unido.mp4"))
ff("-i", str(tmp / "unido.mp4"), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-ar", "48000", str(proy / "final.mp4"))
print(f"Listo: {proy / 'final.mp4'} ({len(piezas)} piezas)")
