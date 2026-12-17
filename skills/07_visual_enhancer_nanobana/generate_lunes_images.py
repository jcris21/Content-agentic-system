#!/usr/bin/env python3
"""
Script para generar las imágenes del carrusel del Lunes usando el servidor MCP Nanobana.
"""

import sys
import json
from pathlib import Path

skill_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(skill_dir))

from mcp_nanobana_server import NanobanaMCPServer


def generate_lunes_images():
    """Genera todas las imágenes del carrusel del Lunes."""
    server = NanobanaMCPServer()

    # Cargar prompts visuales del Lunes
    project_root = Path(__file__).resolve().parent.parent.parent
    specs_path = project_root / "storage" / "runs" / "Carousel-slices" / "Lunes" / "06_visual_prompts.json"

    with open(specs_path, "r", encoding="utf-8") as f:
        visual_specs = json.load(f)

    # Aplicar tema
    theme = server.apply_carousel_theme(
        palette=["#0D0F12", "#00F5A0", "#7928CA"],
        aesthetic_style="dark_mode_editorial_tech",
        typography_overlay_safe=True
    )
    print(f"Tema aplicado: {theme['theme_id']}")
    print()

    # Generar imágenes para cada slide
    for spec in visual_specs["slides_visual_spec"]:
        result = server.generate_slide_art(
            prompt=spec["nanobana_prompt"],
            slide_index=spec["slide_index"],
            aspect_ratio="4:5",
            safe_zone_for_text=spec["safe_zone_layout"].lower(),
            style_seed=visual_specs["style_continuity_seed"],
            day="Lunes"
        )
        print(f"  [OK] {result['filename']} -> {result['resolution']}")

    print()
    print("Todas las imágenes del Lunes generadas exitosamente.")


if __name__ == "__main__":
    generate_lunes_images()
