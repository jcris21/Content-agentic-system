# 🎠 Content Agentic System: 1er Engine de Carruseles (IG & LinkedIn)

Motor agéntico modular para producir carruseles virales de alto impacto y conversión para **Instagram** y **LinkedIn** mediante una cadena secuencial de 6 skills especializadas, una biblioteca de **9 Arquetipos Narrativos**, una estructura universal de **7 a 11 slides** y una skill **MCP con Nano Banana** para dirección de arte y generación visual consistente.

---

## 🏗️ 1. Arquitectura del File System

```text
Content agentic system/
├── README.md                                      # Guía de arquitectura y uso
├── config/                                        # Configuración del motor y marca
│   ├── brand_icp_defaults.json                    # Identidad de marca, voz e ICP (avatar)
│   └── engine_config.json                         # Restricciones técnicas, ratios y límites
│
├── skills/                                        # Cadena de Skills Agénticas
│   ├── 00_brand_icp_core/                         # [Contexto permanente]
│   │   ├── SKILL.md                               # Definición y guardrails de la skill
│   │   └── templates/
│   │       ├── brand_voice_guide.md               # Arquetipo de marca, tono y estilo
│   │       └── icp_avatar_matrix.md               # Dolores, deseos y objeciones del ICP
│   │
│   ├── 01_content_researcher/                     # [Trends, viral, competidores, transcripts]
│   │   ├── SKILL.md
│   │   └── templates/research_brief.md            # Extracción de oro informativo y métricas
│   │
│   ├── 02_content_strategist/                     # [Pilares, temas, objetivos, formatos]
│   │   ├── SKILL.md
│   │   └── templates/content_strategy_spec.md     # Embudo (TOFU/MOFU/BOFU) y distribución
│   │
│   ├── 03_calendar_generator/                     # [Multiplicador de 30 ángulos y calendario mensual]
│   │   ├── SKILL.md
│   │   └── templates/
│   │       ├── calendar_angles_matrix.md          # Matriz de 30 piezas (6 dolores x 5 giros)
│   │       └── viral_hooks_catalog.md             # Banco de fórmulas de ganchos virales
│   │
│   ├── 04_carousel_architect/                     # [Arquetipos + narrativa + slides]
│   │   ├── SKILL.md                               # Ensamblador de la estructura de 7 a 11 slides
│   │   ├── narrative_framework.md                 # Flujo universal de retención
│   │   └── archetypes/                            # BIBLIOTECA DE 9 ARQUETIPOS
│   │       ├── 01_positive_vs_negative.md         # "Esto vs aquello"
│   │       ├── 02_visual_metaphor.md              # Concepto abstracto → Imagen concreta
│   │       ├── 03_comic_vignette.md               # Personaje → Conflicto → Descubrimiento
│   │       ├── 04_step_by_step.md                 # Problema → Pasos → Resultado
│   │       ├── 05_action_consequence.md           # Acción → Efecto → Insight
│   │       ├── 06_knowledge_collector.md          # "7 ideas que..." (Curaduría de valor)
│   │       ├── 07_framework.md                    # Modelo mental → Aplicación
│   │       ├── 08_before_after.md                 # Estado inicial → Transformación
│   │       └── 09_myth_vs_truth.md                # Creencia → Realidad → Explicación
│   │
│   ├── 05_copywriter/                             # [Scripts + captions + CTA]
│   │   ├── SKILL.md                               # Micro-copy (<35 palabras/slide)
│   │   └── templates/slide_copy_blueprint.md      # Formato de micro-copy y captions IG/LI
│   │
│   ├── 06_visual_enhancer_nanobana/               # [Skill MCP: Atractivo visual con Nanobana]
│   │   ├── SKILL.md                               # Dirección de arte y prompt engineering
│   │   ├── mcp_nanobana_config.json               # Configuración del servidor MCP y herramientas
│   │   └── templates/
│   │       ├── visual_prompt_template.md          # Prompts en lenguaje natural descriptivo
│   │       └── slide_art_direction.md             # Safe zones (4:5 y 1:1), contraste y paleta
│   │
│   └── planear-mi-semana/                         # [Procedimiento de curaduría y calendario semanal]
│       ├── SKILL.md                               # Procedimiento en 4 pasos (Girar, Curar, Calendario)
│       └── templates/
│           └── calendario_semanal_template.md     # Plantilla de 7 días y descartes justificados
│
├── pipelines/                                     # Orquestación de la cadena y contratos
│   ├── carousel_pipeline.py                       # Orquestador ejecutable en Python
│   └── schemas/                                   # Contratos JSON Schema entre fases
│       ├── 00_brand_context.json
│       ├── 01_research_output.json
│       ├── 02_strategy_output.json
│       ├── 03_ideas_output.json
│       ├── 04_carousel_blueprint.json
│       ├── 05_final_copy.json
│       └── 06_visual_prompts.json
│
└── storage/                                       # Repositorio de ejecuciones y salidas (.md y .json)
    ├── calendar_angles_matrix.md                  # Matriz de 30 ángulos activa en formato .md
    └── runs/                                      # Carruseles generados con sus JSONs, matrices y previews
        └── run_<timestamp>/
            ├── calendar_angles_matrix.md          # Output de Skill 03 Calendar Generator en .md
            ├── CAROUSEL_COMPLETE_PREVIEW.md       # Preview integral del carrusel en .md
            └── *.json                             # Artefactos JSON por fase
```

---

## 🔄 2. La Cadena de Skills

