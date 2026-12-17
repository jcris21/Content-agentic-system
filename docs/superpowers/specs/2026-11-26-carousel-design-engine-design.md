# Carousel Design Engine — Diseño

Fecha: 2026-11-26 · Estado: borrador para aprobación

## 1. Intención y porqué

El sistema ya encadena skills (00 Brand/ICP → 01 Research → 02 Strategy → 03 Calendar → 04 Architect → 05 Copywriter) y produce el texto de cada slide. La etapa crítica que falta resolver es el **diseño del layout**: convertir ese texto en slides que (a) respeten con exactitud tipografía, color y recursos de la marca en cada slide, (b) **no sean siempre la misma plantilla**, sino que cada carrusel tenga una distribución distinta elegida para maximizar engagement según principios de storytelling y psicología, y (c) sea **determinístico** (código, no un LLM dibujando) para garantizar consistencia y reproducibilidad.

El sistema es para las **marcas propias del usuario** (hoy RUVN; también CreaNovas y Nexus Mind existen en el repo). Lo que cambia por marca es el contexto (brand ICP, voz, calendario) y la identidad visual; **el motor de producción del carrusel es uno solo, idéntico para todas**.

Referencia visual canónica: el carrusel RUVN de 10 slides que entregó el usuario (revelación, tesis, pasos 01–04, insight, cierre; la portada no se entregó). Las imágenes deben copiarse a `brands/ruvn/reference/` como fixture de regresión.

## 2. Objetivos, no-objetivos, anti-objetivos

**Objetivos**
- Biblioteca única de layouts parametrizados por tokens + reglas de estilo de cada marca.
- Planner determinístico con seed: mismo input + seed → mismo diseño; seed distinto → distribución distinta y válida.
- Reglas de engagement explícitas y testeables (no "criterio estético" implícito).
- Portada opcional con **video hook en loop**: deja un slot central reservado; el usuario lo confirma por flag.
- Dos formatos de salida desde el mismo HTML: **static** (PNG/PDF) y **motion** (MP4 por slide con 2D motion graphics GSAP y elementos 3D Three.js puntuales), render/ensamblado con **HyperFrames** en local.
- QA automático que bloquea la salida si hay overflow, contraste insuficiente o texto ilegible.

**No-objetivos (por ahora)**
- Publicación automática vía API de Instagram/LinkedIn (fase posterior; el output queda listo para publicar).
- Generación de imágenes con Nanobana/portada IA: sigue como skill aparte; este motor solo reserva/usa slots.
- Marcas de terceros/clientes.
- Editor visual.

**Anti-objetivos (fracaso aunque "funcione")**
- Que dos carruseles consecutivos de la misma marca se vean como la misma plantilla con distinto texto.
- Que una slide rompa la marca (fuente sustituta, color fuera de paleta, logo mal puesto).
- Que el LLM decida píxeles, tamaños o colores.
- Texto cortado, desbordado o ilegible en móvil.
- Que la variante motion sea no determinística (dos renders del mismo input dan frames distintos).

## 3. Restricciones

- Canvas 1080×1350 (4:5) para IG y LinkedIn. LinkedIn se exporta como PDF (documento).
- **El carrusel documento de LinkedIn no admite video**: con hook video, la portada de LinkedIn usa un frame (poster) del video; el MP4 aplica solo a IG. Motion en LinkedIn: flag `--li-motion pdf|video` (default `pdf`; `video` = un único video vertical concatenado).
- IG: carrusel de hasta 20 ítems, video por ítem ≤ 60 s. Clips motion por slide: 4–8 s.
- Rango de slides: **7–11** (de `config/engine_config.json`; ver §9).
- Windows local; Python 3.11+, Playwright (ya en uso), Node para HyperFrames/GSAP/Three, ffmpeg.
- Fuentes servidas localmente desde `brands/<marca>/assets/fonts` (sin CDN en render).

## 4. Estado actual (lo que se reemplaza)

