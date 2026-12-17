---
name: portada_generator
description: Genera el prompt y la imagen de portada para carruseles. Se ejecuta DENTRO de carrusel_creator como Fase 07, inmediatamente después de la Fase 06 (Carrusel HTML). Decide entre foto/montaje (cara) o vector plana (forma), respeta la regla universal de nunca texto en imágenes, y genera en proporción 3:4 para recorte posterior a 4:5.
---

# Skill: Portada Generator (Fase 07 — Integrada en Carrusel Creator)

## Propósito y Rol

Generar la **portada del carrusel** — el slide que detiene el scroll. Esta skill se ejecuta **dentro de `carrusel_creator`** como **Fase 07**, inmediatamente después de la **Fase 06 (Carrusel HTML)**, ya que la portada se trabaja aparte de los slides de contenido.

**Diferencia clave:** Los slides de contenido usan HTML (color + texto). La **portada incorpora una imagen generada** y se compone de forma independiente.

**Orden de ejecución obligatorio:**
```
Fase 04 → Fase 05 → Fase 06 (Carrusel HTML) → Fase 07 (Portada Generator) → Fase 08 (Visual Enhancer)
```

---

## Proceso de Decisión para Portadas

### Paso 1: Cara vs. Forma

Antes de generar la imagen, aplicar esta prueba rápida:

| Pregunta | Respuesta | Decisión |
|----------|-----------|----------|
| El tema tiene persona, cuerpo, producto o escena? | Sí | **FOTO / MONTAJE** |
| El tema representa un mapa, flujo, comparación, dato o concepto? | Sí | **VECTOR PLANO** |

#### CARA → Foto o Montaje
- Persona, cuerpo, producto, escena, situación real
- **Criterio:** cuando el contenido depende de un sujeto reconocible o de una escena, una imagen fotográfica o un montaje comunica mejor. Un dibujo plano podría verse débil o poco natural.

#### FORMA → Ilustración Vectorial Plana
- Mapa, flujo, comparación, diagrama, dato visual, concepto abstracto
- **Criterio:** cuando lo importante es una estructura, relación o concepto visual, el vector aporta información. Una foto en estos casos sería principalmente decorativa.

### Paso 2: Si es «Forma», especificar el vector correctamente

El prompt debe definir explícitamente:

1. **Estilo:** ilustración vectorial plana
2. **Acabado:** sin sombras, sin degradados, sin efectos 3D
3. **Color:** utilizar únicamente los códigos de color exactos del Design System
4. **Contenido:** describir brevemente qué elementos deben aparecer y cómo se relacionan
5. **Proporción:** 3:4

> Aunque el carrusel final utiliza una proporción 4:5, se solicita 3:4 durante la generación porque suele funcionar mejor con las herramientas de generación de imágenes. posteriormente, la imagen se recorta ligeramente arriba y abajo al montarla en el carrusel.

### Paso 3: Regla Universal — Nunca texto dentro de la imagen

Esta regla aplica **tanto para fotos/montajes como para vectores**:

**Nunca pedirle a la IA que escriba texto dentro de la imagen.**

Los generadores pueden producir: palabras inventadas, errores ortográficos, letras adicionales, caracteres deformados, acentos incorrectos.

Por eso, **todo texto debe agregarse posteriormente durante la composición del slide**.

El prompt de generación debe incluir explícitamente:

> **No text, no letters, no words, no typography, no labels inside the image.**

---

## Herramientas de Generación

| Herramienta | Estado | Uso |
|-------------|--------|-----|
| **Nanobana MCP** | Disponible (servidor local) | Generación de imágenes 3D/editorial |
| **GPT Image 2** | Externo (API) | Generación fotorrealista |
| **Runway** | Externo (API) | Generación de video/imagen |

Si existe un MCP activo como Nanobana, se incluye en el proceso. Si no, se prepara el prompt para uso manual con GPT Image 2 o Runway.

---

