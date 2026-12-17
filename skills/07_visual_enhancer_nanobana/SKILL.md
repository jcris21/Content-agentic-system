---
name: 06_visual_enhancer_nanobana
description: Skill basada en MCP (Model Context Protocol) que traduce el blueprint narrativo y el micro-copy en prompts de arte visual y dirección estética de alta resolución usando Nano Banana.
---

# Skill 06: Visual Enhancer (MCP Nanobana)

## Propósito y Rol

Elevar el atractivo visual de cada slide al estándar editorial de élite. Utiliza las capacidades de **Nano Banana** (renderizado fotorrealista/3D de alta fidelidad, consistencia estilística y razonamiento visual) a través de un servidor **MCP (Model Context Protocol)** para generar prompts visuales descriptivos, layouts con espacio negativo para texto y coherencia visual en todo el carrusel de 5 a 8 slides. Cada portada debe cambiar en al menos 2 de 3 elementos (color, tipo de imagen, composición) respecto a la portada anterior.

## Servidor MCP Implementado

El servidor MCP está implementado en Python y ubicado en:

```
skills/06_visual_enhancer_nanobana/mcp_nanobana_server.py
```

### Herramientas Disponibles

| Herramienta | Descripción |
|-------------|-------------|
| `generate_slide_art` | Genera una imagen de slide a partir de un prompt estructurado |
| `apply_carousel_theme` | Aplica paleta y estilo consistente a todo el carrusel |

### Parámetros de `generate_slide_art`

| Parámetro | Tipo | Descripción |
|-----------|------|-------------|
| `prompt` | string | Prompt descriptivo en lenguaje natural (obligatorio) |
| `aspect_ratio` | string | `4:5` (1080x1350) o `1:1` (1080x1080) |
| `slide_index` | integer | Índice del slide (1-8) |
| `safe_zone_for_text` | string | `top_half`, `bottom_half`, `left_side`, `right_side` |
| `style_seed` | string | Semilla de estilo para consistencia visual |
| `day` | string | Día del calendario (Lunes, Martes, etc.) |

### Ejemplo de Uso

```python
from mcp_nanobana_server import NanobanaMCPServer

server = NanobanaMCPServer()

# Generar un slide
result = server.generate_slide_art(
    prompt="A dramatic 3D composition of a glowing glass cube...",
    slide_index=1,
    aspect_ratio="4:5",
    safe_zone_for_text="top_half",
    style_seed="creanovas_lunes_2026",
    day="Lunes"
)

# Aplicar tema al carrusel
theme = server.apply_carousel_theme(
    palette=["#0D0F12", "#00F5A0", "#7928CA"],
    aesthetic_style="dark_mode_editorial_tech",
    typography_overlay_safe=True
)
```

## Prueba de Conexión

Para verificar que el servidor MCP funciona correctamente:

```bash
python skills/06_visual_enhancer_nanobana/test_mcp_connection.py
```

## Entradas Requeridas

- Contexto de Identidad Visual de Marca (`00_brand_icp_core`).
- Blueprint de Carrusel y Arquetipo (`04_carousel_architect`).
- Micro-copy de cada lámina (`05_copywriter`).
- Calendario Semanal Seleccionado (7 Días) (`calendario_semanal_actual`)

## Salidas Producidas

- `VisualDirectionOutput`:
  - **Global Art Direction**: Estilo estético unificado (ej. *Dark Editorial Minimalism con renders 3D de vidrio esmerilado e iluminación de acento neón*).
  - **Slide-by-Slide Visual Prompts**: Prompt descriptivo en lenguaje natural optimizado para Nano Banana para cada slide (01 a 08).
  - **Layout Coordinates**: Ubicación recomendada del texto (Top-Left, Center, Bottom-Right) para no competir con el arte.
  - **Metadata MCP**: Parámetros de ratio (4:5 / 1080x1350), semillas de consistencia (seeds) y referencias de estilo.

## Reglas Estéticas Clave

1. **Espacio Negativo Obligatorio (Negative Space)**: Al menos el 40-50% del slide debe estar libre de elementos visuales saturados para garantizar legibilidad del texto al 100%.
2. **Consistencia Cromática**: Usar el mismo fondo base (#0D0F12 o similar) y los mismos acentos en todas las láminas.
3. **Metáforas Concretas**: En lugar de imágenes genéricas de robots o cerebros digitales, usar objetos cotidianos con giros conceptuales (ej. un reloj de arena de cristal con datos fluyendo).
4. **Variación de Portada Obligatoria**: Cada portada debe cambiar en al menos 2 de 3 elementos respecto a la portada anterior: **color**, **tipo de imagen** o **composición**. Esto mantiene el feed visualmente dinámico y evita la fatiga de scroll.

## Archivos y Enlaces

- [mcp_nanobana_server.py](mcp_nanobana_server.py): Servidor MCP implementado en Python.
- [test_mcp_connection.py](test_mcp_connection.py): Script de prueba de conexión.
- [mcp_nanobana_config.json](mcp_nanobana_config.json): Configuración del servidor MCP.
- [visual_prompt_template.md](templates/visual_prompt_template.md): Estructura de prompts para Nanobana.
- [slide_art_direction.md](templates/slide_art_direction.md): Guía de dirección de arte.
