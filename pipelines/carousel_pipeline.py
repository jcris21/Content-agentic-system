#!/usr/bin/env python3
"""
Carousel Content Engine - Pipeline Orchestrator
Encadena las skills 00 a 05 y la integración MCP Nanobana (06)
para producir carruseles virales de 7 a 11 slides para Instagram y LinkedIn.
"""

import json
import os
import sys
import uuid
from datetime import datetime
from pathlib import Path

# Asegurar encoding UTF-8 en consola Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

# Directorios base
BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = BASE_DIR / "config"
SKILLS_DIR = BASE_DIR / "skills"
SCHEMAS_DIR = BASE_DIR / "pipelines" / "schemas"
STORAGE_DIR = BASE_DIR / "storage" / "runs"


class CarouselEngine:
    def __init__(self, brand_config_path=None, engine_config_path=None):
        self.brand_config_path = brand_config_path or (CONFIG_DIR / "brand_icp_defaults.json")
        self.engine_config_path = engine_config_path or (CONFIG_DIR / "engine_config.json")
        self.brand_context = self._load_json(self.brand_config_path)
        self.engine_config = self._load_json(self.engine_config_path)
        self.archetypes_dir = SKILLS_DIR / "04_carousel_architect" / "archetypes"

    def _load_json(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def get_available_archetypes(self):
        return [
            "01_positive_vs_negative",
            "02_visual_metaphor",
            "03_comic_vignette",
            "04_step_by_step",
            "05_action_consequence",
            "06_knowledge_collector",
            "07_framework",
            "08_before_after",
            "09_myth_vs_truth"
        ]

    def run_pipeline(self, seed_topic, archetype="01_positive_vs_negative", slide_count=9):
        """Ejecuta la cadena completa de generación de carrusel."""
        if archetype not in self.get_available_archetypes():
            raise ValueError(f"Arquetipo desconocido: {archetype}. Opciones: {self.get_available_archetypes()}")

        if not (7 <= slide_count <= 11):
            raise ValueError(f"El número de slides debe estar entre 7 y 11. Recibido: {slide_count}")

        run_id = f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}"
        run_output_dir = STORAGE_DIR / run_id
        run_output_dir.mkdir(parents=True, exist_ok=True)

        print(f"🚀 Iniciando Carousel Engine para: '{seed_topic}'")
        print(f"📌 Arquetipo: {archetype} | Slides objetivo: {slide_count}")
        print(f"📁 Salida: {run_output_dir}")

        # Fase 00: Contexto de Marca e ICP
        print("\n[00/06] Cargando Brand & ICP Core...")
        brand_data = self.brand_context

        # Fase 01: Content Research
        print("[01/06] Ejecutando Content Researcher...")
        research_output = {
            "topic": seed_topic,
            "trending_angles": [
                f"La brecha entre teoría y sistemas reales en {seed_topic}",
                "Por qué el 90% fracasa por usar herramientas en lugar de procesos",
                "El flujo automatizado que ahorra 15 horas semanales"
            ],
            "extracted_insights": [
                {
                    "insight": "El cuello de botella no es la generación de ideas, es el sistema de empaquetado visual y retención.",
                    "source_type": "industry_trend",
                    "metric_or_quote": "Los carruseles con estructura de arquetipo tienen un 340% más de guardados que los posts estáticos."
                },
                {
                    "insight": "Micro-copy de menos de 35 palabras por slide maximiza la tasa de finalización a más del 72%.",
                    "source_type": "data_metric",
                    "metric_or_quote": "Tasa de abandono cae 4x cuando los párrafos superan 3 líneas."
                }
            ],
            "target_audience_friction": [
                "Pasan horas diseñando láminas que nadie guarda",
                "Sienten que la IA suena plástica y genérica"
            ]
        }

        # Fase 02: Content Strategy
        print("[02/06] Ejecutando Content Strategist...")
        strategy_output = {
            "content_pillar": "Sistemas y Automatización",
            "funnel_stage": "MOFU_AUTHORITY",
            "primary_goal": "SAVES",
            "recommended_slide_count": slide_count,
            "platform_priorities": {
                "instagram": "Carrusel swipe 4:5 con énfasis en alto contraste y retención visual",
                "linkedin": "Documento PDF descargable de alta resolución con valor de consulta permanente"
            }
        }

        # Fase 03: Calendar Generator (Multiplicador de 30 Ángulos)
        print("[03/06] Ejecutando Calendar Generator (Multiplicando 6 dolores x 5 giros = 30 piezas)...")
        ideas_output = self._generate_calendar_angles(seed_topic, brand_data, research_output)

        # Fase 04: Carousel Architect (Construcción del Blueprint)
        print(f"[04/06] Ejecutando Carousel Architect con Arquetipo '{archetype}'...")
        slides_blueprint = self._build_architect_blueprint(archetype, slide_count, seed_topic)
        carousel_blueprint = {
            "archetype": archetype,
            "total_slides": slide_count,
            "slides": slides_blueprint
        }

        # Fase 05: Copywriter (Redacción quirúrgica)
        print("[05/06] Ejecutando Copywriter...")
        final_copy = self._generate_copy(carousel_blueprint, brand_data, seed_topic)

        # Fase 06: Visual Enhancer (Nanobana MCP)
        print("[06/06] Ejecutando Visual Enhancer (MCP Nanobana)...")
        visual_specs = self._generate_nanobana_visuals(carousel_blueprint, brand_data)

        # Guardar todos los artefactos en storage
        self._save_run_artifacts(run_output_dir, {
            "brand_context": brand_data,
            "research_output": research_output,
            "strategy_output": strategy_output,
            "ideas_output": ideas_output,
            "carousel_blueprint": carousel_blueprint,
            "final_copy": final_copy,
            "visual_specs": visual_specs
        })

        # Generar Markdown preview unificado
        preview_path = run_output_dir / "CAROUSEL_COMPLETE_PREVIEW.md"
        self._write_markdown_preview(preview_path, carousel_blueprint, final_copy, visual_specs, archetype, seed_topic)

        # Almacenar el output de Calendar Generator en storage en formato .md
        calendar_run_path = run_output_dir / "calendar_angles_matrix.md"
        self._write_calendar_markdown(calendar_run_path, ideas_output, seed_topic)

        # Almacenar copia centralizada en storage/ (raíz)
        calendar_root_path = BASE_DIR / "storage" / "calendar_angles_matrix.md"
        self._write_calendar_markdown(calendar_root_path, ideas_output, seed_topic)

        print(f"\n✅ Carrusel generado exitosamente en: {run_output_dir}")
        print(f"📄 Preview interactivo: {preview_path}")
        print(f"📅 Output Calendar Generator (.md): {calendar_run_path}")
        print(f"📁 Matriz persistida en storage (.md): {calendar_root_path}")
        return run_output_dir

    def _build_architect_blueprint(self, archetype, slide_count, topic):
        slides = []
        # Slide 01: SCROLL STOPPER
        slides.append({
            "slide_index": 1,
            "narrative_role": "SCROLL_STOPPER",
            "core_message": f"Frenar el scroll y romper la creencia errónea sobre {topic}.",
            "visual_concept": "Render 3D de alto impacto con objeto en suspensión y acento neón.",
            "transition_hook": "Desliza para ver la diferencia crítica 👉"
        })

        # Slide 02: ICP PROBLEM / TENSION
        slides.append({
            "slide_index": 2,
            "narrative_role": "ICP_TENSION",
            "core_message": "Agitar el dolor cotidiano de perder tiempo sin ver resultados medibles.",
            "visual_concept": "Metáfora de fricción o colador de tiempo, fondo carbón con advertencia.",
            "transition_hook": "Por qué pasa esto en el 90% de los casos 👇"
        })

        # Slides 03 a N-2: INSIGHT / SOLUTION
        middle_slides_count = slide_count - 4
        for i in range(middle_slides_count):
            idx = 3 + i
            slides.append({
                "slide_index": idx,
                "narrative_role": "INSIGHT_SOLUTION",
                "core_message": f"Pilar {i+1} de la solución: Deconstrucción lógica del arquetipo.",
                "visual_concept": f"Diagrama técnico o comparación visual limpia #{i+1}.",
                "transition_hook": "Siguiente pilar clave 👉"
            })

        # Slide N-1: ACTIONABLE TAKEAWAY
        slides.append({
            "slide_index": slide_count - 1,
            "narrative_role": "ACTIONABLE_TAKEAWAY",
            "core_message": "Resumen ejecutable en una sola lámina para capturar y guardar.",
            "visual_concept": "Checklist holográfico o matriz resumen de alta densidad con iconos limpios.",
            "transition_hook": "Guarda este resumen 📌"
        })

        # Slide N: CTA
        slides.append({
            "slide_index": slide_count,
            "narrative_role": "CTA",
            "core_message": "Conversión directa mediante palabra clave en comentarios o DM.",
            "visual_concept": "Tarjeta de llamada a la acción con avatar de marca y botón visual de guardar.",
            "transition_hook": "Fin del carrusel"
        })

        return slides

    def _generate_copy(self, blueprint, brand_data, topic):
        slides_copy = []
        brand_name = brand_data["brand"]["name"]
        
        for s in blueprint["slides"]:
            idx = s["slide_index"]
            role = s["narrative_role"]
            
            if role == "SCROLL_STOPPER":
                copy_item = {
                    "slide_index": idx,
                    "top_badge": "SISTEMAS AGÉNTICOS",
                    "headline": f"DEJA DE CREAR {topic.upper()} DESDE CERO",
                    "subheadline": "El 90% pierde 6 horas por post. Este es el sistema de 9 láminas de los profesionales.",
                    "body_text": "",
                    "footer_micro_cta": "Desliza para ver la diferencia 👉"
                }
            elif role == "ICP_TENSION":
                copy_item = {
                    "slide_index": idx,
                    "top_badge": "EL ERROR INVISIBLE",
                    "headline": "La trampa del esfuerzo manual",
                    "subheadline": "Más horas no equivalen a más clientes.",
                    "body_text": "Publicas todos los días. Te desgastas en Canva. Pero tus posts acumulan likes vacíos y cero conversaciones en privado. El problema no es tu talento; es la falta de un arquetipo probado.",
                    "footer_micro_cta": "El síntoma vs la causa 👇"
                }
            elif role == "INSIGHT_SOLUTION":
                sub_idx = idx - 2
                copy_item = {
                    "slide_index": idx,
                    "top_badge": f"PILAR 0{sub_idx}",
                    "headline": f"Principio #{sub_idx}: Estructura antes que adorno",
                    "subheadline": "La claridad visual siempre supera a la complejidad.",
                    "body_text": f"Un carrusel efectivo no es un artículo de blog dividido en imágenes. Cada slide cumple una función psicológica exacta: retener, tensionar o resolver.",
                    "footer_micro_cta": "Siguiente principio 👉"
                }
            elif role == "ACTIONABLE_TAKEAWAY":
                copy_item = {
                    "slide_index": idx,
                    "top_badge": "RESUMEN EJECUTABLE",
                    "headline": "Tu Matriz de Implementación",
                    "subheadline": "Aplica esto en tu próximo contenido:",
                    "body_text": "1. Elige 1 de los 9 Arquetipos\n2. Hook visual en <1.5 seg\n3. Máximo 35 palabras por slide\n4. Cierre con Takeaway de 1 pantalla",
                    "footer_micro_cta": "Guarda esta lámina 📌"
                }
            elif role == "CTA":
                copy_item = {
                    "slide_index": idx,
                    "top_badge": "PASA A LA ACCIÓN",
                    "headline": "¿Quieres este sistema funcionando para tu marca?",
                    "subheadline": "Comenta la palabra 'ENGINE' abajo.",
                    "body_text": "Te enviamos por DM el acceso al repositorio completo con los 9 arquetipos y la configuración de prompts visuales.",
                    "footer_micro_cta": f"@{brand_name.lower().replace(' ', '')} | Comparte y Guarda"
                }
            slides_copy.append(copy_item)

        return {
            "slides_copy": slides_copy,
            "instagram_caption": {
                "hook": f"Crear {topic} no tiene por qué costarte 15 horas a la semana.",
                "body": "La mayoría de creadores y marcas B2B fracasan porque intentan reinventar la rueda en cada post.\n\nCuando pasas de la inspiración aleatoria a una cadena de arquetipos narrativos estructurados, tu retención se dispara y tu tiempo de producción cae un 80%.\n\nEn este carrusel desglosamos la arquitectura exacta de 9 slides que usamos para dominar el feed.",
                "cta_keyword": "ENGINE",
                "hashtags": ["#SistemasDeContenido", "#CarruselesB2B", "#Productividad", "#Automatizacion", "#GrowthMarketing"]
            },
            "linkedin_caption": {
                "headline": f"Por qué el 90% de los carruseles técnicos pasan desapercibidos en LinkedIn (y cómo solucionarlo).",
                "article_body": "El feed de LinkedIn está saturado de PDFs de 20 páginas con párrafos minúsculos que nadie lee en el móvil.\n\nLos mejores creadores aplican una regla estricta: densidad de valor, no volumen de texto.\n\nAdjunto el documento PDF de 9 láminas con el desglose del framework:\n- 01 Scroll Stopper de alto impacto\n- 02 Tensión del ICP\n- 03 Deconstrucción de principios\n- Resumen ejecutable para guardar\n\n¿Prefieres carruseles altamente visuales o documentos densos?",
                "discussion_prompt": "¿Cuál es el arquetipo narrativo que mejor te funciona a ti?",
                "hashtags": ["#LinkedInMarketing", "#EstrategiaB2B", "#ContentEngine"]
            }
        }

    def _generate_nanobana_visuals(self, blueprint, brand_data):
        palette = brand_data["brand"]["visual_identity"]["primary_palette"]
        visual_specs = []
        seed = "nanobana_seed_nexus_8842"
        
        for s in blueprint["slides"]:
            idx = s["slide_index"]
            role = s["narrative_role"]
            
            if role == "SCROLL_STOPPER":
                prompt = (
                    f"A dramatic, hyper-clean 3D composition of an intricate glowing glass cube with neon emerald green ({palette['accent']}) "
                    f"and electric purple ({palette['accent_secondary']}) reflections. Minimalist dark obsidian background ({palette['background']}). "
                    f"Substantial empty negative space in the upper half for bold typography. Frosted glass textures, cinematic studio rim lighting, 4:5 vertical aspect ratio, ultra-sharp 4K."
                )
                safe_zone = "TOP_EMPTY"
            elif role == "ICP_TENSION":
                prompt = (
                    f"A minimalist 3D rendering of a sleek futuristic hourglass with glowing fractured data particles leaking through a micro-crack. "
                    f"Moody dark slate background ({palette['surface']}), subtle crimson tension highlights, spacious negative space on the left side for explanatory text. "
                    f"Clean editorial technology aesthetic, 4:5 aspect ratio."
                )
                safe_zone = "LEFT_EMPTY"
            elif role == "ACTIONABLE_TAKEAWAY":
                prompt = (
                    f"An ultra-clean futuristic holographic clipboard floating in space, with radiant neon emerald green checkmarks. "
                    f"Geometric symmetry, dark minimalist background ({palette['background']}), framed empty margins for high-contrast typography, 4:5 ratio."
                )
                safe_zone = "CENTER_FOCAL"
            elif role == "CTA":
                prompt = (
                    f"A refined minimalist 3D pedestal with an illuminated glowing beacon and sleek interface badges floating gently. "
                    f"Deep obsidian black backdrop ({palette['background']}) with vibrant emerald edge light, clear center space for call-to-action text, 4:5 vertical ratio."
                )
                safe_zone = "TOP_EMPTY"
            else:
                prompt = (
                    f"A sophisticated 3D isometric diagram illustrating connected data modules and glowing conduits in emerald green and white. "
                    f"Clean dark mode background ({palette['background']}), high negative space in the top and bottom for text placement, editorial brutalism aesthetic."
                )
                safe_zone = "BOTTOM_EMPTY"

            visual_specs.append({
                "slide_index": idx,
                "visual_metaphor_name": f"Metáfora Slide {idx} - {role}",
                "nanobana_prompt": prompt,
                "safe_zone_layout": safe_zone,
                "style_continuity_seed": seed
            })

        return {
            "art_direction_theme": "Dark Mode Editorial Minimalism with Neon Glass Refractions",
            "aspect_ratio": "4:5",
            "master_palette": palette,
            "slides_visual_spec": visual_specs
        }

    def _save_run_artifacts(self, output_dir, data):
        for key, content in data.items():
            file_path = output_dir / f"{key}.json"
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(content, f, indent=2, ensure_ascii=False)

    def _write_markdown_preview(self, filepath, blueprint, copy, visuals, archetype, topic):
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"# 🎠 Carrusel Completo: {topic}\n\n")
            f.write(f"- **Arquetipo**: `{archetype}`\n")
            f.write(f"- **Total de Slides**: {blueprint['total_slides']}\n")
            f.write(f"- **Formato**: 4:5 (1080x1350 px) optimizado para Instagram y PDF LinkedIn\n\n")
            f.write("---\n\n")

            for s in copy["slides_copy"]:
                idx = s["slide_index"]
                vis = visuals["slides_visual_spec"][idx - 1]
                f.write(f"## 🖼️ Slide {idx:02d} | [{s.get('top_badge', 'SLIDE')}]\n\n")
                f.write(f"> **Zona de Texto / Safe Zone**: `{vis['safe_zone_layout']}`\n\n")
                f.write(f"### 🔤 Headline: **{s['headline']}**\n")
                if s.get("subheadline"):
                    f.write(f"**Subheadline**: *{s['subheadline']}*\n\n")
                if s.get("body_text"):
                    f.write(f"**Cuerpo de Texto**:\n```text\n{s['body_text']}\n```\n\n")
                f.write(f"**Footer / Micro-CTA**: `{s['footer_micro_cta']}`\n\n")
                f.write(f"#### 🎨 Dirección de Arte Nanobana (MCP Prompt):\n")
                f.write(f"> *\"{vis['nanobana_prompt']}\"*\n\n")
                f.write("---\n\n")

            f.write("## 📱 Caption para Instagram\n\n")
            f.write(f"**Gancho**: {copy['instagram_caption']['hook']}\n\n")
            f.write(f"{copy['instagram_caption']['body']}\n\n")
            f.write(f"**Trigger DM**: `{copy['instagram_caption']['cta_keyword']}`\n\n")
            f.write(f"**Hashtags**: {' '.join(copy['instagram_caption']['hashtags'])}\n\n")
            f.write("---\n\n")

            f.write("## 💼 Caption para LinkedIn (PDF Post)\n\n")
            f.write(f"**Titular**: {copy['linkedin_caption']['headline']}\n\n")
            f.write(f"{copy['linkedin_caption']['article_body']}\n\n")
            f.write(f"**Pregunta de Debate**: *{copy['linkedin_caption']['discussion_prompt']}*\n\n")
            f.write(f"**Hashtags**: {' '.join(copy['linkedin_caption']['hashtags'])}\n")

    def _generate_calendar_angles(self, seed_topic, brand_data, research_output):
        pains_config = [
            {
                "pain": f"Frustración por publicaciones que no convierten ni generan guardados en {seed_topic}",
                "quote": "Pasan horas creando carruseles genéricos que nadie comparte ni guarda",
                "spins": [
                    ("1. Explicar el mecanismo", f"Por qué el 90% de los posts sobre {seed_topic} son invisibles (la falla en la retención visual)."),
                    ("2. Quitar culpa", f"No es tu capacidad ni tu esfuerzo: estás comunicando {seed_topic} con formatos pensados para 2021."),
                    ("3. Contar un caso", f"Cómo pasamos de 12 guardados a más de 800 en {seed_topic} usando una estructura de 9 láminas."),
                    ("4. Comparación", f"Carrusel estético sin sistema vs Carrusel de alta retención basado en arquetipos para {seed_topic}."),
                    ("5. Responder una objeción", f"¿Hacer buen contenido sobre {seed_topic} toma demasiado tiempo? El framework para recortarlo a 20 minutos.")
                ]
            },
            {
                "pain": f"Fatiga y agotamiento por crear contenido diario sobre {seed_topic} sin un sistema repetible",
                "quote": "Siento fatiga de crear contenido diario sin un sistema repetible",
                "spins": [
                    ("1. Explicar el mecanismo", f"El mito de la inspiración diaria en {seed_topic}: por qué los mejores operan con multiplicación por lotes."),
                    ("2. Quitar culpa", f"Si te agotas publicando sobre {seed_topic}, el problema es la falta de pipeline, no tu creatividad."),
                    ("3. Contar un caso", f"El sistema con el que producimos 30 piezas de {seed_topic} en una tarde sin tocar Canva."),
                    ("4. Comparación", f"Crear desde cero cada mañana vs Operar un motor de multiplicación agéntica para {seed_topic}."),
                    ("5. Responder una objeción", f"¿Se pierde autenticidad al sistematizar el calendario de {seed_topic}? La verdad de los creadores top.")
                ]
            },
            {
                "pain": f"Dificultad para convertir conceptos técnicos complejos de {seed_topic} en gráficos claros y atractivos",
                "quote": "No sé cómo convertir conceptos técnicos complejos en gráficos claros y atractivos",
                "spins": [
                    ("1. Explicar el mecanismo", f"La anatomía del slide técnico: metáforas visuales en lugar de párrafos densos sobre {seed_topic}."),
                    ("2. Quitar culpa", f"No necesitas ser diseñador gráfico para explicar {seed_topic}; necesitas dominar los 9 arquetipos visuales."),
                    ("3. Contar un caso", f"Cómo deconstruimos un flujo técnico de {seed_topic} en 7 láminas que generaron 40+ leads cualificados."),
                    ("4. Comparación", f"PDF denso de texto minúsculo vs Diagramas de alto contraste y micro-copy en {seed_topic}."),
                    ("5. Responder una objeción", f"¿{seed_topic} es demasiado complejo para el formato carrusel? El caso que prueba lo contrario.")
                ]
            },
            {
                "pain": f"Desconfianza hacia la IA por sonar plástica, genérica y superficial ('AI slop') en {seed_topic}",
                "quote": "La IA genera contenido superficial y robótico que da vergüenza publicar",
                "spins": [
                    ("1. Explicar el mecanismo", f"Por qué el prompting tradicional produce contenido cliché en {seed_topic} (y cómo anclarlo al VoC real)."),
                    ("2. Quitar culpa", f"Si tu IA genera textos plásticos sobre {seed_topic}, no es el modelo: es la falta de contexto de marca."),
                    ("3. Contar un caso", f"De contenido artificial ignorado a publicaciones sobre {seed_topic} con 100% de retención y voz auténtica."),
                    ("4. Comparación", f"Pedirle a un bot 'dame 5 ideas de {seed_topic}' vs Ejecutar una cadena de skills con verbatims reales."),
                    ("5. Responder una objeción", f"¿Se nota que el carrusel de {seed_topic} fue estructurado con IA? Por qué el criterio humano manda.")
                ]
            },
            {
                "pain": f"Falta de tiempo para diseñar láminas a mano cada día en herramientas tradicionales",
                "quote": "No tengo tiempo para diseñar 10 diapositivas a mano cada día",
                "spins": [
                    ("1. Explicar el mecanismo", f"El cuello de botella del diseño manual: separar la arquitectura de copy de la generación visual en {seed_topic}."),
                    ("2. Quitar culpa", f"Tu rol como líder en {seed_topic} no es mover píxeles en Canva, sino transferir criterio y sistemas."),
                    ("3. Contar un caso", f"De dedicar 4 horas por carrusel de {seed_topic} a ensamblar piezas profesionales en 10 minutos."),
                    ("4. Comparación", f"Ajustar capas y colores manualmente vs Generación visual dirigida con Nanobana MCP en {seed_topic}."),
                    ("5. Responder una objeción", f"¿Las herramientas automatizadas pierden la coherencia gráfica? El rol del seed de continuidad.")
                ]
            },
            {
                "pain": f"Falsa creencia de que los decisores B2B de alto ticket solo compran en LinkedIn y no ven {seed_topic} en Instagram",
                "quote": "Mis clientes B2B no están en Instagram, solo compran por LinkedIn",
                "spins": [
                    ("1. Explicar el mecanismo", f"La psicología del decisor B2B: en LinkedIn evalúa con formalidad, en Instagram consume {seed_topic} con curiosidad visual."),
                    ("2. Quitar culpa", f"No es que tu audiencia B2B no use Instagram; es que les estabas mostrando contenido genérico sin densidad de valor sobre {seed_topic}."),
                    ("3. Contar un caso", f"Cómo un consultor cerró un contrato de $8K en {seed_topic} a partir de un DM en Instagram generado por un carrusel."),
                    ("4. Comparación", f"El PDF corporativo aburrido vs El carrusel swipe de alta retención cross-platform sobre {seed_topic}."),
                    ("5. Responder una objeción", f"¿Publicar {seed_topic} en Instagram dañará mi imagen profesional? Cómo mantener máxima autoridad editorial.")
                ]
            }
        ]

        calendar_matrix = []
        for p in pains_config:
            pain_desc = p["pain"]
            quote = p["quote"]
            for spin_name, headline in p["spins"]:
                calendar_matrix.append({
                    "pain": pain_desc,
                    "spin": spin_name,
                    "headline": headline,
                    "verbatim_quote": quote
                })

        return {
            "core_concept": f"Cómo transformar {seed_topic} en un motor de resultados predecible",
            "calendar_angles_summary": {
                "total_angles": len(calendar_matrix),
                "formula": "6 dolores VoC x 5 giros estratégicos",
                "sample_angle": calendar_matrix[0] if calendar_matrix else {}
            },
            "calendar_matrix": calendar_matrix,
            "selected_angle": {
                "angle_type": "CONTRARIAN",
                "spin_applied": "1. Explicar el mecanismo",
                "premise": f"El mayor error en {seed_topic} es empezar por las herramientas en lugar del arquetipo narrativo."
            },
            "hooks_pool": [
                {
                    "headline": f"La mayoría hace {seed_topic} al revés.",
                    "subheadline": "Aquí está el sistema de 9 slides que los profesionales no comparten.",
                    "hook_formula": "Esto vs Aquello + Revelación de Sistema"
                },
                {
                    "headline": f"Deja de crear {seed_topic} desde cero.",
                    "subheadline": "El flujo automatizado de 6 fases para dominar LinkedIn e Instagram.",
                    "hook_formula": "Comando Directo + Promesa de Eficiencia"
                }
            ]
        }

    def _write_calendar_markdown(self, filepath, ideas_output, topic):
        """Escribe la matriz oficial de 30 ángulos en formato Markdown (.md) en storage."""
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"# 📅 Matriz de Calendario de Contenidos: {topic}\n\n")
            f.write("> **Regla Matemática Central**: 6 Dolores Principales (VoC) × 5 Giros Estratégicos = **30 Piezas de Contenido Independientes** (1 mes completo de publicaciones diarias).\n\n")
            f.write("---\n\n")
            f.write("## 🧭 Metadatos de la Generación\n\n")
            f.write(f"- **Tema Central**: `{topic}`\n")
            total_angles = ideas_output.get("calendar_angles_summary", {}).get("total_angles", 30)
            formula = ideas_output.get("calendar_angles_summary", {}).get("formula", "6 dolores VoC x 5 giros estratégicos")
            f.write(f"- **Total de Piezas**: {total_angles} posts independientes\n")
            f.write(f"- **Fórmula**: `{formula}`\n")
            sel = ideas_output.get("selected_angle", {})
            if sel:
                f.write(f"- **Ángulo Seleccionado**: `{sel.get('angle_type')}` | Giro: `{sel.get('spin_applied')}`\n")
                f.write(f"- **Premisa**: *\"{sel.get('premise')}\"*\n")
            f.write(f"- **Fecha**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("---\n\n")
            f.write("## 🎯 Los 5 Giros Estratégicos Aplicados\n\n")
            f.write("Cada ángulo representa una pieza independiente. **No se combinan varios giros en una misma publicación.**\n\n")
            f.write("1. **Explicar el Mecanismo**: Revela la causa de fondo y por qué ocurre ese problema a nivel técnico/estructural.\n")
            f.write("2. **Quitarle la Culpa al Usuario**: Reformula el dolor para liberar al cliente de la culpa (el problema no es su falta de disciplina o capacidad, es el método o un factor externo).\n")
            f.write("3. **Contar un Caso**: Presenta la historia o ejemplo de un caso real que experimentó exactamente ese dolor y lo superó.\n")
            f.write("4. **Hacer una Comparación**: Contrasta la vía tradicional/ineficaz vs el enfoque moderno que sí funciona (*Esto vs Aquello*).\n")
            f.write("5. **Responder una Objeción**: Destapa y desarma directamente el miedo, duda o resistencia no dicha que le frena a dar el siguiente paso.\n\n")
            f.write("---\n\n")
            f.write("## 📊 Matriz de 30 Ángulos (6 Dolores × 5 Giros)\n\n")
            f.write("| # | Dolor (VoC) | Giro Aplicado | Titular Resultante (Gancho / Hook) | Cita Textual del Cliente (Ancla Real) |\n")
            f.write("| :-: | :--- | :--- | :--- | :--- |\n")

            matrix = ideas_output.get("calendar_matrix", [])
            for idx, item in enumerate(matrix, 1):
                pain = item.get("pain", "").replace("|", "\\|")
                spin = item.get("spin", "").replace("|", "\\|")
                headline = item.get("headline", "").replace("|", "\\|")
                quote = item.get("verbatim_quote", "").replace("|", "\\|")
                f.write(f"| **{idx:02d}** | {pain} | {spin} | {headline} | *\"{quote}\"* |\n")

            f.write("\n---\n\n")
            f.write("## 🎣 Banco de Fórmulas de Ganchos Virales (Hooks Pool)\n\n")
            for hook in ideas_output.get("hooks_pool", []):
                f.write(f"- **Fórmula**: `{hook.get('hook_formula')}`\n")
                f.write(f"  - **Headline**: **{hook.get('headline')}**\n")
                f.write(f"  - **Subheadline**: *{hook.get('subheadline')}*\n\n")

    def generate_calendar(self, seed_topic):
        """Ejecuta únicamente el Calendar Generator (Skill 03) y almacena el resultado en storage en formato .md."""
        run_id = f"calendar_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}"
        run_output_dir = STORAGE_DIR / run_id
        run_output_dir.mkdir(parents=True, exist_ok=True)

        print(f"🚀 Iniciando Calendar Generator para: '{seed_topic}'")
        print(f"📁 Salida de ejecución: {run_output_dir}")

        brand_data = self.brand_context
        research_output = {
            "topic": seed_topic,
            "target_audience_friction": [
                "Pasan horas diseñando láminas que nadie guarda",
                "Sienten que la IA suena plástica y genérica"
            ]
        }

        print("[03/06] Generando banco de 30 ángulos (6 dolores VoC x 5 giros)...")
        ideas_output = self._generate_calendar_angles(seed_topic, brand_data, research_output)

        # Guardar JSON de la fase en run_output_dir
        json_path = run_output_dir / "ideas_output.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(ideas_output, f, indent=2, ensure_ascii=False)

        # Guardar Markdown de la matriz en run_output_dir
        calendar_run_path = run_output_dir / "calendar_angles_matrix.md"
        self._write_calendar_markdown(calendar_run_path, ideas_output, seed_topic)

        # Guardar Markdown de la matriz centralizada en storage/ (raíz)
        calendar_root_path = BASE_DIR / "storage" / "calendar_angles_matrix.md"
        self._write_calendar_markdown(calendar_root_path, ideas_output, seed_topic)

        print(f"\n✅ Matriz de 30 ángulos generada exitosamente en storage:")
        print(f"📄 storage run (.md): {calendar_run_path}")
        print(f"📁 storage raíz (.md): {calendar_root_path}")
        return calendar_run_path


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Carousel Content Engine & Calendar Generator")
    parser.add_argument("topic", nargs="?", default="Sistemas de Contenido con IA y Automatización Agéntica", help="Tema central")
    parser.add_argument("archetype", nargs="?", default="01_positive_vs_negative", help="Arquetipo narrativo (01 a 09)")
    parser.add_argument("slides", nargs="?", type=int, default=9, help="Cantidad de slides (7 a 11)")
    parser.add_argument("--calendar-only", action="store_true", help="Ejecutar únicamente Calendar Generator y guardar en storage en .md")

    args = parser.parse_args()
    engine = CarouselEngine()

    if args.calendar_only:
        engine.generate_calendar(args.topic)
    else:
        engine.run_pipeline(args.topic, args.archetype, args.slides)

