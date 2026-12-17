---
name: 00_brand_icp_core
description: Mantiene y proyecta el contexto permanente de identidad de marca, voz, tono y el perfil psicográfico del cliente ideal (ICP).
---

# Skill 00: Brand & ICP Core (Contexto Permanente)

## 🎯 Propósito y Rol
Actuar como la **memoria inmutable y filtro de calidad de marca** para todo el pipeline. Asegura que ninguna idea, slide o copy suene genérico, desconectado o ajeno a los dolores reales del cliente ideal (ICP).

## 📥 Entradas Requeridas
- `config/brand_icp_defaults.json` (o parámetros de marca inyectados en la sesión).
- Opcionalmente: Documentos de posicionamiento de la empresa, listado de productos/servicios y ofertas clave.

## 📤 Salidas Producidas
- `BrandICPContext`: Un objeto de contexto estandarizado que incluye:
  - Arquetipo de marca y pilares de tono.
  - Lista de términos prohibidos (*taboo words*) y frases ancla.
  - Perfil psicográfico del ICP: Top 3 dolores, frustraciones con soluciones actuales, deseos profundos y lenguaje nativo.
  - Guía de identidad visual (paleta, estilo de ilustración/renderizado).

## 🛡️ Reglas Inquebrantables de Esta Skill
1. **Cero Clichés Corporativos**: Prohibir activamente adjetivos inflados como *"revolucionario"*, *"disruptivo"*, *"el futuro de..."* sin respaldo numérico o metodológico.
2. **Empatía Real con el ICP**: Cada punto de dolor debe basarse en situaciones reales vividas por el avatar (ej: *"pasar 4 horas reescribiendo un prompt"* vs *"dificultad con la IA"*).
3. **Persistencia**: Este contexto se inyecta en todas las etapas subsiguientes (Researcher, Strategist, Idea Generator, Architect, Copywriter y Visual Enhancer).

## 📂 Archivos y Plantillas Asociadas
- [brand_voice_guide.md](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/00_brand_icp_core/templates/brand_voice_guide.md): Plantilla para definir voz, tono y estilo.
- [icp_avatar_matrix.md](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/00_brand_icp_core/templates/icp_avatar_matrix.md): Matriz de dolores, objeciones y deseos del ICP.
