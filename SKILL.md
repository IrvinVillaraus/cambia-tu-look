---
name: cambia-tu-look
description: Cambia tu look (Una Mujer a la Vez). Toma el video que la alumna grabó en su casa y, con Google Flow, le cambia el fondo, la ropa y, si quiere, el peinado, conservando sus gestos y su voz. Arma el antes y después y lo cierra con su avatar hablando con su voz clonada en ElevenLabs. Úsalo cuando diga «cámbiame el look», «cámbiame la escena», «quiero grabar en otro lugar», «hazme mi avatar» o «como el video de la chica».
---

# Cambia tu look

`<raíz>` es la carpeta de este archivo. Cada video vive en `proyectos/<AAAA-MM-DD-tema>/`, con las subcarpetas:
- `crudo/`
- `tramos/`
- `flow/`
- `avatar/`

No se usan llaves: ElevenLabs entra por su conector en Claude.

| Para | Comando (desde `<raíz>`) |
|---|---|
| Revisar e instalar | `python3 scripts/doctor.py --fix` (en Windows: `python scripts\doctor.py --fix`) |
| Cortar su video en tramos | `python3 scripts/tramos.py proyectos/<p>/crudo/<video> proyectos/<p>/tramos` |
| Medir su cara | `PY scripts/rasgos.py describir <fotos de su cara>` (PY = `.venv/bin/python`; en Windows `.venv\Scripts\python.exe`) |
| Comparar avatar contra ella | `PY scripts/rasgos.py comparar <foto real> <imagen generada>` |
| Video final | `python3 scripts/armar.py proyectos/<p>` |

---

## 1 · Revisar que tenga todo

Corre `doctor.py --fix`. Por cada ❌ explícale en una línea qué es y resuélvelo con ella, un paso por mensaje:

1. **ffmpeg y Chrome:** los instala `doctor.py`. Si pide contraseña, que la escriba ella.
2. **Claude in Chrome:**
   1. Instalar: https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn → Agregar a Chrome.
   2. Fijarla con la pieza de rompecabezas → pin de Claude.
   3. Iniciar sesión con su cuenta de Claude.
   4. Pruébalo tú con `tabs_context_mcp`. Si responde, ✅.
3. **Google Flow con su cuenta de Google:** abre https://labs.google/fx/tools/flow en su Chrome con `navigate`. Si pide iniciar sesión, que lo haga ella. Google regala 50 créditos al día.
4. **ElevenLabs, para su voz clonada (con el conector, sin llaves):**
   1. Crear su cuenta: https://elevenlabs.io/app/sign-up.
   2. Plan **Starter**: 1 dólar el primer mes, luego 6 dólares. El clon de voz no viene en el plan gratis. Página: https://elevenlabs.io/app/subscription. Lo paga ella.
   3. En Claude: **Configuración → Conectores → busca «ElevenLabs» → Conectar** → inicia sesión con su cuenta → Permitir.
   4. Pruébalo tú listando sus voces con el conector. Si responde, ✅.

## 2 · Cuestionario con botones (AskUserQuestion, una pregunta a la vez)

1. **Estilo:** Elegante · Ejecutiva · Casual chic · Glam.

   | Estilo | Ropa | Fondo |
   |---|---|---|
   | Elegante | Blazer crema entallado, blusa de seda blanca, collar fino dorado | Sala moderna con librero, plantas y luz cálida de tarde |
   | Ejecutiva | Traje sastre azul marino, blusa blanca | Oficina con ventanal y ciudad de día |
   | Casual chic | Suéter fino color arena, aretes pequeños | Café bonito con luz natural |
   | Glam | Top de satín con brillo, aretes largos | Terraza de noche con luces cálidas |

   Puede escribir el suyo o mandar una foto de referencia.

2. **Qué cambiar** (multiSelect): Fondo · Ropa · Peinado.
   - Fondo y ropa vienen marcados.
   - **El peinado solo se cambia si ella lo marca.**
3. **Peinado** (solo si lo marcó): Trenzas · Ondas suaves · Lacio pulido · Chongo elegante.
4. **Cómo se ve el final:**
   - Tu original en grande y el nuevo look chico (por defecto).
   - Al revés.
   - Solo el nuevo look.
