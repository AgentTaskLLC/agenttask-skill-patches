---
name: avatar-mix
description: >-
  Crea un video 16:9 o 9:16 a partir de tus propias grabaciones a camara (un clip por escena),
  con montaje dinamico que alterna entre tu a pantalla completa, tu en una esquina sobre un
  fondo, y solo fondo, con transiciones, musica, SFX y subtitulos. Todo se monta en tu equipo.
  Acepta una URL o un guion. Usa cuando el usuario quiera un video presentado por el mismo a
  partir de una web o un guion.
---

> Modified by AgentTask on 2026-12-31: removed the paid HeyGen avatar and the Upload-Post publishing; you record your own clips and post the video yourself. See AGENTTASK-CHANGES.md.

# avatar-mix

Pipeline para producir un video 16:9 (1920x1080) y/o 9:16 donde **el usuario, grabado por él
mismo,** presenta contenido sobre fondos generados, con un montaje que va alternando 4 modos.
En este documento "avatar" es el clip de cámara del usuario (así se llaman los ficheros).

## Motores
- **Grabación propia** (móvil, webcam u OBS) → el presentador hablando, un clip por escena.
- **Tarjetas PIL** (por defecto) o **HyperFrames** (`npx hyperframes`, código abierto) → video de fondo.
- **FFmpeg** (`scripts/composite.py`) → montaje, transiciones, mezcla de audio.

Todo corre en el equipo del usuario; no se sube nada. **Preguntar antes de instalar o descargar**
algo: Pillow, y en modo `hyperframes` el paquete npm y Chrome. Las plantillas HTML cargan GSAP
desde un CDN público al renderizar.

## Configuración
- Copia `config/avatar.example.json` a `config/avatar.json` y ajusta marca, recuadro y audio.
- `config/avatar.json` está en `.gitignore` (es personal).
- Ejecuta los comandos desde la carpeta de este skill (contiene `scripts/`, `config/`, `templates/`).

## Plan de cámaras (al escribir el guion)
Si el usuario puede grabar con dos encuadres (plano medio / primer plano), intercalarlos por
escena da un **multicámara real**. Indicar en cada escena qué encuadre grabar (`look`):
- **Nunca dos escenas seguidas con el mismo encuadre** (si el presentador es visible en ambas).
- `fullscreen` en 16:9 o doble formato → grabar en horizontal; los verticales se recortarían.
- `side` y `corner` → cualquier orientación. En `corner` favorece un primer plano.
- Videos SOLO 9:16 (reels) → grabar en vertical.
- **El patrón debe cambiar en cada video** (qué modo sigue a cuál, dónde va el `side`…).

## Los 4 modos de escena
- `fullscreen` → avatar a pantalla completa (arranque siempre en este modo).
- `corner` → fondo a pantalla completa + avatar en recuadro PiP (webcam). **NO se borra el fondo**
  (borde + esquinas redondeadas). En **16:9** va abajo-derecha (`corner` en config, ~28%).
  En **9:16** va **centrado abajo y más grande** (`corner_9x16` en config: ~58%, `position: bottom-center`).
- `side` → split-screen: fondo full + **avatar en panel lateral a toda altura** (~42%, `side` en
  config, derecha por defecto). El `bg_visual` de estas escenas debe componer su contenido en la
  mitad IZQUIERDA (el panel tapa la derecha). En 9:16 cae automáticamente a `corner`.
- `bg_only` → solo el fondo; la voz del avatar sigue como locucion.
- **`enter: "slide"`** (opcional, en `corner`/`side`): el avatar entra deslizándose desde su borde
  (0.6s ease-out). Usar 1–2 veces por video, idealmente tras una escena `fullscreen` y con
  `transition: "cut"` en la escena anterior (con `fade` el avatar se ve doblado durante el cruce).

## Flujo (orden estricto por dependencias)

### 0. Config (una vez)
- `config/avatar.json`: marca y recuadro.
- Verificar entorno: `ffmpeg -version`, `python3 -c "import PIL"`, y para `hyperframes` `node -v` (>=22).

