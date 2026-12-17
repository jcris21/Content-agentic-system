---
name: carrusel-html
description: Genera slides de carrusel como páginas HTML de 1080x1350 usando el design system de la marca. Se ejecuta dentro de carrusel_creator después de los skills 04 y 05. Los slides alternan fondo oscuro y claro, el último slide es siempre el cierre, y la portada tiene fondo vacío para que el usuario monte la imagen aparte.
---

# Skill: Carrusel HTML (Slides listos para captura)

## Propósito y Rol

Convertir el blueprint narrativo (04) y el micro-copy (05) en **slides HTML de 1080x1350** listos para visualizar en pantalla y capturar. Cada slide es una página HTML autocontenida que respeta el design system de la marca.

**Se ejecuta dentro de `carrusel_creator`** después de los skills 04 y 05, antes de la generación de imágenes con Nanobana.

---

## Design System (Valores Exactos)

### Paleta de Colores

| Token | Hex | Uso |
|-------|-----|-----|
| `background` | `#ffffff` | Fondo claro (slides alternados) |
| `foreground` | `#0b0d0f` | Texto principal y titulares |
| `accent` | `#f21919` | Acentos, acciones primarias, énfasis |
| `surface` | `#8a08ab` | Tarjetas y paneles |
| `muted` | `#919293` | Texto secundario y metadata |
| `border` | `#dddddd` | Reglas y divisores |

### Tipografía

| Rol | Font | Weight | Uso |
|-----|------|--------|-----|
| **Headlines** | Syne | 700-800 | Titulares, hooks, CTA |
| **Labels** | Inter | 400-500 | Body text, badges, footers |

### Forma (Border Radius)

| Elemento | Radius |
|----------|--------|
| Botones | 12px |
| Tarjetas | 16px |
| Badges/Chips | 999px (pill) |
| Imágenes | 8px |
| Iconos | 0px (sharp) |

---

## Reglas Estrictas

### Safe Area y Canvas Fijo

| Regla | Descripción |
|-------|-------------|
| **Canvas fijo** | 1080x1350 píxeles (4:5). El canvas NUNCA cambia de tamaño |
| **Safe area** | Zona protegida de 80px en todos los bordes. Todo el contenido debe vivir dentro de esta zona |
| **Adaptación dinámica** | El contenido se redimensiona y re-centra para encajar dentro del safe area. Nunca se desborda |
| **Sin overflow** | Nada puede cortarse en los bordes izquierdo, derecho, superior o inferior |
| **Composición centrada** | La composición visual se centra dentro del safe area del slide, NO del viewport del navegador |
| **Jerarquía preservada** | Titulares largos, badges y texto de apoyo se redimensionan o refluyen manteniendo la jerarquía visual |

### Estructura de Slides

| Regla | Descripción |
|-------|-------------|
| **Lienzo** | 1080x1350 píxeles, formato vertical |
| **Cantidad** | 5-8 slides por carrusel |
| **Palabras** | Máximo 40 palabras por slide |
| **Ideas** | Máximo 3 ideas por slide |
| **Alternancia** | Slides de contenido alternan fondo oscuro (`#0b0d0f`) y fondo claro (`#ffffff`) |
| **Cierre** | El último slide SIEMPRE lleva el mismo diseño de cierre |
| **Portada** | Fondo vacío (sin imagen). El titular con tipografía y color de marca. El usuario monta la imagen aparte |
| **Texto en imagen** | NUNCA texto dentro de una imagen generada |

### Diseño de Cierre (Último Slide)

El último slide siempre tiene:
- Fondo: `#0b0d0f` (oscuro)
- Título: "EL FUTURO NO SE CONSUME. SE CONSTRUYE."
- Subtítulo: "CreaNovas"
- CTA: "Comenta 'CREAR' y te enviamos la guía"
- Logo o marca de agua sutil
- Bordes redondeados en tarjetas (16px)

### Diseño de Portada (Primer Slide)

- Fondo: `#ffffff` (claro, vacío)
- Titular centrado con Syne Bold, color `#f21919`
- Espacio vacío para que el usuario monte la imagen
- Badge superior con el arquetipo

### Implementación Técnica del Safe Area

```css
.slide {
    width: 1080px;
    height: 1350px;
    padding: 80px; /* Safe area: 80px en todos los bordes */
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    overflow: hidden;
}

.slide-content {
    max-width: 920px; /* 1080 - 80*2 */
    max-height: 1190px; /* 1350 - 80*2 */
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
}
```

**Principios clave:**
1. El canvas es **siempre** 1080x1350 — nunca se adapta al contenido
2. El contenido se **redimensiona** para encajar dentro del safe area
3. Si un titular es demasiado largo, **reduce el font-size** antes que desbordar
4. Si hay demasiado contenido, **recompone** el layout antes que recortar
5. La composición se centra en el **safe area del slide**, no en el viewport

---

## Flujo de Ejecución

### Entradas

- `04_carousel_blueprint.json` (del skill 04)
- `05_final_copy.json` (del skill 05)
- Design system de marca

### Proceso

1. Leer blueprint y copy del día
2. Determinar cantidad de slides (5-8)
3. Asignar fondos alternados: Slide 1 (claro), Slide 2 (oscuro), Slide 3 (claro)...
4. El último slide siempre tiene el diseño de cierre
5. Generar HTML para cada slide
6. Guardar en: `storage/runs/Carousel-slices/{Dia}/html/slide1.html` ... `slideN.html`
7. **Renderizar PNG estático de cada slide** en el mismo folder (`html/slideN.png`):
   ```bash
   python pipelines/render_slides_png.py --html-dir "storage/runs/Carousel-slices/{Dia}/html"
   ```
   Cada `slideN.html` queda como diseño fuente y su `slideN.png` como bloque de píxeles estático (1080x1350) listo para publicar, garantizando que el diseño estético del HTML se conserva exactamente.

### Salidas

| Archivo | Descripción |
|---------|-------------|
| `html/slide1.html` | Portada con titular y fondo vacío |
| `html/slide2.html` ... `slideN-1.html` | Slides de contenido alternando fondos |
| `html/slideN.html` | Cierre con diseño fijo |
| `html/index.html` | Index con todos los slides para navegación |
| `html/slide1.png` ... `slideN.png` | Bloque de píxeles estático 1080x1350 de cada slide (mismo folder) |

---

## Plantilla HTML Base

Ver: [templates/slide_template.html](templates/slide_template.html)

---

## Ejemplo de Uso

```bash
# Dentro de carrusel_creator, después de 04 y 05:
python skills/carrusel-html/generate_html_slides.py --day Lunes
```

---

## Archivos y Enlaces

- [slide_template.html](templates/slide_template.html): Plantilla HTML base
- [04_carousel_architect](../04_carousel_architect/SKILL.md): Skill de arquitectura
- [05_copywriter](../05_copywriter/SKILL.md): Skill de copy
- [carrusel_creator](../carrusel_creator/SKILL.md): Skill orquestador