5. **Pídele sus 4 recursos**, uno por mensaje. Que los arrastre al chat o a `proyectos/<p>/crudo/`:
   1. Su video de 20 a 60 s: de frente, con buena luz, cara y torso visibles.
   2. Un audio de 1 a 2 min hablando natural, para clonar su voz. Puede ser una nota de voz.
   3. **Fotos para su avatar:**
      - 2 de frente, arreglada como sale en sus videos, con el maquillaje y el peinado que le gustan;
      - una de cuerpo completo, donde se vea su complexión;
      - con buena luz y sin lentes de sol.
      Pregúntale si prefiere otro vestido para su avatar.
      Pregúntale también su estatura, su complexión y su edad. Son para que el avatar sea ella tal cual, sin adelgazarla ni hacerla más pequeña.
   4. El texto del cierre: unas 20 palabras, lo que su avatar dirá al final. Si no lo tiene, escríbanlo juntas con su tono.

## 3 · El cambio de look en Flow (automático, sigue `references/flow.md`)

1. `tramos.py`: cortes de hasta 9.5 s en sus pausas.
2. **Costo:** dile cuánto gasta y espera su «sí».
   - 9 puntos por tramo en 360p.
   - 27 puntos por tramo en 720p.
   - Google regala 50 al día.
   - Si no alcanza hoy, ofrécele hacer el resto mañana.
3. Por cada tramo:
   1. Súbelo a Flow.
   2. Escribe el prompt con lo que eligió.
   3. Genera con Omni 1.2 Flash.
   4. Descárgalo en tamaño original a `flow/tramo-NN.mp4`.

   Usa el mismo prompt en todos los tramos para que el look no cambie.

## 4 · Su avatar con su voz clonada

1. **Clona su voz con el conector de ElevenLabs**, solo la primera vez:
   - Sube su audio y crea la voz «<su nombre>».
   - Guarda el voice_id en `proyectos/voz.txt`.
   - Si ya existe, sáltalo.
2. **Retrato y hoja de perfiles** (`references/flow.md`, «Retrato medido» y «Hoja de perfiles»):
   1. Mide su cara con `rasgos.py describir` en sus 2 fotos de frente.
   2. Genera un **retrato de cerca** con esa descripción exacta.
   3. Compáralo con `rasgos.py comparar` y corrige solo lo que salga ❌, hasta que salga ✅ o casi. Las imágenes no gastan créditos.
   4. Enséñale el retrato junto a su foto y espera su OK. Debe gustarle cómo se ve.
   5. Arma la hoja de 3×3 con el retrato para la cara y la foto de cuerpo para su complexión. Guárdala en `avatar/hoja-perfiles.png`.
3. **Flow genera el avatar con el retrato y la hoja como ingredientes** (`references/flow.md`, «Avatar»):
   - Ella dice el texto del cierre, con el mismo look y fondo.
   - Descárgalo a `avatar/avatar-flow.mp4`.
4. **Su voz en el avatar, con el conector de ElevenLabs:**
   1. Saca el audio: `ffmpeg -i avatar/avatar-flow.mp4 -vn avatar/voz-flow.mp3`.
   2. En un flow de ElevenLabs, súbelo y conéctalo a un nodo **Voice Changer** con su voice_id.
   3. Antes de correrlo, dile el costo: el conector lo da con `estimate_only`. Son unos 170 créditos por 10 s.
   4. Baja el audio a `avatar/voz-ella.mp3` y únelo:
      `ffmpeg -i avatar/avatar-flow.mp4 -i avatar/voz-ella.mp3 -map 0:v -map 1:a -c:v copy -shortest avatar/avatar-final.mp4`
   5. La voz conserva los tiempos, así que la boca coincide.
   6. **Si suena apagada o triste:** el Voice Changer copia la emoción de la voz de Flow.
      1. Genera la frase con su voz en ElevenLabs usando el modelo eleven_v4 y etiquetas de emoción, por ejemplo `[excited, cheerful]` o `[warm, upbeat]`.
      2. Ubica dónde empieza cada frase en el audio de Flow con `silencedetect`.
      3. Acomoda cada frase en su lugar con `atempo`. Que no quede más de 20 % más rápida o más lenta.

## 5 · Video final y revisión

1. `armar.py proyectos/<p>` con la opción que eligió. El avatar queda al final.
2. **Revisa antes de enseñarlo:** saca una hoja de cuadros (`ffmpeg -i final.mp4 -vf fps=1,scale=180:-1,tile=6x3 hoja.jpg`) y mírala.
   - La cara sigue siendo ella. Flow a veces la afina un poco; si se nota mucho, ofrece repetir ese tramo.
   - La boca coincide con la voz.
   - No hay dedos, aretes ni letras deformes.
   - El recuadro no tapa la cara.
3. Ábrele `final.mp4`. Pregúntale si quiere otro estilo, solo una propuesta a la vez.
