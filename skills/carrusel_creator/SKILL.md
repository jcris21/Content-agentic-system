---
name: carrusel_creator
description: Ejecuta la cadena completa de generación de carruseles (04 Carousel Architect + 05 Copywriter + 06 Carrusel HTML + 07 Portada Generator + 08 Visual Enhancer Nanobana) día por día desde el calendario semanal. Genera un carrusel a la vez y solicita feedback antes de continuar al siguiente día.
---

# Skill: Carrusel Creator (Cadena Completa Día por Día)

## Propósito y Rol

Ejecutar la **cadena completa de producción de carruseles** para cada día del calendario semanal, starting desde **Lunes**. Este skill orquesta los tres skills de producción:

1. **04 Carousel Architect** — Blueprint narrativo y estructura de slides
2. **05 Copywriter** — Micro-copy quirúrgico para cada slide
3. **06 Carrusel HTML** — Slides HTML de 1080x1350 con design system
4. **07 Portada Generator** — Prompt e imagen de portada (cara vs. forma)
5. **08 Visual Enhancer Nanobana** — Prompts visuales y dirección de arte

**Regla de oro**: Se genera **UN carrusel a la vez**. Al finalizar cada carrusel, el skill **debe solicitar feedback** al usuario antes de continuar con el siguiente día.

---

## Entradas Requeridas

- **Calendario Semanal**: `storage/calendario_semanal_actual.md` (generado por `03_calendar_generator`)
- **Brand & ICP**: `config/brand_icp_defaults.json`
- **Arquetipos**: `skills/04_carousel_architect/archetypes/`
- **Config Nanobana**: `skills/06_visual_enhancer_nanobana/mcp_nanobana_config.json`

---

## Salidas Producidas

### Estructura de Almacenamiento Obligatoria

```
storage/runs/Carousel-slices/
├── Lunes/
│   ├── slice1.png
│   ├── slice2.png
│   ├── ...
│   ├── sliceN.png
│   ├── 04_carousel_blueprint.json
│   ├── 05_final_copy.json
│   ├── 06_visual_prompts.json
│   ├── html/
│   │   ├── slide1.html
│   │   ├── slide2.html
│   │   ├── ...
│   │   ├── slideN.html
│   │   └── index.html
│   ├── portada/
│   │   ├── prompt.txt
│   │   ├── portada.png
│   │   └── metadata.json
│   └── CAROUSEL_COMPLETE_PREVIEW.md
├── Martes/
│   ├── slice1.png
│   ├── ...
│   └── CAROUSEL_COMPLETE_PREVIEW.md
├── Miercoles/
├── Jueves/
├── Viernes/
├── Sabado/
└── Domingo/
```

### Archivos por Carrusel

| Archivo | Contenido |
|---------|-----------|
| `slice1.png` ... `sliceN.png` | Imágenes generadas por Nanobana (4:5, 1080x1350) |
| `04_carousel_blueprint.json` | Blueprint narrativo con arquetipo y roles |
| `05_final_copy.json` | Micro-copy de cada slide + captions IG/LinkedIn |
| `06_visual_prompts.json` | Prompts visuales + dirección de arte |
| `html/slide1.html` ... `slideN.html` | Slides HTML de 1080x1350 listos para captura |
| `html/index.html` | Index con todos los slides para navegación |
| `portada/prompt.txt` | Prompt completo para generación de portada |
| `portada/portada.png` | Imagen de portada generada (si hay MCP activo) |
| `portada/metadata.json` | Metadatos de generación de portada |
| `CAROUSEL_COMPLETE_PREVIEW.md` | Preview unificado en Markdown |

---

## Flujo de Ejecución Día por Día

### Paso 0: Inicialización

1. Leer `storage/calendario_semanal_actual.md`
2. Extraer los 7 días con sus ángulos, giros y citas textuales
3. Leer `config/brand_icp_defaults.json` para identidad visual
4. Crear directorio base: `storage/runs/Carousel-slices/`

### Paso 1-7: Por Cada Día (Lunes → Domingo)

Para cada día del calendario, ejecutar la cadena completa:

#### Fase 04: Carousel Architect

**Input**: Ángulo del día (titular + giro + cita VoC)

