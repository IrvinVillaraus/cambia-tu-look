#!/usr/bin/env python3
"""Mide los rasgos de su cara para que el avatar se parezca a ella (usa .venv con mediapipe).

  PY scripts/rasgos.py describir <foto1> [<foto2>...]        → medidas promedio + descripción lista para Flow
  PY scripts/rasgos.py comparar <foto_real> <foto_generada>   → qué rasgo se desvió y cómo pedir que se corrija
"""
import math, sys
import cv2, mediapipe as mp

fm = mp.solutions.face_mesh.FaceMesh(static_image_mode=True, refine_landmarks=True, max_num_faces=1)


def medir(f):
    im = cv2.imread(f); h, w = im.shape[:2]
    r = fm.process(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
    if not r.multi_face_landmarks:
        sys.exit(f"No encontré una cara de frente en {f}.")
    L = [(p.x * w, p.y * h) for p in r.multi_face_landmarks[0].landmark]
    d = lambda a, b: math.dist(L[a], L[b])
    pom = d(234, 454); ojo = (d(33, 133) + d(362, 263)) / 2; boca = d(61, 291)
    return {"largo": d(10, 152) / pom, "barbilla": d(149, 378) / pom, "ojo": ojo / pom,
            "separacion": d(133, 362) / ojo, "nariz": d(129, 358) / pom, "boca": boca / pom,
            "labios": d(0, 17) / boca}


def promedio(fotos):
    ms = [medir(f) for f in fotos]
    return {k: sum(m[k] for m in ms) / len(ms) for k in ms[0]}


def describir(m):
    forma = "ovalado, más largo que ancho" if m["largo"] >= 1.18 else "redondo, casi tan ancho como largo"
    barb = "se afina hacia una barbilla pequeña" if m["barbilla"] < 0.45 else "con barbilla ancha y suave"
    ojos = "grandes" if m["ojo"] >= 0.205 else "medianos"
    sep = "algo juntos" if m["separacion"] < 1.32 else "separados"
    nariz = "nariz de aletas anchas con punta definida" if m["nariz"] >= 0.32 else "nariz delgada"
    labios = "labios carnosos" if m["labios"] >= 0.42 else "labios delgados"
    return (f"Rostro {forma} (alto {m['largo']:.2f} veces el ancho de los pómulos) que {barb}. "
            f"Ojos {ojos} y {sep} (separación de {m['separacion']:.2f} veces un ojo). {nariz.capitalize()}. "
            f"{labios.capitalize()}, boca de {m['boca']:.2f} veces el ancho de los pómulos.")


NOMBRES = {"largo": "largo de la cara", "barbilla": "ancho de la barbilla", "ojo": "tamaño de los ojos",
           "separacion": "separación de los ojos", "nariz": "ancho de la nariz", "boca": "ancho de la boca",
           "labios": "grosor de los labios"}

if __name__ == "__main__":
    assert "ovalado" in describir({"largo": 1.22, "barbilla": 0.43, "ojo": 0.21, "separacion": 1.25,
                                   "nariz": 0.32, "boca": 0.40, "labios": 0.5})  # autoprueba
    accion, fotos = sys.argv[1], sys.argv[2:]
    if accion == "describir":
        m = promedio(fotos)
        print({k: round(v, 3) for k, v in m.items()}); print(describir(m))
    elif accion == "comparar":
        real, gen = medir(fotos[0]), medir(fotos[1])
        malos = [(k, real[k], gen[k]) for k in real if abs(gen[k] - real[k]) / real[k] > 0.06]
        for k, r, g in malos:
            print(f"❌ {NOMBRES[k]}: real {r:.2f}, salió {g:.2f} → pide que sea {'más' if r > g else 'menos'}.")
        print("✅ Se parece en todo lo medido." if not malos else f"Corrige {len(malos)} rasgo(s) y vuelve a medir.")