### 1. Entrada → guion por escenas
- Si la fuente es **URL** → `WebFetch` para extraer el contenido. Si es **guion**, usarlo tal cual.
- **El guion se escribe COMO SE HABLA, no como se escribe** (el usuario lo va a decir en voz alta). Reglas: frases cortas; preguntas retóricas ("¿Y esto qué
  significa?"); coletillas naturales ("ojo con esto", "y aquí viene lo bueno"); puntos suspensivos
  para forzar pausas; números redondeados como se dicen ("casi nueve mil euros", no "8.412,55").
  Nada de sintaxis "de blog" (subordinadas largas, conectores formales tipo "asimismo").
- Redactar el guion hablado y segmentarlo en escenas. Crear `work/<slug>/script.json`
  (ver `templates/script.example.json`). Reglas:
  - Escena 1 = `fullscreen`.
  - Alternar `corner` / `side` / `bg_only` / `fullscreen` segun el ritmo del contenido, siguiendo
    el **plan de cámaras**: patrón distinto en cada video.
  - Cada escena: `id`, `mode`, `narration`, `look` (encuadre a grabar), `enter`
    (opcional: `"slide"` en corner/side), `bg_visual` (`headline`, `subline`/`bullets`, `style`),
    `transition` (`fade`|`slide`|`cut`), `transition_after_sec`.
  - `style` de `bg_visual`: `title_card` | `bullets` | `fullbleed` | `screenshot` (con `image`).

### 2. Grabación del usuario — un clip por escena
- Entregar al usuario una lista para grabar: por escena, `id`, texto exacto, encuadre
  (horizontal/vertical, medio/primer plano) y tono:
  - **Hook / intro (escena 1):** energía alta, contacto visual directo.
  - **Explicación / desarrollo:** calmado, con pausas; gestos al mencionar números.
  - **CTA / cierre:** directo y cercano, más despacio.
- El usuario graba y deja (o indica dónde están) los ficheros. Guardarlos como
  `work/<slug>/clips/avatar_<id>.mp4`; si es otro formato, convertir con FFmpeg. Usar siempre una
  copia, nunca el original.
- Si faltan clips, parar y pedirlos. No inventar un presentador.
- En `bg_only` solo se usa el audio del clip, así que basta una locución.

### 3. Medir duraciones → completar script.json
- Para cada clip: `ffprobe -v error -show_entries format=duration -of default=nk=1:nw=1 clip`.
- Escribir `duration` (segundos) en cada escena de `script.json`. **Obligatorio** antes del paso 4.

### 4. Fondos (uno por escena → `work/<slug>/<bgdir>/<id>.mp4`)
**REGLA DE ORO (directriz del usuario):** los fondos deben ser **gráficos animados PROPIOS,
explicativos y visuales**, NO capturas de la web casi nunca. Generar nosotros con HyperFrames
mock-ups y data-viz que EXPLIQUEN el producto. Usar `hyperframes capture <url>` solo de forma
**puntual** (1 escena como mucho) cuando una prueba real aporte; no como recurso por defecto.

Componentes custom que funcionan muy bien (autorízalos en `work/<slug>/hf/index.html`):
  - **Chat del agente**: burbujas usuario/agente que entran en secuencia, con checks (✓ Conciliada…),
    adjuntos (📎 factura.pdf) y chips de preguntas. Comunica "todo desde un chat".
  - **Tarjeta de datos / conciliación**: card con **número que cuenta** (GSAP onUpdate → fmtEur con
    miles "8.412,55 €"), filas (cobros/comisiones/reembolsos) y sello "Conciliado". Para cifras/dinero.
  - **Hub de integraciones**: pill central "tu-app · API + MCP" → chips Claude/Cursor/ChatGPT + nota.
  - **Title cards** (intro/outro) y **flujos** (icono→agente→hecho).
  - **Badge de marca SIEMPRE** (directriz del usuario, 2026-07-09): logo + tagline arriba-izquierda
    en toda escena con gráficos (corner/side/bg_only), salvo reveals/title cards donde el wordmark
    grande ya es la firma, o videos marcados "sin marca". Ref: `.badge` en work/launch2/hf/index.html.
  - Estética de marca: bg #0b0f1a, accent #3ddc97, glows en deriva, entradas animadas, paneo/zoom suave.

Modo rápido sin gráficos ricos: `--mode card` (tarjetas PIL responsivas).

**Capturas reales de navegador como fondo (validado en claude-aikount, 2026-07-10):** para
tutoriales, grabar el flujo real con las tools de claude-in-chrome (`gif_creator`) → GIF→MP4 (`ffmpeg -vf fps=30`) en `work/<slug>/captures/`. El index.html dibuja solo
la `.capzone` (marco vacío) y `python3 scripts/overlay_captures.py --slug <slug> --aspect ...`
incrusta cada captura en su zona tras `make_bg` (lee `bg_visual.capture` + `zone_16x9`/`zone_9x16`
del script.json; congela el último frame con tpad; entra en t=1.2s). OJO: revisar que en las
capturas no salgan tokens/API keys (revocar antes de publicar) ni contenido no deseado (recortar
con `-t` si hace falta).

**Animaciones al ritmo de la voz (directriz del usuario — validado en mejor-ia-contabilidad):**
los elementos NO se pintan del tirón con staggers fijos; cada tile/burbuja/fila/sello aparece
cuando la narración dice exactamente eso. Flujo:
  1. Por cada escena con gráficos, transcribir el audio de su clip en local con tiempos por
     palabra (ver paso 6.5).
  2. Los tiempos ya son los del clip real; no hace falta escalar.
  3. Elegir la palabra-gatillo de cada elemento (ej.: tile "conciliar el banco" → palabra
     "conciliar"; sello "Conciliado" → la palabra final "conciliado"; chip Claude → "Claude";
     contador de dinero → "el dinero llega"). Poner esos tiempos como offsets absolutos en las
     animaciones GSAP del index.html (arrays tipo `const T2=[7.0,9.66,...]` por escena, comentando
     la palabra-gatillo de cada uno).
  4. Actualizar `sfx_manifest.json` con los MISMOS tiempos (pop al aparecer el elemento, chime en
     los checks, achievement en el sello final, coins al hablar de dinero).
  Si se regraba un clip, re-medir duraciones y volver a transcribir.

Flujo HyperFrames (v0.6.98, requiere Chrome — validado):
  1. **Dos proyectos** por formato: `work/<slug>/hf/` (16:9, root 1920x1080) y
     `work/<slug>/hf_9x16/` (vertical, root 1080x1920). `make_bg.py` elige por `--aspect`.
     Scaffold: `npx hyperframes init hf` (copiar package/hyperframes/meta.json al hf_9x16).
  2. Autorizar `index.html` con los componentes custom: cada escena = elementos `class="clip"` +
     `data-start`(acumulado)/`data-duration`(real)/`data-track-index`; timeline maestra paused en
     `window.__timelines["main"]`; `data-duration` del root = total. Solo lógica determinista.
  3. `python3 scripts/make_bg.py --slug <slug> --mode hyperframes --aspect 16:9|9:16`
     (renderiza el proyecto y trocea `renders/` en `<bgdir>/<id>.mp4`).

### 5. Musica / SFX — CONTEXTUAL POR VIDEO
Los ficheros de audio los aporta el usuario, con derecho a usarlos (propios, o de una biblioteca
libre). Se puede sugerir qué buscar, pero no descargar sin permiso.
- Musica → `assets/music.*` (opcional).
- SFX base: whoosh de transicion → `assets/sfx/whoosh.mp3` (opcional).
- SFX contextuales: leer el guion y proponer el efecto para cada momento. Ej.: "riser" en la
  intro, monedas al hablar de dinero, un "chime" cuando aparece un chat.
- Escribir el manifiesto `work/<slug>/sfx_manifest.json`:
  `[{ "scene": <id>, "offset": <seg desde inicio de la escena>, "file": "assets/sfx/x.mp3", "gain_db": -12 }]`
  (tambien admite `{"at": <seg en timeline final>}`).
- Sin musica ni SFX el montaje funciona igual.

### 6. Montaje (FFmpeg)
- `python3 scripts/composite.py --slug <slug> --aspect 16:9|9:16 [--music ...] [--whoosh assets/sfx/whoosh.mp3] [--sfx-manifest work/<slug>/sfx_manifest.json]`
- Produce `output/<slug>{_9x16}.mp4`, con los 4 modos, transiciones (`xfade`/`acrossfade`),
  musica con ducking (`sidechaincompress`) y SFX (con `alimiter` final).
  **La salida YA sale sin metadata** (composite.py llama a `strip_meta` al final). Un solo archivo limpio.
- **Pases de realismo automáticos** (todos activos por defecto, con flag para desactivar):
  - **Punch-in** en escenas `fullscreen`: zoom lento continuo 1.00→1.05 (1.04 en 9:16) durante
    toda la escena, la cámara nunca está quieta. **SIN cortes de encuadre** (directriz del
    usuario: el corte "multicam" no gusta; el zoom sí). Desactivar: `--no-punch`.
  - **Grading unificado**: eq (contraste/saturación) + viñeta suave sobre todas las escenas
    (avatar y fondos comparten look). El **grano fino va SOLO sobre el avatar** (frame completo
    en fullscreen, píxeles del PiP en corner) — **nunca sobre los gráficos de HyperFrames**
    (directriz del usuario: en gráficos no tiene sentido). Ajustable en `config/avatar.json` →
    `"grade": {contrast, saturation, vignette_angle, grain, enabled}`. Desactivar: `--no-grade`.
  - **Loudnorm final** a -14 LUFS / -1.5 dBTP (target YouTube/TikTok), sobre la mezcla completa.
    Desactivar: `--no-loudnorm`.
- **Doble formato sin regrabar**: los mismos clips sirven para 16:9 y 9:16. Atajo:
  `bash scripts/run.sh <slug> <musica> <card|hyperframes> both` genera las dos versiones (ya limpias).

### 6.5 Subtítulos estilo Hormozi (recomendado para 9:16 — Reels/TikTok)
Palabras grandes en MAYÚSCULAS, palabra activa resaltada en acento, animadas. Flujo:
- Timing por palabra: transcribir en local el audio de cada clip con una herramienta que dé tiempos
  por palabra (por ejemplo whisper.cpp, si el usuario la tiene o acepta instalarla):
  `ffmpeg -i clip -ar 16000 -ac 1 clip.wav` y luego transcribir. Guardar en
  `work/<slug>/captions_src.json`:
  `{"scenes": [{"id": 1, "tts_dur": <duracion del clip>, "words": [{"t": "Hola", "start": 0.1, "end": 0.4}]}]}`.
  CORREGIR nombres y marcas mal transcritos antes de quemar subs. Sin transcripción, omitir los subtítulos.
- `python3 scripts/make_captions.py --slug <slug> --aspect 9:16` → genera `work/<slug>/hf_captions/`
  (proyecto HyperFrames transparente; escala cada escena a la duración real del clip y evita solapes).
- `python3 scripts/burn_captions.py --slug <slug> --aspect 9:16` → renderiza el MOV con alfa
  (ProRes 4444), hace el overlay, **deja la salida sin metadata** y borra el MOV. Produce
  `output/<slug>_9x16_subs.mp4` (un solo archivo limpio).
  - Detalles internos: MOV (no WebM; el VP9-alpha no overlaya bien con este FFmpeg). `capY` (~60% alto)
    coloca los subs por encima del avatar (bottom-center).

### 7. Entregar
- Mostrar la ruta de `output/<slug>.mp4` y un resumen de escenas/duracion.
- **Los MP4 de `output/` ya salen sin metadata** (encoder/fecha/handler) — no hay doble versión.
  `scripts/strip_meta.sh` queda disponible por si hay que limpiar un fichero externo.

### 8. Publicar
La publicación la hace el usuario en cada red. Ofrecer título, descripción y hashtags para copiar.
- Regla: **vertical → TikTok/Reels/Shorts/Threads · horizontal → YouTube/LinkedIn/Facebook/X**.
- Si el video lleva una cara o voz generada con IA, recordar al usuario que lo declare en la red.

## Atajo determinista
Pasos 3-6 (cuando ya existen `clips/avatar_<id>.mp4`): `bash scripts/run.sh <slug> [musica]`.

## Estructura por proyecto (work/<slug>/)
- `script.json` (guion+duraciones), `clips/avatar_<id>.mp4` (grabaciones del usuario),
- `hf/` (proyecto HyperFrames 16:9) y `hf_9x16/` (proyecto HyperFrames vertical),
- `hf/captured/` (solo si se usó `hyperframes capture` puntual),
- `bg/` y `bg_9x16/` (fondos troceados por escena), `sfx_manifest.json`.

## Notas
- `config/avatar.json`: marca, `corner` (PiP 16:9) y `corner_9x16` (PiP vertical: bottom-center, ~58%).
- Si `make_bg --mode card` no encuentra fuente TTF, instalar fuentes o usar `--mode hyperframes`.
- El FFmpeg de Homebrew de esta maquina **no trae `drawtext`** (sin libfreetype): las tarjetas PIL
  se renderizan con Pillow. Los gráficos ricos van por HyperFrames (Chrome headless).