- `skills/06_carrusel-html/generate_html_slides.py`: una plantilla centrada, fondo alternado por paridad, tokens de CreaNovas hardcodeados, cierre hardcodeado, sin escape HTML, font-size fijo, sin medición de overflow.
- `pipelines/render_slides_png.py`: espera fija 1500 ms, sin `document.fonts.ready`.
- `pipelines/schemas/05_final_copy.json` no coincide con la salida real (`caption_instagram` vs `instagram_caption`, falta `slide_index`) y nada valida.
- Tres identidades en conflicto: CreaNovas (código), Nexus Mind (`config/brand_icp_defaults.json`), RUVN (referencias).
- README desactualizado (no documenta 06 HTML / 07 portada / 08 Nanobana; rutas `carrusel-html` vs `06_carrusel-html`).

## 5. Approaches considerados

**A. Solo tokens por marca** — colores/fuentes/logo; layouts idénticos. Simple, pero las marcas se parecen estructuralmente y una marca sin serif itálica pierde recursos.

**B. Tokens + reglas de estilo por marca, biblioteca de layouts única (ELEGIDO)** — cada marca declara tokens y además qué layouts permite, arcos de color, recursos on/off, alineación y fallbacks de voz. El planner respeta esas reglas. Un motor, marcas diferenciadas. ~20% más de trabajo que A.

**C. Biblioteca de layouts por marca** — máxima fidelidad, pero multiplica mantenimiento y contradice "un solo motor".

El usuario eligió **B**.

## 6. Diseño

### 6.1 Paquete de marca

```
brands/<brand_id>/
├── brand_icp.json        # voz, ICP, tabúes (contexto skills 00–05)
├── calendar/             # calendario de la marca
├── tokens.json           # diseño
├── style_rules.json      # comportamiento del planner para la marca
├── assets/fonts/*.woff2, logo_dark.svg, logo_light.svg
└── reference/            # imágenes de referencia + copy fixture
```

CLI: `--brand ruvn`. `config/brand_icp_defaults.json` queda como alias de compatibilidad hacia la marca default.

`tokens.json` (RUVN, valores extraídos de las referencias; afinar en F1):
```json
{
  "canvas": {"w": 1080, "h": 1350, "margin_x": 66, "margin_top": 110, "margin_bottom": 96},
  "color": {
    "ink": "#0A0A0A", "cream": "#F2EADF", "signal": "#E84A23",
    "lime": "#E5FF00", "surface": "#151515", "muted": "#8A8A8A", "ghost": "#1E1E1E", "white": "#FFFFFF"
  },
  "surfaces": {
    "dark":   {"bg": "ink",    "fg": "white", "accent": "signal", "kicker_mark": "lime",   "muted": "muted"},
    "signal": {"bg": "signal", "fg": "ink",   "accent": "ink",    "kicker_mark": "ink",    "muted": "ink"},
    "cream":  {"bg": "cream",  "fg": "ink",   "accent": "signal", "kicker_mark": "signal", "muted": "muted"}
  },
  "voices": {
    "display": {"family": "Anton", "transform": "uppercase", "tracking": "-0.01em", "leading": 0.92},
    "accent":  {"family": "Instrument Serif", "style": "italic", "tracking": "-0.02em", "leading": 1.0},
    "body":    {"family": "Inter", "weight": 400, "leading": 1.45},
    "meta":    {"family": "JetBrains Mono", "transform": "uppercase", "tracking": "0.25em"}
  },
  "type_scale": {"display_max": 260, "display_min": 72, "accent_max": 220, "accent_min": 44, "body": 40, "body_min": 30, "meta": 22},
  "logo": {"position": "bottom-left", "height": 44},
  "counter": {"position": "bottom-right", "format": "{i:02d} / {n:02d}"},
  "kicker": {"mark": "*", "position": "top-left"}
}
```
Familias exactas: Anton / Instrument Serif / Inter / JetBrains Mono son la mejor coincidencia visual; si existen las fuentes reales de marca, se usan esas.

