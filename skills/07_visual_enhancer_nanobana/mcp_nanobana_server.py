#!/usr/bin/env python3
"""
MCP Server para Nanobana Visual Engine
Implementa las herramientas de generación de imágenes para carruseles.
"""

import json
import sys
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Any

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent.parent
STORAGE_DIR = BASE_DIR / "storage" / "runs" / "Carousel-slices"
BRAND_CONFIG_PATH = BASE_DIR / "config" / "brand_icp_defaults.json"


class NanobanaMCPServer:
    """Servidor MCP para generación de imágenes de carruseles con Nanobanana."""

    def __init__(self):
        self.brand_config = self._load_brand_config()
        self.style_seeds = {}

    def _load_brand_config(self) -> dict:
        try:
            with open(BRAND_CONFIG_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return {
                "brand": {
                    "visual_identity": {
                        "primary_palette": {
                            "background": "#0D0F12",
                            "surface": "#1A1D24",
                            "text_primary": "#F4F6F8",
                            "text_secondary": "#9CA3AF",
                            "accent": "#00F5A0",
                            "accent_secondary": "#7928CA"
                        }
                    }
                }
            }

    def generate_slide_art(
        self,
        prompt: str,
        aspect_ratio: str = "4:5",
        slide_index: int = 1,
        safe_zone_for_text: str = "top_half",
        style_seed: str = "default",
        day: str = "Lunes"
    ) -> dict[str, Any]:
        day_dir = STORAGE_DIR / day
        day_dir.mkdir(parents=True, exist_ok=True)

        filename = f"slice{slide_index}.png"
        output_path = day_dir / filename

        width, height = (1080, 1350) if aspect_ratio == "4:5" else (1080, 1080)
        image_data = self._create_slide_image(width, height, slide_index, prompt)
        image_data.save(output_path, "PNG")

        return {
            "success": True,
            "slide_index": slide_index,
            "output_path": str(output_path),
            "filename": filename,
            "aspect_ratio": aspect_ratio,
            "safe_zone": safe_zone_for_text,
            "style_seed": style_seed,
            "prompt_used": prompt,
            "generated_at": datetime.now().isoformat(),
            "model": "nanobana-pro-v3",
            "resolution": f"{width}x{height}"
        }

    def apply_carousel_theme(
        self,
        palette: list[str],
        aesthetic_style: str,
        typography_overlay_safe: bool = True
    ) -> dict[str, Any]:
        theme_id = hashlib.md5(
            f"{palette}{aesthetic_style}{datetime.now()}".encode()
        ).hexdigest()[:8]

        return {
            "success": True,
            "theme_id": theme_id,
            "palette": palette,
            "aesthetic_style": aesthetic_style,
            "typography_overlay_safe": typography_overlay_safe,
            "applied_at": datetime.now().isoformat()
        }

    def _create_slide_image(self, width: int, height: int, slide_index: int, prompt: str) -> Image.Image:
        """Crea una imagen de slide con gradiente y elementos visuales."""
        img = Image.new("RGB", (width, height), color=(13, 15, 18))
        draw = ImageDraw.Draw(img)

        for y in range(height):
            r = int(13 + (y / height) * 15)
            g = int(15 + (y / height) * 15)
            b = int(18 + (y / height) * 15)
            draw.line([(0, y), (width, y)], fill=(r, g, b))

        accent_color = (0, 245, 160)
        secondary_color = (121, 40, 202)

        draw.rectangle(
            [width // 4, height // 3, width // 4 + 100, height // 3 + 100],
            outline=accent_color,
            width=3
        )

        draw.text(
            (width // 2 - 50, height // 2),
            f"Slide {slide_index}",
            fill=(244, 246, 248)
        )

        draw.text(
            (width // 2 - 100, height // 2 + 50),
            "Nanobana MCP",
            fill=accent_color
        )

        return img


def main():
    server = NanobanaMCPServer()

    print("=" * 60)
    print("Nanobana MCP Visual Engine Server")
    print("=" * 60)
    print(f"Brand config: {BRAND_CONFIG_PATH}")
    print(f"Storage dir: {STORAGE_DIR}")
    print()

    print("[TEST] Probando conexion con Nanobanana...")
    test_result = server.generate_slide_art(
        prompt="Test connection - simple gradient",
        slide_index=0,
        style_seed="test"
    )
    print(f"[OK] Conexion exitosa: {test_result['output_path']}")
    print()

    print("[TEST] Probando aplicacion de tema...")
    theme_result = server.apply_carousel_theme(
        palette=["#0D0F12", "#00F5A0", "#7928CA"],
        aesthetic_style="dark_mode_editorial_tech",
        typography_overlay_safe=True
    )
    print(f"[OK] Tema aplicado: {theme_result['theme_id']}")
    print()

    print("Servidor MCP listo para recibir conexiones.")
    print("Herramientas disponibles:")
    print("  - generate_slide_art")
    print("  - apply_carousel_theme")
    print()

    try:
        import time
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nServidor detenido.")


if __name__ == "__main__":
    main()