## Output: Prompt para Generar Portada

### Template de Prompt

Ver: [templates/portada_prompt_template.md](templates/portada_prompt_template.md)

### Estructura del Prompt

```
SCROLL-STOPPING CAROUSEL COVER.

Topic: [TOPIC]
Hook: [HOOK / CURIOSITY GAP]
Visual metaphor: [ONE VISUAL IDEA]
Subject: [MAIN SUBJECT]
Tension: [WHAT IS UNEXPECTED]
Composition: [SUBJECT POSITION + NEGATIVE SPACE]
Style: [PHOTO / VECTOR / COLLAGE]
Brand colors: [HEX CODES]
Background: [DESCRIPTION]
Format: 3:4, safe composition for 4:5 crop.

Make it instantly understandable at thumbnail size,
visually striking, conceptually clear, minimal and non-generic.

No text, no words, no letters, no typography, no numbers,
no labels, no logos.

VISUAL DIRECTION:

Create a dynamic, topic-adaptive editorial visual style.

The image must be consistent with the brand voice and Design System,
while adapting its visual expression to the specific topic.

BRAND = CONSTANT:
[brand personality]
[brand colors / HEX]
[visual principles]
[design language]

EXPRESSION = ADAPTIVE:
Choose the most appropriate visual treatment for the topic:
photography, editorial illustration, flat vector, collage,
conceptual composition, diagrammatic visualization, etc.

The chosen style should be determined by the subject matter,
not by a fixed template.

For the hook, prioritize:
- immediate visual recognition
- strong focal point
- curiosity
- visual tension
- unexpected or memorable composition
- thumbnail readability
- clear hierarchy
- emotional or intellectual impact

Keep the result distinctive, contemporary and brand-native.
Avoid generic stock imagery, generic AI aesthetics and unnecessary
visual effects.

Do not add visual elements that do not contribute to the concept.

NO TEXT:
No text, words, letters, typography, numbers, labels or logos
inside the generated image.
```

---

## Flujo de Ejecución (Fase 07 dentro de Carrusel Creator)

### Precondición

Esta fase se ejecuta **después de la Fase 06 (Carrusel HTML)**. Los slides HTML ya están generados en `storage/runs/carousel-slices/{Dia}/html/`.

### Entradas

- `04_carousel_blueprint.json` (del skill 04)
- `05_final_copy.json` (del skill 05)
- Design System de marca

### Proceso

1. Leer blueprint y copy del día
2. Identificar el tema y hook de la portada
3. Aplicar decisión: Cara vs. Forma
4. Generar prompt de portada según template
5. Si hay MCP activo (Nanobana): generar imagen automáticamente
6. Si no hay MCP: entregar prompt listo para GPT Image 2 o Runway
7. Guardar en: `storage/runs/Carousel-slices/{Dia}/portada/`

### Salidas

| Archivo | Descripción |
|---------|-------------|
| `portada/prompt.txt` | Prompt completo para generación |
| `portada/portada.png` | Imagen generada (si hay MCP activo) |
| `portada/metadata.json` | Metadatos de generación |

---

## Ejemplo de Decisión

### Tema: "No es falta de voluntad: las apps están diseñadas para retenerlo"

| Paso | Decisión |
|------|----------|
| Cara vs. Forma | **CARA** — involucra personas (adolescente) y escena |
| Tipo de imagen | Foto / montaje |
| Proporción | 3:4 (recortar a 4:5 después) |
| Texto | Nunca dentro de la imagen |
| Herramienta | Nanobana MCP o GPT Image 2 |

---

## Archivos y Enlaces

- [portada_prompt_template.md](templates/portada_prompt_template.md): Template completo de prompt
- [carrusel_creator](../carrusel_creator/SKILL.md): Skill orquestador (Fase 07)
- [06_carrusel-html](../carrusel-html/SKILL.md): Skill de slides HTML (Fase 06 — ejecutada antes)
