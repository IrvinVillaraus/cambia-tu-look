# Google Flow con Claude in Chrome

Usa su Chrome y su cuenta. Nunca escribas su contraseña. Una sola generación a la vez (x1).

## Subir un archivo sin abrir el selector
El selector de archivos de la computadora no se puede usar desde aquí. Haz esto:
1. Abre su proyecto en Flow. Si no hay, crea uno con «Nuevo proyecto».
2. Corre con `javascript_tool`, antes de hacer clic en Subir:
   ```js
   window.__oc=HTMLInputElement.prototype.click;
   HTMLInputElement.prototype.click=function(){ if(this.type==='file'){ this.setAttribute('aria-label','subir archivo'); Object.assign(this.style,{display:'block',position:'fixed',top:'10px',left:'400px',width:'200px',height:'30px',zIndex:99999}); document.body.appendChild(this); return;} return window.__oc.call(this)}; 'ok'
   ```
3. Haz clic en el **+** de arriba a la derecha → **Subir**.
4. `find` «subir archivo» → `file_upload` con todas las rutas juntas (tramos y foto en una sola subida).
   - La primera vez, Flow muestra «Derechos para usar este video». Que **ella** toque «Acepto»: es su contenido.
5. Restaura el clic normal: `HTMLInputElement.prototype.click=window.__oc`.
6. Espera a que el archivo termine de procesarse; la miniatura deja de verse borrosa.

## Cambio de look (un tramo)
1. Abre el tramo subido (clic en su miniatura). Abajo dice «Describe cómo editar este video».
2. Modelo: **Omni 1.2 Flash**.
3. Lee el costo en el menú del modelo («La generación consumirá N puntos»).
   - La edición sale en 720p: unos 3 puntos por segundo (8.5 s = 24 puntos).
   - El 360p cuesta un tercio, pero Flow solo deja elegirlo desde «Ajustes» cuando aparece el aviso de saldo.
   - Con 50 puntos al día alcanzan unos 16 s en 720p. Planea los tramos de hoy y deja el resto y el avatar para mañana.
4. Escribe el prompt y envíalo con la flecha:

   > Cambia su ropa por {ROPA}. Cambia el fondo por {FONDO}. {Si eligió peinado: Cambia su peinado a {PEINADO}.} Conserva exactamente su cara, {su cabello, si no cambia}, su boca, sus gestos, sus manos y sus movimientos; solo cambian {lo que eligió}.

5. Tarda de 2 a 4 minutos. Revisa cada 30 s con una captura.
6. **Si sale «No se ha podido generar este video»:**
   - Flow devuelve los puntos.
   - Reintenta una sola vez con el prompt más corto.
   - Si vuelve a fallar, díselo.
7. **Si el botón de enviar sale rojo** («No tienes saldo suficiente»):
   - Baja a 360p.
   - Si aun así no alcanza, se sigue mañana con los 50 puntos nuevos.
8. **Descarga:** ícono de descarga arriba → «720p, tamaño original». El archivo cae en Descargas como `<nombre>_xxxx.mp4`; muévelo a `flow/tramo-NN.mp4`.
9. **Tramo siguiente:** vuelve al proyecto (flecha ←) y repite con el siguiente tramo.

## Retrato medido (primero, para que la cara sea ella)
En una hoja de 9 fotos cada cara sale chiquita y Flow la cambia. Por eso primero se hace un retrato de cerca.
1. Imagen · Nano Banana Pro · 9:16. Agrega sus 2 fotos de frente.
2. Prompt:

   > Retrato fotorrealista de estudio, de los hombros para arriba, de frente, de EXACTAMENTE esta misma mujer de las fotos (cópiala tal cual, sin embellecerla). {DESCRIPCIÓN de rasgos.py}. {Maquillaje y peinado como en sus fotos}. Sonriendo. Fondo gris claro liso, luz suave.

3. Descárgalo en 2K y compáralo con `rasgos.py comparar`. Si algo sale ❌, edítalo con «¿Qué quieres cambiar?» pidiendo solo ese rasgo (más o menos).

## Hoja de perfiles (para que el avatar respete sus facciones)
1. Sube su foto de cuerpo con el mismo truco. Usa como referencia el retrato aprobado (para la cara) y la foto de cuerpo (para su complexión).
2. En el cuadro principal, en Ajustes elige **Imagen**, **Nano Banana Pro** y **9:16**. Agrega sus fotos como referencia.
3. Prompt (mismo formato que la hoja modelo, una cuadrícula de 3×3):

   > Hoja de personaje fotorrealista de esta misma persona: una cuadrícula de 3 por 3 (9 fotos del pecho para arriba) sobre fondo gris claro liso de estudio, con la misma luz suave en todas, con {ROPA}{y peinado {PEINADO}, si lo eligió}.
   > - Fila 1, de frente: seria, sonriendo con dientes y hablando con la boca entreabierta.
   > - Fila 2: tres cuartos a la izquierda, casi perfil izquierdo y tres cuartos a la derecha.
   > - Fila 3: perfil completo, de frente con la cabeza un poco abajo y media sonrisa, y de frente un poco girada a la derecha.
   >
   > Es una mujer de {EDAD} años, mide {ESTATURA} y tiene complexión {COMPLEXIÓN}: conserva exactamente su cuerpo, sus hombros, su cuello, sus mejillas y el tamaño de su cara. No la adelgaces, no la hagas más pequeña ni más joven. Conserva exactamente sus facciones, su tono de piel, sus ojos, su nariz, su boca, sus lunares y sus lentes si los usa. Sin texto ni marcos.
   >
   > Revisa la hoja contra sus fotos antes de enseñársela: cara, cuello, hombros y complexión deben ser los suyos. Si se ve más delgada o más pequeña, repítela.

4. Las imágenes no gastan créditos. Si no se parece, repite cambiando una cosa a la vez.
5. Descárgala a `avatar/hoja-perfiles.png`.

## Avatar (cierre del video)
1. Usa como ingredientes el **retrato aprobado** (cara) y la **hoja de perfiles** (cuerpo y ropa).
2. En el cuadro principal del proyecto («¿Qué quieres crear?»), en Ajustes elige:
   - Video;
   - **Ingredientes**;
   - 9:16;
   - Omni 1.2 Flash.
3. Agrega la hoja de perfiles como ingrediente.
4. Prompt:

   > La mujer de la hoja de perfiles ({EDAD} años, {ESTATURA}, complexión {COMPLEXIÓN}; conserva su cuerpo y su cara tal cual, sin adelgazarla), con {ROPA} y {FONDO}, mira a la cámara y dice en español latino, con tono cálido y sonriente: «{TEXTO DEL CIERRE}». Plano medio, cámara fija, luz suave. Conserva exactamente sus facciones de la hoja. Sin subtítulos, sin texto ni letras en pantalla.

5. Duración de 8 s: el texto debe tener unas 15 palabras. En el plan gratis el máximo es de 10 s.
   - Sin nombres de marcas en lo que dice: «No se pudo generar el audio» suele salir con nombres como Claude o Flow.
   - Flow devuelve los créditos si falla. Reintenta una sola vez con la frase más corta.
6. Descárgalo a `avatar/avatar-flow.mp4`. La voz que trae se reemplaza con la suya con el Voice Changer de ElevenLabs (SKILL.md, sección 4).