`style_rules.json` (RUVN):
```json
{
  "allowed_layouts": ["*"],
  "features": {"ghost_numeral": true, "highlight_bar": true, "numbered_cards": true, "radius": 0},
  "alignment": "left",
  "voice_fallbacks": {},
  "color_arcs": {
    "editorial": {"thesis": "signal", "insight": "cream", "default": "dark"},
    "early_jolt": {"reveal": "signal", "summary": "cream", "default": "dark"}
  },
  "max_signal_surfaces": 2,
  "max_cream_surfaces": 2
}
```
Los arcos se expresan **por beat narrativo**, no por posición, así funcionan para cualquier N. Una marca sin serif itálica declara `"voice_fallbacks": {"accent": "display"}` y el remate se renderiza en display con color accent.

### 6.2 Contrato de contenido (Copywriter v2 → `05_content_spec.json`)

El LLM decide **qué se dice y qué forma tiene**; nunca tamaños, colores ni layout.

**Reparto entre skills (llamada del diseñador):** el blueprint 04 decide número de slides, `role` y `beat` de cada slide (es estructura narrativa); el copywriter 05 v2 decide `content_shape`, texto, `emphasis`, `punchline`, `items`. Por eso F2 incluye actualizar el schema 04 (añadir `beat`) y la skill 04. El planner **valida** la secuencia de beats (exactamente una `thesis` como máximo, slide 2 con beat `reveal|thesis|hook`, existe un slide ACTIONABLE_TAKEAWAY) y, si no se cumple, aplica fallbacks deterministas (p. ej. tratar el primer `insight` como `thesis` para el arco de color) registrándolo en `reasons[]`, en vez de fallar.

```json
{
  "brand_id": "ruvn",
  "archetype": "04_step_by_step",
  "slides": [
    {
      "slide_index": 6,
      "role": "INSIGHT_SOLUTION",
      "beat": "step",
      "content_shape": "headline_body",
      "kicker": "PASO 03 / 04",
      "headline": {"text": "Prompts con dirección, no descripción.", "emphasis": ["dirección"]},
      "body": "Describir es decir qué hay. Dirigir es decir qué quieres que sienta el que lo vea.",
      "punchline": "No le pidas a la IA que diseñe. Pídele que ejecute tu visión.",
      "items": null,
      "step": {"i": 3, "n": 4}
    }
  ],
  "cta": {"keyword": "TUTORIAL", "promise": "Te mando la clase completa", "channel": "DM"},
  "caption_instagram": {"hook": "...", "body": "...", "cta": "...", "hashtags": ["..."]},
  "caption_linkedin":  {"titular": "...", "articulo": "...", "pregunta": "...", "hashtags": ["..."]}
}
```

- `role`: `SCROLL_STOPPER | ICP_TENSION | INSIGHT_SOLUTION | ACTIONABLE_TAKEAWAY | CTA` (igual que blueprint 04).
- `beat`: `hook | reveal | thesis | step | proof | contrast | quote | insight | summary | cta`.
- `content_shape`: `statement | headline_body | quote | compare | mixed_contrast | cta_steps | list`.
- `headline.emphasis`: subcadenas exactas del headline que el layout destaca (barra highlight, color accent o cambio a voz accent).
- `punchline`: remate ≤ 12 palabras → voz accent.
- `items`: para `compare` = `[{"label":"ASÍ NO","text":"...","caption":"..."}, {"label":"ASÍ SÍ",...}]`; para `list`/`cta_steps` = `[{"title","sub"}]`.
- `step`: `{"i","n"}` para secuencias.

Límites (schema + validador): headline ≤ 9 palabras / 60 chars (quote ≤ 8 palabras), body ≤ 35 palabras, punchline ≤ 12 palabras, items ≤ 4, emphasis ⊂ headline.

Adaptador `legacy_copy_adapter.py`: mapea el formato antiguo (`headline/subheadline/body_text/top_badge`) a content_spec con `content_shape="headline_body"` y beats inferidos por posición, para no romper runs existentes.