**Proceso**:
1. Seleccionar arquetipo óptimo según el giro aplicado:
   - `1. Explicar el mecanismo` → `02_visual_metaphor` o `07_framework`
   - `2. Quitar culpa` → `09_myth_vs_truth` o `01_positive_vs_negative`
   - `3. El Caso` → `08_before_after` o `03_comic_vignette`
   - `4. Comparación` → `01_positive_vs_negative` o `08_before_after`
   - `5. Responder objeción` → `09_myth_vs_truth` o `05_action_consequence`

2. Construir blueprint de 5-8 slides con estructura universal:
   - Slide 01: SCROLL_STOPPER
   - Slide 02: ICP_TENSION
   - Slides 03-N: INSIGHT_SOLUTION
   - Slide N-1: ACTIONABLE_TAKEAWAY
   - Slide N: CTA

3. Guardar en: `storage/runs/Carousel-slices/{Dia}/04_carousel_blueprint.json`

#### Fase 05: Copywriter

**Input**: Blueprint del carrusel + Brand context

**Proceso**:
1. Redactar micro-copy para cada slide (máx 40 palabras, máx 3 ideas por slide)
2. Crear caption para Instagram (hook + body + CTA + hashtags)
3. Crear caption para LinkedIn (titular + artículo + pregunta + hashtags)
4. Guardar en: `storage/runs/Carousel-slices/{Dia}/05_final_copy.json`

#### Fase 06: Carrusel HTML

**Input**: Blueprint (04) + Copy (05) + Design System

**Proceso**:
1. Leer blueprint y copy del día
2. Generar slides HTML de 1080x1350 con:
   - Colores exactos del design system
   - Tipografía: Syne (titulares) + Inter (labels)
   - Forma: border radii (12px, 16px, 999px, 8px, 0px)
   - Alternancia de fondos: oscuro/claril
   - Portada con fondo vacío (imagen se monta aparte)
   - Último slide = cierre fijo
3. Guardar en: `storage/runs/Carousel-slices/{Dia}/html/slide1.html` ... `slideN.html`
4. Generar index.html para navegación

**Comando**:
```bash
python skills/carrusel-html/generate_html_slides.py --day {Dia}
```

#### Fase 07: Portada Generator

**Input**: Blueprint (04) + Copy (05) + Design System

**Proceso**:
1. Identificar tema y hook de la portada
2. Aplicar decisión: **Cara vs. Forma**
   - Cara (persona, cuerpo, producto, escena) → Foto / montaje
   - Forma (mapa, flujo, comparación, dato, concepto) → Vector plano
3. Generar prompt de portada según template
4. Si hay MCP activo (Nanobana): generar imagen automáticamente
5. Si no hay MCP: entregar prompt listo para GPT Image 2 o Runway
6. Guardar en: `storage/runs/Carousel-slices/{Dia}/portada/`

**Reglas universales**:
- Proporción de generación: **3:4** (recortar a 4:5 después)
- **NUNCA texto dentro de la imagen**
- Todo texto se agrega en la composición final del slide

#### Fase 08: Visual Enhancer Nanobana

**Input**: Blueprint + Copy + Brand visual identity

**Proceso**:
1. Definir dirección de arte global (paleta, estilo, iluminación)
2. Generar prompt visual para cada slide usando la plantilla:
   - Sujeto central + Metáfora + Composición + Iluminación + Espacio negativo
3. Definir safe zones para texto (top, bottom, left, right)
4. Guardar en: `storage/runs/Carousel-slices/{Dia}/06_visual_prompts.json`

#### Generación de Imágenes

**Para cada slide**:
1. Usar el prompt visual generado
2. Aplicar paleta de marca: `#0D0F12` (fondo), `#00F5A0` (acento), `#7928CA` (secundario)
3. Aspect ratio: 4:5 (1080x1350 px)
4. Guardar como: `storage/runs/Carousel-slices/{Dia}/slice{N}.png`

#### Preview Unificado

Generar `CAROUSEL_COMPLETE_PREVIEW.md` con:
- Estructura del carrusel
- Copy de cada slide
- Prompts visuales
- Captions para redes

---

## Mapeo de Giros a Arquetipos

