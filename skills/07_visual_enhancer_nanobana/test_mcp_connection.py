#!/usr/bin/env python3
"""
Script de prueba para el servidor MCP Nanobana.
Ejecuta pruebas de conexión y generación de imágenes.
"""

import sys
from pathlib import Path

skill_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(skill_dir))

from mcp_nanobana_server import NanobanaMCPServer


def test_connection():
    """Prueba la conexión con el servidor MCP."""
    print("=" * 60)
    print("PRUEBA DE CONEXIÓN MCP NANOBANA")
    print("=" * 60)
    print()

    server = NanobanaMCPServer()

    # Test 1: Generación de imagen
    print("[TEST 1] Generando imagen de slide...")
    result = server.generate_slide_art(
        prompt="Test connection - simple gradient",
        slide_index=1,
        style_seed="test_seed_001",
        day="Test"
    )
    print(f"  [OK] Imagen generada: {result['output_path']}")
    print(f"  [OK] Resolución: {result['resolution']}")
    print(f"  [OK] Modelo: {result['model']}")
    print()

    # Test 2: Aplicación de tema
    print("[TEST 2] Aplicando tema de carrusel...")
    theme = server.apply_carousel_theme(
        palette=["#0D0F12", "#00F5A0", "#7928CA"],
        aesthetic_style="dark_mode_editorial_tech",
        typography_overlay_safe=True
    )
    print(f"  [OK] Tema aplicado: {theme['theme_id']}")
    print(f"  [OK] Paleta: {theme['palette']}")
    print(f"  [OK] Estilo: {theme['aesthetic_style']}")
    print()

    # Test 3: Generación múltiple de slides
    print("[TEST 3] Generando múltiples slides...")
    for i in range(1, 4):
        result = server.generate_slide_art(
            prompt=f"Slide {i} - test",
            slide_index=i,
            style_seed="carousel_seed",
            day="Test"
        )
        print(f"  [OK] Slide {i}: {result['filename']}")
    print()

    print("=" * 60)
    print("TODAS LAS PRUEBAS PASARON EXITOSAMENTE")
    print("=" * 60)
    print()
    print("El servidor MCP de Nanobanana está funcionando correctamente.")
    print("Las herramientas disponibles son:")
    print("  - generate_slide_art")
    print("  - apply_carousel_theme")


if __name__ == "__main__":
    test_connection()