### 6.3 Biblioteca de layouts

Cada layout = `layouts/<id>/template.html.j2` + `layouts/<id>/layout.json`. Los 8 iniciales salen de las referencias:

| id | Referencia | shapes | roles típicos | superficies |
|---|---|---|---|---|
| `statement_fullbleed` | Tesis (naranja) | statement | ICP_TENSION, INSIGHT | signal, dark, cream |
| `reveal_ghost_numeral` | Revelación | headline_body | ICP_TENSION, INSIGHT | dark, cream |
| `headline_body_punch` | Paso 01 | headline_body | INSIGHT | dark, cream |
| `compare_split` | Paso 02 | compare | INSIGHT | dark, cream |
| `highlight_bar` | Paso 03 | headline_body (emphasis req.) | INSIGHT, SCROLL_STOPPER | dark |
| `quote_giant` | Paso 04 | quote | INSIGHT, TAKEAWAY | dark, cream |
| `mixed_contrast` | Insight | mixed_contrast, statement | TAKEAWAY, INSIGHT | cream, dark |
| `cta_steps` | Cierre | cta_steps | CTA | dark |

Más dos portadas nuevas en el mismo lenguaje: `cover_type_only` y `cover_hook_video`.

`layout.json` declara geometría y compatibilidad:
```json
{
  "id": "highlight_bar",
  "shapes": ["headline_body"],
  "roles": ["SCROLL_STOPPER", "INSIGHT_SOLUTION"],
  "beats": ["step", "contrast", "hook"],
  "surfaces": ["dark"],
  "visual_weight": 2,
  "requires": {"emphasis": true, "features": ["highlight_bar"]},
  "capacity": {"headline_chars": [12, 48], "body_words": [0, 40]},
  "boxes": {
    "headline":  {"voice": "display", "x": 66, "y": 420,  "w": 948, "h": 560, "fit": "shrink", "min": 96, "max": 210},
    "body":      {"voice": "body",    "x": 66, "y": 1040, "w": 900, "h": 160, "fit": "shrink", "min": 30, "max": 40},
    "punchline": {"voice": "accent",  "x": 66, "y": 1200, "w": 948, "h": 80,  "fit": "shrink", "min": 44, "max": 64}
  },
  "chrome": {"kicker": true, "logo": true, "counter": true, "ghost_numeral": false},
  "motion": "preset_highlight_wipe"
}
```
`boxes` es la verdad geométrica: el renderer los usa y el QA los verifica. Kicker, logo y contador son un partial común → consistencia garantizada.

### 6.4 Layout planner (determinístico)

Entrada: content_spec + tokens + style_rules + layouts + `seed` + `hook_video: bool`.
Salida: `06_layout_plan.json` — por slide: `layout_id`, `surface`, `reasons[]`; global: `seed`, `color_arc`, `score`, versión del motor.

Seed default = entero derivado de `sha256(brand_id + run_id)`; override con `--seed`.

1. **Filtro duro** por slide: shape, role, capacidad, features de marca, superficie permitida. Si `hook_video` → slide 1 = `cover_hook_video`; si no → portada elegida entre layouts con role SCROLL_STOPPER. Slide N → layout con role CTA.
2. **Arco de color**: elegido con el seed entre los `color_arcs` de la marca; asigna superficie por beat, respetando máximos y la superficie que admita el layout.
3. **Beam search** (ancho 8) sobre la secuencia con score:
   - +3 layout encaja con beat; +2 con role.
   - −5 mismo layout que la slide anterior; −2 por cada uso extra del mismo layout en el carrusel.
   - −4 tres superficies iguales seguidas salvo `dark` (dark es el "silencio" de la marca).
   - +3 *pattern interrupt*: cambio de superficie en la slide `thesis` y en el rango N-3…N-2.
   - +2 *peak-end*: layout de mayor `visual_weight` en ACTIONABLE_TAKEAWAY.
4. **Desempate** con PRNG sembrado (`random.Random(seed)`). Pesos en `engine/planner_weights.json`.