| # | Skill | Función Clave | Entrada Principal | Salida Principal |
| :--- | :--- | :--- | :--- | :--- |
| **00** | **Brand & ICP Core** | Contexto permanente | Archivos de marca / ICP | Perfil inmutable y guardrails |
| **01** | **Content Researcher** | Trends, viral, transcripts | Tema semilla o URL de video | `research_brief` con datos y Tabla 1 de VoC |
| **02** | **Content Strategist** | Pilares, objetivos, formatos | `research_brief` | Matriz de embudo (TOFU/MOFU/BOFU) |
| **03** | **Calendar Generator** | Banco de 30 ángulos (6 dolores x 5 giros) | Top 6 dolores VoC (`01_content_researcher`) | `calendar_angles_matrix.md` almacenada en `storage/` |
| **04** | **Carousel Architect** | Arquetipos + narrativa | Ángulo de la matriz 03 | Blueprint de 7 a 11 slides |
| **05** | **Copywriter** | Scripts + captions + CTA | Blueprint arquitectónico | Micro-copy de cada lámina y captions |
| **06** | **Visual Enhancer** | MCP con Nano Banana | Micro-copy + Arquetipo | Prompts visuales de alta fidelidad |
| **—** | **Planear Mi Semana** | Curaduría y calendario semanal (7 días) | VoC + Banco de ángulos | Calendario semanal curado con descartes justificados |

---

## 🏛️ 3. Biblioteca de 9 Arquetipos (CAROUSEL ARCHETYPES)

Ubicados en [`skills/04_carousel_architect/archetypes/`](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/04_carousel_architect/archetypes/):

1. **`01 Positive vs Negative`**: "Esto vs aquello" (Contraste binario entre el error común y la forma inteligente).
2. **`02 Visual Metaphor`**: Concepto abstracto $\rightarrow$ imagen física concreta (un colador de tiempo, engranajes, hielo).
3. **`03 Comic / Vignette`**: Personaje $\rightarrow$ conflicto $\rightarrow$ descubrimiento (narrativa visual empática tipo viñeta).
4. **`04 Step-by-Step`**: Problema $\rightarrow$ pasos secuenciales $\rightarrow$ resultado (el tutorial de mayor guardado).
5. **`05 Action → Consequence`**: Acción $\rightarrow$ efecto dominó $\rightarrow$ insight de segundo orden.
6. **`06 Knowledge Collector`**: "7 ideas que..." (Curaduría de élite de alta densidad de información).
7. **`07 Framework`**: Modelo mental $\rightarrow$ aplicación práctica en cuadrantes o pirámide.
8. **`08 Before → After`**: Estado inicial de caos $\rightarrow$ puente de transformación $\rightarrow$ nuevo estado ordenado.
9. **`09 Myth → Truth`**: Creencia errónea popular $\rightarrow$ realidad empírica $\rightarrow$ explicación mecánica.

---

## 📐 4. Estructura Narrativa Universal (7 a 11 Slides)

Todos los arquetipos se ensamblan obligatoriamente sobre esta columna vertebral:

```text
       01: SCROLL STOPPER (Hook Visual + Tensión Cognitiva en <1.5s)
                       ↓
       02: ICP PROBLEM / TENSION (Empatía con la fricción real del avatar)
                       ↓
       03–N: INSIGHT / SOLUTION (Desarrollo del Arquetipo en 3 a 7 láminas)
                       ↓
       FINAL SLIDE - 1: ACTIONABLE TAKEAWAY (Resumen visual listo para guardar)
                       ↓
       FINAL SLIDE: CTA (Trigger de Keyword, Comentario, DM o Compartir)
```

---

## 🎨 5. Integración MCP Visual con Nano Banana

La skill [`06_visual_enhancer_nanobana`](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/06_visual_enhancer_nanobana/) conecta tu cliente de IA al servidor MCP de **Nano Banana**:
- Genera prompts descriptivos en lenguaje natural para cada slide asegurando consistencia de estilo (`style_seed`).
- Diseña respetando las **Zonas Seguras (Safe Zones)**: deja al menos 40% de espacio negativo para titulares y textos.
- Optimizado para formato vertical **4:5 (1080 x 1350 px)** en Instagram y formato documento descargable en LinkedIn.

---

## 🚀 6. Cómo Ejecutar el Pipeline

Puedes ejecutar el motor desde la terminal pasando el tema, el arquetipo deseado y el número de slides:

```bash
# Ejecución completa del carrusel (skills 00 a 06):
python pipelines/carousel_pipeline.py

# Ejecución personalizada completa:
# python pipelines/carousel_pipeline.py "<Tema>" "<Arquetipo>" <Número de Slides (7-11)>
python pipelines/carousel_pipeline.py "Automatización con Sistemas Agénticos" "04_step_by_step" 9

# Ejecución exclusiva de Skill 03 (Calendar Generator):
# Genera el banco mensual de 30 piezas (6 dolores x 5 giros) y lo almacena directamente en storage/ en formato .md
python pipelines/carousel_pipeline.py "Automatización con Sistemas Agénticos" --calendar-only
```

### 💾 Almacenamiento en `storage/`
Cada ejecución almacena:
1. `storage/calendar_angles_matrix.md`: Matriz de 30 ángulos y ganchos actualizada en la raíz de `storage/` en formato `.md`.
2. `storage/runs/run_<timestamp>/`: Carpeta individual con:
   - `calendar_angles_matrix.md`: El output específico de `03_calendar_generator` en Markdown.
   - `CAROUSEL_COMPLETE_PREVIEW.md`: El storyboard, micro-copy, prompts visuales Nanobana y captions en Markdown.
   - Artefactos intermedios `.json` para trazabilidad agéntica.
