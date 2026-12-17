# System Agentic Architecture — Content Agentic System

> **Brand:** Nexus Mind — *Sistemas de IA y Automatización para Creadores y Empresas B2B*
> **Engine Version:** 1.0.0
> **Last Updated:** 2026-10-08

---

## Table of Contents

1. [Overview](#overview)
2. [Architecture Philosophy](#architecture-philosophy)
3. [System Topology](#system-topology)
4. [Core Components](#core-components)
5. [Skill Chain Pipeline](#skill-chain-pipeline)
6. [Data Flow & Contracts](#data-flow--contracts)
7. [MCP Integration](#mcp-integration)
8. [Orchestration Engine](#orchestration-engine)
9. [Agent Framework Integration](#agent-framework-integration)
10. [Storage & Artifacts](#storage--artifacts)
11. [Design Patterns](#design-patterns)
12. [Configuration Reference](#configuration-reference)
13. [Execution Workflows](#execution-workflows)

---

## Overview

The **Content Agentic System** is a modular, pipeline-based agentic engine that transforms a seed topic into a complete, publication-ready social media carousel. It orchestrates **7 specialized agentic skills** in a sequential chain, each producing structured JSON artifacts validated by Schema contracts, culminating in HTML slides, PNG renders, and optional video output.

### Key Characteristics

| Attribute | Value |
|-----------|-------|
| **Architecture Style** | Sequential Skill Pipeline with Schema Contracts |
| **Agent Framework** | SKILL.md-based (compatible with Claude Code, Cursor, etc.) |
| **Orchestration** | Python `CarouselEngine` class |
| **Protocol** | MCP (Model Context Protocol) for visual generation |
| **Output Formats** | JSON, Markdown, HTML, PNG, MP4 |
| **Platforms** | Instagram (4:5), LinkedIn (4:5 / 1:1) |
| **Slide Range** | 7–11 slides (default 9) |

---

## Architecture Philosophy

### 1. Separation of Concerns

Each skill is a **self-contained agent** with a single responsibility. Skills do not communicate directly — they interact exclusively through **JSON Schema-validated artifacts**. This ensures:

- **Testability** — each skill can be unit-tested in isolation
- **Replaceability** — any skill can be swapped without breaking the chain
- **Observability** — every intermediate output is persisted and inspectable

### 2. Contract-First Design

All inter-skill communication is governed by **7 JSON Schema contracts** (draft-07). No skill can produce output that violates its schema. This eliminates a whole class of integration bugs.

### 3. Brand as Immutable Memory

The **Brand & ICP Core** (Skill 00) acts as a permanent memory layer. It is loaded once and injected into every downstream skill, ensuring brand consistency across all outputs.

### 4. Template-Driven Generation

Each skill uses **Markdown templates** to structure its output. This provides a consistent format that both humans and LLMs can parse and validate.

### 5. Strategy Pattern for Narrative

The Carousel Architect skill uses a **library of 9 swappable narrative archetypes**, allowing the system to select the optimal storytelling structure for each topic.

---

## System Topology

```
┌─────────────────────────────────────────────────────────────────────┐
│                        CONTENT AGENTIC SYSTEM                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐     │
│  │  Config   │    │  Skills  │    │ Pipelines│    │  Storage │     │
│  │  Layer    │    │  Layer   │    │  Layer   │    │  Layer   │     │
│  └────┬─────┘    └────┬─────┘    └────┬─────┘    └────┬─────┘     │
│       │               │               │               │            │
│       ▼               ▼               ▼               ▼            │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐     │
│  │ brand_icp│    │ 00 Brand │    │ Carousel │    │  runs/   │     │
│  │ _defaults│    │ 01 Resrch│    │ Engine   │    │  calendar│     │
│  │ engine_  │    │ 02 Strat │    │          │    │  angles  │     │
│  │ config   │    │ 03 Cal   │    │ render_  │    │  matrix  │     │
│  │          │    │ 04 Arch  │    │ slides_  │    │          │     │
│  │          │    │ 05 Copy  │    │ png.py   │    │          │     │
│  │          │    │ 06 HTML  │    │          │    │          │     │
│  │          │    │ 07 Visual│    │ kie_     │    │          │     │
│  │          │    │          │    │ generate │    │          │     │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘     │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    MCP Integration Layer                      │  │
│  │  ┌────────────────────────────────────────────────────────┐  │  │
│  │  │  Nano Banana MCP Server                                │  │  │
│  │  │  • generate_slide_art                                  │  │  │
│  │  │  • apply_carousel_theme                                │  │  │
│  │  └────────────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │              Agent Framework Integration (.agents/)           │  │
│  │  ┌────────────────────────────────────────────────────────┐  │  │
│  │  │  planear-mi-semana/SKILL.md  (mirror of skills/)       │  │  │
│  │  └────────────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Core Components

### Config Layer

| File | Purpose |
|------|---------|
| `config/brand_icp_defaults.json` | Brand identity, voice, tone, visual palette, ICP profile, taboo words |
| `config/engine_config.json` | Technical constraints, slide specs, narrative framework, MCP config |

### Skills Layer (7 Core Skills + 1 Meta-Skill)

| Skill | Directory | Role |
|-------|-----------|------|
| 00 — Brand & ICP Core | `skills/00_brand_icp_core/` | Permanent brand memory & quality filter |
| 01 — Content Researcher | `skills/01_content_researcher/` | Trends, viral content, VoC mining |
| 02 — Content Strategist | `skills/02_content_strategist/` | Funnel strategy, pillars, formats |
| 03 — Calendar Generator | `skills/03_calendar_generator/` | 30-angle multiplication (6 pains x 5 spins) |
| 04 — Carousel Architect | `skills/04_carousel_architect/` | Narrative blueprint (7-11 slides) |
| 05 — Copywriter | `skills/05_copywriter/` | Micro-copy, captions, CTAs |
| 06 — Carrusel HTML | `skills/06_carrusel-html/` | HTML slide generation (1080x1350) |
| 07 — Visual Enhancer | `skills/07_visual_enhancer_nanobana/` | MCP-based visual direction |
| Meta — Planear Mi Semana | `skills/planear-mi-semana/` | Weekly curation & calendar procedure |

### Pipelines Layer

| File | Purpose |
|------|---------|
| `pipelines/carousel_pipeline.py` | Main orchestrator (`CarouselEngine` class) |
| `pipelines/render_slides_png.py` | HTML-to-PNG renderer (Playwright/Chromium) |
| `pipelines/kie_generate.py` | Video generation via kie.ai (Grok Imagine Video 1.5) |
| `pipelines/schemas/` | 7 JSON Schema contracts (draft-07) |

### Storage Layer

| Path | Purpose |
|------|---------|
| `storage/runs/` | Individual run outputs (JSON, HTML, PNG, previews) |
| `storage/calendar_angles_matrix.md` | Centralized 30-angle matrix |
| `storage/calendario_semanal_actual.md` | Current weekly calendar |

---

## Skill Chain Pipeline

The system executes skills in a strict sequential order. Each skill consumes the previous skill's JSON artifact and produces its own validated output.

```
Seed Topic
    │
    ▼
┌─────────────────┐
│ 00 Brand & ICP  │ ──► brand_context.json
│ Core            │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 01 Content      │ ──► research_output.json
│ Researcher      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 02 Content      │ ──► strategy_output.json
│ Strategist      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 03 Calendar     │ ──► ideas_output.json
│ Generator       │     calendar_angles_matrix.md
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 04 Carousel     │ ──► carousel_blueprint.json
│ Architect       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 05 Copywriter   │ ──► final_copy.json
│                 │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 06 Carrusel     │ ──► HTML slides + index.html
│ HTML            │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ 07 Visual       │ ──► visual_prompts.json
│ Enhancer (MCP)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Render & Export │ ──► PNG renders + MP4 video
└─────────────────┘
```

### Skill Detail

#### Skill 00 — Brand & ICP Core
- **Role:** Immutable brand memory and quality filter
- **Input:** Brand config JSON
- **Output:** `brand_context.json` — brand voice, tone, visual identity, ICP profile, taboo words
- **Key Feature:** Injected into every downstream skill for consistency

#### Skill 01 — Content Researcher
- **Role:** Market research, trend analysis, VoC mining
- **Input:** Seed topic + brand context
- **Output:** `research_output.json` — trends, viral patterns, audience voice data
- **Key Feature:** Mines real audience language for authentic copy

#### Skill 02 — Content Strategist
- **Role:** Funnel strategy, content pillars, platform optimization
- **Input:** Research brief + brand context
- **Output:** `strategy_output.json` — pillars, funnel stage, format specs
- **Key Feature:** Aligns content with business objectives

#### Skill 03 — Calendar Generator
- **Role:** 30-angle multiplication (6 pains x 5 spins)
- **Input:** Strategy spec + brand context
- **Output:** `ideas_output.json` + `calendar_angles_matrix.md`
- **Key Feature:** Prevents angle burnout via historical run inspection

#### Skill 04 — Carousel Architect
- **Role:** Narrative blueprint with 9 archetype options
- **Input:** Ideas output + strategy + brand context
- **Output:** `carousel_blueprint.json` — slide-by-slide structure
- **Key Feature:** Strategy pattern — swappable narrative archetypes

#### Skill 05 — Copywriter
- **Role:** Micro-copy, captions, CTAs
- **Input:** Carousel blueprint + brand context
- **Output:** `final_copy.json` — per-slide copy, captions, CTAs
- **Key Feature:** Enforces word limits (35 words/slide, 55 char headlines)

#### Skill 06 — Carrusel HTML
- **Role:** HTML slide generation
- **Input:** Blueprint + copy JSONs
- **Output:** Self-contained HTML slides (1080x1350) + index.html
- **Key Feature:** Alternating dark/light backgrounds, fixed closing slide

#### Skill 07 — Visual Enhancer (MCP)
- **Role:** Visual direction via Nano Banana MCP
- **Input:** Blueprint + copy + brand context
- **Output:** `visual_prompts.json` — per-slide visual prompts
- **Key Feature:** MCP server with `generate_slide_art` and `apply_carousel_theme` tools

---

## Data Flow & Contracts

### JSON Schema Contracts

All inter-skill communication is validated against 7 JSON Schema contracts:

| Schema | Phase | Key Constraints |
|--------|-------|-----------------|
| `00_brand_context.json` | Brand | Brand name, voice, tone, visual palette, ICP |
| `01_research_output.json` | Research | Trends, viral patterns, VoC data |
| `02_strategy_output.json` | Strategy | Pillars, funnel stage, format specs |
| `03_ideas_output.json` | Ideas | 30 angles, pain points, spin variations |
| `04_carousel_blueprint.json` | Blueprint | 7-11 slides, archetype enum, safe zones |
| `05_final_copy.json` | Copy | Per-slide copy, word limits, CTAs |
| `06_visual_prompts.json` | Visual | Per-slide prompts, palette, style refs |

### Universal Narrative Framework

All carousels follow a mandatory 5-position structure:

```
Slide 01: SCROLL_STOPPER     → Hook + cognitive tension (<1.5s)
Slide 02: ICP_TENSION       → Empathy with real friction
Slides 03 to N-2: INSIGHT   → Archetype development (3-7 slides)
Slide N-1: ACTIONABLE_TAKEAWAY → Saveable summary
Slide N: CTA                → Keyword trigger, comment, DM, or share
```

### Archetype Library (9 Swappable Patterns)

| # | Archetype | File | Structure |
|---|-----------|------|-----------|
| 1 | Positive vs Negative | `01_positive_vs_negative.md` | Binary contrast |
| 2 | Visual Metaphor | `02_visual_metaphor.md` | Abstract → concrete image |
| 3 | Comic Vignette | `03_comic_vignette.md` | Character, conflict, discovery |
| 4 | Step by Step | `04_step_by_step.md` | Problem, steps, result |
| 5 | Action → Consequence | `05_action_consequence.md` | Action, domino effect, insight |
| 6 | Knowledge Collector | `06_knowledge_collector.md` | "7 ideas that..." (curation) |
| 7 | Framework | `07_framework.md` | Mental model, application |
| 8 | Before → After | `08_before_after.md` | Initial state, transformation |
| 9 | Myth vs Truth | `09_myth_vs_truth.md` | Belief, reality, explanation |

---

## MCP Integration

The system uses the **Model Context Protocol (MCP)** for visual generation via the Nano Banana server.

### Server Configuration

```json
{
  "command": "npx @nanobana/mcp-server@latest",
  "environment": {
    "API_KEY": "<nanobana_api_key>",
    "DEFAULT_ASPECT_RATIO": "4:5",
    "DEFAULT_QUALITY": "4K",
    "DEFAULT_STYLE": "dark_mode_editorial"
  }
}
```

### Exposed Tools

| Tool | Purpose |
|------|---------|
| `generate_slide_art` | Generates slide images from descriptive prompts |
| `apply_carousel_theme` | Applies consistent palette/style across the carousel |

### Server Implementation

- **File:** `skills/07_visual_enhancer_nanobana/mcp_nanobana_server.py`
- **Protocol:** MCP (stdio)
- **Integration:** Called by Skill 07 during pipeline execution

---

## Orchestration Engine

### CarouselEngine Class

The `CarouselEngine` class in `pipelines/carousel_pipeline.py` is the primary orchestrator.

```python
class CarouselEngine:
    def __init__(self, brand_config, engine_config):
        # Loads brand and engine configs
        
    def run(self, topic, archetype, slide_count=9):
        # 1. Validates archetype and slide count
        # 2. Creates timestamped run directory
        # 3. Executes skills 00-06 sequentially
        # 4. Saves JSON artifacts for each phase
        # 5. Generates CAROUSEL_COMPLETE_PREVIEW.md
        # 6. Persists calendar matrix
        # Returns: RunResult with all artifact paths
```

### Execution Modes

| Mode | Command | Skills Executed |
|------|---------|-----------------|
| **Full Carousel** | `python pipelines/carousel_pipeline.py "Topic" "archetype" slide_count` | 00 → 06 |
| **Calendar Only** | `python pipelines/carousel_pipeline.py "Topic" --calendar-only` | 00 → 03 |

### Render Pipeline

```bash
# HTML → PNG
python pipelines/render_slides_png.py --html-dir "storage/runs/.../html"

# Text → Video
python pipelines/kie_generate.py --prompt-file "prompt.txt" --out "output.mp4"
```

---

## Agent Framework Integration

### `.agents/` Directory

The `.agents/skills/planear-mi-semana/` directory mirrors the `skills/planear-mi-semana/SKILL.md` file. This serves as an **integration point** for AI agent frameworks (Claude Code, Cursor, etc.) that discover skills from a `.agents/` directory.

### SKILL.md Structure

Each skill is defined by a `SKILL.md` file with YAML frontmatter:

```yaml
---
name: skill-name
description: Purpose and trigger conditions
---

## Purpose
## Inputs
## Outputs
## Execution Protocol
## Rules
## Templates
```

This dual-purpose format serves as both **human documentation** and **machine-readable instruction** for agent frameworks.

---

## Storage & Artifacts

### Run Directory Structure

```
storage/runs/
├── Carousel-slices/Lunes/           # Named run
│   ├── 00_brand_context.json
│   ├── 01_research_output.json
│   ├── 02_strategy_output.json
│   ├── 03_ideas_output.json
│   ├── 04_carousel_blueprint.json
│   ├── 05_final_copy.json
│   ├── 06_visual_prompts.json
│   ├── CAROUSEL_COMPLETE_PREVIEW.md
│   ├── html/
│   │   ├── index.html
│   │   ├── slide_01.html ... slide_N.html
│   │   └── slide_01.png ... slide_N.png
│   └── portada/
│       ├── cover.png
│       ├── cover.mp4
│       └── prompt.txt
│
└── run_20260930_004900_creanovas/   # Timestamped run
    └── (same structure)
```

### Centralized Storage

| File | Purpose |
|------|---------|
| `storage/calendar_angles_matrix.md` | All 30 angles across all topics |
| `storage/calendario_semanal_actual.md` | Current week's publishing calendar |

---

## Design Patterns

| Pattern | Implementation | Location |
|---------|---------------|----------|
| **Sequential Pipeline** | 7 skills chained via JSON Schema contracts | `pipelines/carousel_pipeline.py` |
| **Skill Definition** | SKILL.md with YAML frontmatter + Markdown body | `skills/*/SKILL.md` |
| **MCP Integration** | Nano Banana visual engine via MCP server | `skills/07_visual_enhancer_nanobana/` |
| **Strategy Pattern** | 9 swappable narrative archetypes | `skills/04_carousel_architect/archetypes/` |
| **Template Method** | Markdown templates for each skill output | `skills/*/templates/` |
| **Schema Validation** | 7 JSON Schema contracts (draft-07) | `pipelines/schemas/` |
| **Orchestrator** | Python `CarouselEngine` class | `pipelines/carousel_pipeline.py` |
| **Agent Framework Integration** | `.agents/` directory for AI tool compatibility | `.agents/skills/` |
| **Multi-format Output** | JSON + Markdown + HTML + PNG + MP4 | `storage/runs/` |
| **Brand Guardrails** | Taboo words, tone enforcement, visual identity | `config/brand_icp_defaults.json` |
| **Anti-repetition** | Historical run inspection to avoid burning angles | `skills/03_calendar_generator/` |

---

## Configuration Reference

### Engine Config (`config/engine_config.json`)

```json
{
  "engine_version": "1.0.0",
  "platforms": ["instagram", "linkedin"],
  "slide_constraints": {
    "min_slides": 7,
    "max_slides": 11,
    "default_slides": 9,
    "max_words_per_slide": 35,
    "headline_max_chars": 55
  },
  "format_specs": {
    "instagram": { "aspect_ratio": "4:5", "dimensions": "1080x1350" },
    "linkedin": { "aspect_ratio": "4:5 or 1:1" }
  },
  "narrative_framework": "5-position universal structure",
  "mcp_integration": {
    "provider": "nanobana",
    "enabled": true,
    "consistent_styling": true
  }
}
```

### Brand Config (`config/brand_icp_defaults.json`)

```json
{
  "brand_name": "Nexus Mind",
  "brand_archetype": ["The Magician", "The Sage"],
  "tone": "Direct, strategic, pragmatic, provocative but elegant",
  "taboo_words": ["Revolucionario", "Disruptivo", "Cambiador de juego"],
  "visual_identity": {
    "style": "Dark mode editorial, minimalist brutalism",
    "accents": "Neon accents"
  },
  "icp": {
    "demographics": "Founders, B2B creators, consultants, growth tech leads (27-45)",
    "psychographics": {
      "desires": ["...", "...", "..."],
      "pain_points": ["...", "...", "..."],
      "objections": ["...", "...", "..."]
    }
  }
}
```

---

## Execution Workflows

### Full Carousel Generation

```bash
# 1. Run the pipeline
python pipelines/carousel_pipeline.py "AI Automation for B2B" "framework" 9

# 2. Render HTML slides to PNG
python pipelines/render_slides_png.py --html-dir "storage/runs/Carousel-slices/Lunes/html"

# 3. (Optional) Generate video
python pipelines/kie_generate.py --prompt-file "storage/runs/.../portada/prompt.txt" --out "storage/runs/.../portada/cover.mp4"
```

### Calendar Planning

```bash
# Generate calendar only
python pipelines/carousel_pipeline.py "AI Automation" --calendar-only

# Use the weekly planning skill
# (via .agents/skills/planear-mi-semana/SKILL.md)
```

### HTML Slide Generation (Standalone)

```bash
python skills/06_carrusel-html/generate_html_slides.py --day Lunes
```

---

## Summary

The Content Agentic System is a **production-grade agentic pipeline** that demonstrates:

1. **Clean separation of concerns** — each skill is an independent agent
2. **Contract-first design** — JSON Schemas enforce data integrity
3. **Brand consistency** — immutable brand memory injected everywhere
4. **Narrative flexibility** — 9 swappable archetypes via strategy pattern
5. **Protocol integration** — MCP for visual generation
6. **Framework compatibility** — SKILL.md pattern for agent tool integration
7. **Multi-format output** — JSON, Markdown, HTML, PNG, and MP4
8. **Observability** — every intermediate artifact is persisted

This architecture enables reliable, scalable, and maintainable content generation that can be extended with new skills, archetypes, and output formats without disrupting the existing pipeline.