Reglas psicológicas materializadas en layouts/QA: curiosity gap en portada (headline ≤ 7 palabras), un solo punto focal (un único elemento display ≥ 150px), lectura en F (alineación izquierda en RUVN), progreso `PASO i / n` (Zeigarnik), CTA en ≤ 2 pasos con una keyword, **slide 2 como segundo hook** (IG re-muestra carruseles desde la slide 2; debe funcionar sola, el planner le da layout de alto peso visual).

### 6.5 Renderer + fit

- Jinja2 con `autoescape=True`. Un HTML por slide, fuentes por `@font-face` locales.
- **Fit-text en navegador**: script común que, tras `document.fonts.ready`, hace búsqueda binaria de font-size por box (`min`..`max`) hasta que el contenido cabe en `w×h`. Publica `window.__fitReport` y `document.body.dataset.fitDone="1"`. Playwright espera ese atributo (no timeouts fijos).
- Si un box no cabe en `min` → el planner prueba el siguiente candidato del beam (máx. 3) antes de fallar con error claro indicando slide y campo a recortar.

### 6.6 QA gate (Playwright)

Falla la corrida si alguna slide:
- tiene overflow de un box o elementos fuera de la safe area;
- tiene meta < 20px, body < 30px;
- contraste < 4.5:1 en body o < 3:1 en display (WCAG);
- usa un color fuera de `tokens.color` o una familia fuera de `tokens.voices` (estilos computados);
- con hook video: un nodo de texto intersecta el slot.
Genera `qa_report.json` + `preview.png` (contact sheet).

### 6.7 Export static

- `slides/slide01.png … slideNN.png` (1080×1350).
- `linkedin.pdf` (una página por slide).
- Con hook video:
  - `slide01_overlay.png` con **canal alfa** en el slot.
  - `slide01_slot.json`: `{"x","y","w","h","fit":"cover","loop":true}`.
  - Con `--hook-video <path>`: **composición automática con ffmpeg** → `slide01.mp4` (clip escalado/recortado al slot, loop hasta 6 s o duración del clip, overlay encima, sin audio salvo que el clip lo tenga). Sin archivo: queda overlay + slot para edición manual.
  - LinkedIn: `slide01.png` usa un frame del video, o un placeholder de marca si no hay video.
- Slot default 1080×810 centrado entre bandas de texto (superior: kicker + headline ≤ 7 palabras; inferior: sub + "desliza"). Variante a sangre completa con texto sobre gradiente, elegible por el planner.

### 6.8 Variante motion

- Mismo HTML + timeline GSAP por layout (`motion/presets/*.js`): mask-reveal de líneas display, entrada por palabra de la voz accent, wipe de la barra highlight, conteo del numeral fantasma, stagger de tarjetas CTA. 4–8 s por slide; termina en *hold* para loop limpio.
- **Three.js hero**: componentes opcionales en 1–3 slides (p. ej. numeral fantasma extruido 3D, objeto metafórico). El tiempo de la escena **se deriva de la timeline (seek)**, nunca de `requestAnimationFrame`/`Date.now()`. Colores/materiales solo desde tokens. El planner decide qué slides llevan hero (por `visual_weight`, máx. 3).
- Render con **HyperFrames** local. Su API real se valida en un spike (F6.0) antes de comprometer el diseño; **fallback**: Playwright con reloj virtual + captura por frame + ffmpeg.
- Salida: `motion/slide01.mp4 … slideNN.mp4` (H.264, 1080×1350, 30 fps); opcional `motion/linkedin_reel.mp4`.

### 6.9 Orquestación y CLI

```
python -m engine.cli render \
  --brand ruvn --run-dir storage/runs/<brand>/<YYYYMMDD>_<slug> \
  --format static|motion --platform ig|li|both \
  [--hook-video <path>|none] [--seed N] [--li-motion pdf|video]
```
`carrusel_creator` lo invoca tras 05. La pregunta "¿portada con video hook?" la hace la skill al usuario y se traduce al flag. Run:
```
storage/runs/<brand>/<YYYYMMDD>_<slug>/
  04_carousel_blueprint.json, 05_content_spec.json, 06_layout_plan.json,
  html/, slides/, motion/, linkedin.pdf, qa_report.json, preview.png
```