| Giro | Arquetipo Recomendado | Alternativa |
|------|----------------------|-------------|
| 1. Explicar el mecanismo | `02_visual_metaphor` | `07_framework` |
| 2. Quitar culpa | `09_myth_vs_truth` | `01_positive_vs_negative` |
| 3. El Caso | `08_before_after` | `03_comic_vignette` |
| 4. Comparación | `01_positive_vs_negative` | `08_before_after` |
| 5. Responder objeción | `09_myth_vs_truth` | `05_action_consequence` |

---

## Reglas Estrictas

### Control de Calidad

1. **Un carrusel a la vez**: Nunca generar más de un carrusel sin feedback del usuario
2. **Feedback obligatorio**: Al finalizar cada carrusel, presentar resumen y preguntar:
   - "¿Deseas continuar con el siguiente día (Martes)?"
   - "¿Algún ajuste a este carrusel antes de continuar?"
3. **Consistencia visual**: Mismo seed de estilo para todos los slides del carrusel
4. **Espacio negativo**: Mínimo 40-50% del slide libre para texto

### Validación de Copy

1. Máximo 40 palabras por slide (excepto takeaway)
2. Titulares de 4-8 palabras
3. Sin palabras prohibidas de la marca
4. Citas VoC textuales sin alterar
5. Máximo 3 ideas por slide
6. Información adicional va al caption, no a los slides

### Validación Visual

1. Paleta consistente: `#0D0F12`, `#00F5A0`, `#7928CA`
2. Aspect ratio 4:5 (1080x1350)
3. Safe zones definidas para texto
4. Estilo: Dark mode editorial minimalism
5. **Variación de portada**: Cada portada cambia en al menos 2 de 3 elementos (color, tipo de imagen, composición) respecto a la anterior

---

## Ejemplo de Ejecución

### Input: Lunes

```markdown
**Ángulo**: "No es falta de voluntad: las apps están diseñadas para retenerlo, la escuela no enseña a construir"
**Giro**: 2. Quitar culpa
**Cita VoC**: "Pasa horas pegado a la pantalla consumiendo TikTok y videojuegos, pero no crea nada productivo"
```

### Output: Lunes

1. **Arquetipo seleccionado**: `09_myth_vs_truth`
2. **Slides generados**: 9 slides
3. **Archivos creados**:
   - `storage/runs/Carousel-slices/Lunes/04_carousel_blueprint.json`
   - `storage/runs/Carousel-slices/Lunes/05_final_copy.json`
   - `storage/runs/Carousel-slices/Lunes/06_visual_prompts.json`
   - `storage/runs/Carousel-slices/Lunes/html/slide1.html` ... `slide9.html`
   - `storage/runs/Carousel-slices/Lunes/html/index.html`
   - `storage/runs/Carousel-slices/Lunes/portada/prompt.txt`
   - `storage/runs/Carousel-slices/Lunes/portada/portada.png`
   - `storage/runs/Carousel-slices/Lunes/slice1.png` ... `slice9.png`
   - `storage/runs/Carousel-slices/Lunes/CAROUSEL_COMPLETE_PREVIEW.md`

4. **Feedback solicitado**:
   > "Carrusel del Lunes generado exitosamente. 9 slides con arquetipo 'Myth vs Truth'. ¿Deseas continuar con el Martes o algún ajuste?"

---

## Manejo de Errores

| Error | Acción |
|-------|--------|
| Calendario no encontrado | Solicitar generación previa con `03_calendar_generator` |
| Brand config no encontrado | Usar valores por defecto o solicitar configuración |
| Fallo en generación de imagen | Reintentar con prompt simplificado |
| Feedback negativo | Regenerar carrusel con ajustes solicitados |

---

## Archivos y Enlaces

- [calendario_semanal_template.md](templates/calendario_semanal_template.md): Plantilla del calendario semanal
- [04_carousel_architect](../04_carousel_architect/SKILL.md): Skill de arquitectura narrativa
- [05_copywriter](../05_copywriter/SKILL.md): Skill de redacción de micro-copy
- [06_carrusel-html](../carrusel-html/SKILL.md): Skill de generación de slides HTML
- [07_portada_generator](../portada_generator/SKILL.md): Skill de generación de portada
- [08_visual_enhancer_nanobana](../06_visual_enhancer_nanobana/SKILL.md): Skill de generación visual
