#!/usr/bin/env python3
"""Su voz clonada con ElevenLabs (llave en .env). Solo Python, sin instalar nada.

  python3 scripts/voz.py clonar <audio_de_su_voz> "<su nombre>"   → guarda ELEVENLABS_VOICE_ID en .env
  python3 scripts/voz.py cambiar <video_avatar.mp4> <salida.mp4>    → cambia la voz del avatar por la suya (mismos tiempos, la boca coincide)
  python3 scripts/voz.py saldo                                       → cuántos créditos le quedan
"""
import json, subprocess, sys, tempfile, urllib.request, uuid
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"


def env():
    return dict(l.split("=", 1) for l in ENV.read_text().splitlines() if "=" in l and not l.startswith("#"))


def api(ruta, campos=None, archivos=None, metodo="POST"):
    b = uuid.uuid4().hex
    cuerpo = b""
    for k, v in (campos or {}).items():
        cuerpo += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    for k, f in (archivos or {}).items():
        cuerpo += f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{Path(f).name}"\r\n\r\n'.encode()
        cuerpo += Path(f).read_bytes() + b"\r\n"
    cuerpo += f"--{b}--\r\n".encode()
    req = urllib.request.Request("https://api.elevenlabs.io" + ruta, data=cuerpo if metodo == "POST" else None, method=metodo,
                                 headers={"xi-api-key": env()["ELEVENLABS_API_KEY"].strip(),
                                          "Content-Type": f"multipart/form-data; boundary={b}"})
    with urllib.request.urlopen(req) as r:
        return r.read()


accion = sys.argv[1]
if accion == "saldo":
    s = json.loads(api("/v1/user/subscription", metodo="GET"))
    print(f"Plan {s['tier']}: le quedan {s['character_limit'] - s['character_count']} créditos.")
elif accion == "clonar":
    r = json.loads(api("/v1/voices/add", {"name": sys.argv[3], "remove_background_noise": "true"}, {"files": sys.argv[2]}))
    texto = ENV.read_text().rstrip("\n") + f"\nELEVENLABS_VOICE_ID={r['voice_id']}\n"
    ENV.write_text(texto)
    print(f"Voz clonada ✅ ({r['voice_id']})")
elif accion == "cambiar":
    video, salida = sys.argv[2], sys.argv[3]
    tmp = Path(tempfile.mkdtemp())
    wav = tmp / "voz.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "44100", str(wav)], check=True)
    audio = api(f"/v1/speech-to-speech/{env()['ELEVENLABS_VOICE_ID'].strip()}?output_format=mp3_44100_128",
                {"model_id": "eleven_multilingual_sts_v2", "remove_background_noise": "true"}, {"audio": str(wav)})
    nueva = tmp / "nueva.mp3"
    nueva.write_bytes(audio)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", str(nueva), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-shortest", salida], check=True)
    print(f"Listo con su voz: {salida}")