### 6.10 Estructura de código

```
engine/
  brand.py, content_spec.py, legacy_copy_adapter.py, layouts.py,
  planner.py, render.py, browser.py, qa.py,
  export_static.py, export_motion.py, cli.py, planner_weights.json
layouts/<id>/template.html.j2, layout.json
layouts/_partials/chrome.html.j2, fit.js
motion/presets/*.js, motion/three/*.js
brands/<id>/...
tests/unit, tests/property, tests/visual, tests/e2e
```
Dataclasses `frozen=True` para tokens, layout specs y plan. Archivos < 400 líneas. `skills/06_carrusel-html/generate_html_slides.py` queda como wrapper delgado que llama al CLI (compatibilidad), y su SKILL.md se actualiza.

## 7. Pruebas

- **Unit**: carga/validación de tokens y style_rules; schema content_spec (válidos/inválidos, emphasis no subcadena); adaptador legacy con el run `Lunes`.
- **Property (Hypothesis)** sobre el planner: determinismo; nunca mismo layout consecutivo; slide 1/N correctos; respeta features/superficies; 20 seeds sobre el mismo spec → ≥ 5 planes distintos.
- **Visual regression**: reproducir las 8 slides de referencia RUVN (copy en `brands/ruvn/reference/copy.json`, layout y superficie forzados) con SSIM ≥ 0.90; umbral ajustable tras F1 si logo/fuentes reales difieren.
- **Fit/QA fuzz**: 500 specs aleatorios dentro de límites → 0 fallos tras reintentos.
- **E2E static**: fixture RUVN → CLI → N PNG 1080×1350, PDF de N páginas, qa_report limpio; con `--hook-video fixtures/loop.mp4` → `slide01.mp4` válido (ffprobe: dimensiones, duración, codec).
- **E2E motion**: 2 slides renderizadas dos veces → hashes de frames idénticos; duración/fps correctos.
- Cobertura ≥ 80% en `engine/`.

## 8. Mejoras (ganchos, fuera del alcance inicial)

- Registrar `layout_plan` + seed por post y cruzar con métricas (saves, shares, swipe-through). Los pesos del planner pasan de reglas a priors ajustados con un bandit por marca.
- Publicación automática (IG Graph API, LinkedIn API).

## 9. Llamadas tomadas por el diseñador (revisar)

1. Rango 7–11 slides (engine_config) en lugar del 5–8 de la skill HTML.
2. Fuentes RUVN aproximadas hasta tener las reales.
3. Slot de video default 1080×810 centrado; variante a sangre completa disponible.
4. LinkedIn con motion → PDF por defecto.
5. Seed default derivado de brand + run_id.
6. `dark` es superficie "silencio"; signal/cream máx. 2 por carrusel.
7. Formato antiguo de copy soportado vía adaptador.
8. Beats los define 04; shapes y texto los define 05 (ver 6.2).
9. Generación del nuevo motor en `engine/` (paquete Python) en vez de dentro de `skills/`, porque es código compartido por todas las marcas; las skills quedan como instrucciones que lo invocan.

## 10. Queda al constructor

Valores exactos de pesos, posiciones finas de boxes por layout, diseño de las dos portadas nuevas, presets de motion, HyperFrames vs fallback según spike, estructura interna de tests.

## 11. Fases

F0 saneamiento (paquete de marca, fuentes locales, schemas, escape, README) → F1 tokens RUVN + 8 layouts + regresión visual → F2 content_spec + skill 05 v2 + adaptador → F3 planner → F4 fit + QA gate → F5 export static + hook video ffmpeg → F6 motion (F6.0 spike HyperFrames) → F7 CLI + carrusel_creator + E2E.
