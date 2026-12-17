---
name: 04_carousel_architect
description: Arquitecta la estructura narrativa de 5 a 8 slides combinando la estructura universal de retención con la biblioteca de 9 arquetipos. Cada portada debe cambiar en al menos 2 de 3 elementos (color, tipo de imagen, composición) respecto a la anterior.
---

# Skill 04: Carousel Architect (Arquetipos + Narrativa + Slides)

## 🎯 Propósito y Rol
Convertir una idea abstracta en un **blueprint de carrusel de 5 a 8 slides**. Es el director estructural del contenido: selecciona el arquetipo óptimo para el mensaje, asigna el rol de cada lámina y asegura una progresión dramática y lógica que maximice la tasa de finalización del swipe (Swipe Completion Rate).

## 📥 Entradas Requeridas
- Contexto de Brand & ICP (`00_brand_icp_core`).
- Ángulo seleccionado y Titular/Gancho del Banco de 30 piezas (`03_calendar_generator`).
- Selección o recomendación de arquetipo.

## 📤 Salidas Producidas
- `CarouselBlueprint`:
  - **Arquetipo seleccionado**: (1 de los 9 de la biblioteca).
  - **Conteo total de slides**: Entre 5 y 8 slides.
  - **Desglose slide a slide**:
    - Número de slide (01 a N).
    - Rol narrativo (`SCROLL_STOPPER`, `ICP_TENSION`, `INSIGHT_SOLUTION`, `ACTIONABLE_TAKEAWAY`, `CTA`).
    - Propósito de la lámina (qué debe entender o sentir el lector).
    - Dirección visual sugerida (tipo de diagrama, comparación, metáfora o viñeta).
    - Transición al siguiente slide (open loop).

---

## 🏛️ Biblioteca de Arquetipos (CAROUSEL ARCHETYPES)
El arquitecto selecciona uno de los 9 arquetipos disponibles en la carpeta `archetypes/`:

```text
archetypes/
├── 01_positive_vs_negative.md     # "Esto vs aquello" (Contraste directo)
├── 02_visual_metaphor.md          # Concepto abstracto → Imagen concreta
├── 03_comic_vignette.md           # Personaje → Conflicto → Descubrimiento
├── 04_step_by_step.md             # Problema → Pasos → Resultado
├── 05_action_consequence.md       # Acción → Efecto → Insight
├── 06_knowledge_collector.md      # "7 ideas que..." (Curaduría)
├── 07_framework.md                # Modelo mental → Aplicación
├── 08_before_after.md             # Estado inicial → Transformación
└── 09_myth_vs_truth.md            # Creencia → Realidad → Explicación
```

---

## 📐 Estructura Narrativa Universal (5 a 8 Slides)
Independientemente del arquetipo elegido, cada carrusel se ensambla sobre esta columna vertebral:

```text
      01: SCROLL STOPPER (Hook Visual + Tensión Cognitiva)
                      ↓
      02: ICP PROBLEM / TENSION (Empatía con el dolor real)
                      ↓
      03–N: INSIGHT / SOLUTION (Desarrollo del Arquetipo en 1–5 láminas)
                      ↓
      FINAL SLIDE - 1: ACTIONABLE TAKEAWAY (Resumen o paso ejecutable)
                      ↓
      FINAL SLIDE: CTA (Keyword, Comentario, DM, Guardado)
```

## 📂 Archivos y Enlaces
- [narrative_framework.md](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/04_carousel_architect/narrative_framework.md): Guía de la estructura narrativa universal.
- Carpeta de Arquetipos: [archetypes/](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/04_carousel_architect/archetypes/)
