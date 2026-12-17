#!/usr/bin/env python3
"""
Generador de slides HTML para carruseles CreaNovas.
Carga tokens.json dinámicamente. Layouts: hero, tesis, statement, grid, close.
"""

import json
import sys
import argparse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
STORAGE_DIR = BASE_DIR / "storage" / "runs" / "carousel-slices"
TOKENS_PATH = BASE_DIR / "brands" / "creanovas" / "tokens.json"


def load_json(filepath: Path) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


_T = load_json(TOKENS_PATH)
C = _T["color"]
DIS = _T["voices"]["display"]["family"]   # Lilita One
BOD = _T["voices"]["body"]["family"]       # Agbalumo

FONT_FACE = (
    f"@font-face{{font-family:'{DIS}';"
    "src:url('../../../../brands/creanovas/assets/fonts/LilitaOne-Regular-latin.woff2')"
    " format('woff2');font-weight:400;}"
    f"@font-face{{font-family:'{BOD}';"
    "src:url('../../../../brands/creanovas/assets/fonts/Agbalumo-Regular-latin.woff2')"
    " format('woff2');font-weight:400;}"
)

BASE_RESET = (
    "*{margin:0;padding:0;box-sizing:border-box;}"
    "html,body{width:1080px;height:1350px;overflow:hidden;}"
)

SURFACES = {
    "light":  {"bg": C["background"], "fg": C["foreground"], "acc": C["accent"],    "mut": C["muted"]},
    "red":    {"bg": C["accent"],     "fg": C["background"], "acc": C["foreground"], "mut": C["background"]},
    "purple": {"bg": C["surface"],    "fg": C["background"], "acc": C["accent"],     "mut": C["border"]},
    "dark":   {"bg": C["foreground"], "fg": C["background"], "acc": C["accent"],     "mut": C["muted"]},
}

# Layout + surface por posicion de slide (index 1-based, hasta 10)
PLAN = [
    ("hero",      "red"),      # 1  cover     — titular enorme, rojo
    ("statement", "dark"),     # 2  friccion  — dark statement
    ("tesis",     "light"),    # 3  mito      — full text brutal
    ("statement", "purple"),   # 4  verdad    — purple statement
    ("grid",      "light"),    # 5  mecanismo — headline + regla + body
    ("hero",      "dark"),     # 6  solucion  — titular dominante dark
    ("grid",      "red"),      # 7  resumen   — grid en rojo
    ("close",     "dark"),     # 8  cierre    — CTA
    ("statement", "light"),    # 9  extra
    ("statement", "light"),    # 10 extra
]


# ── Helpers de elementos ──────────────────────────────────────────────────────

def el_kicker(badge: str, fg: str) -> str:
    if not badge:
        return ""
    return (
        "<div style='position:absolute;top:88px;left:60px;"
        f"font-family:\"{DIS}\",sans-serif;font-size:20px;"
        f"letter-spacing:0.12em;text-transform:uppercase;color:{fg};opacity:0.75;'>"
        f"&#8594; {badge}</div>"
    )


def el_counter(i: int, n: int, fg: str) -> str:
    return (
        "<div style='position:absolute;bottom:88px;right:60px;"
        f"font-family:\"{DIS}\",sans-serif;font-size:20px;"
        f"letter-spacing:0.1em;text-transform:uppercase;color:{fg};opacity:0.55;'>"
        f"{i:02d} / {n:02d}</div>"
    )


def el_handle(fg: str) -> str:
    return (
        "<div style='position:absolute;bottom:88px;left:60px;"
        f"font-family:\"{BOD}\",sans-serif;font-size:20px;color:{fg};opacity:0.55;'>"
        "@creanovas</div>"
    )


def wrap_page(title: str, body_html: str) -> str:
    return (
        "<!DOCTYPE html><html lang='es'><head>"
        "<meta charset='UTF-8'>"
        "<meta name='viewport' content='width=1080,initial-scale=1.0'>"
        f"<title>{title}</title>"
        f"<style>{FONT_FACE}{BASE_RESET}</style>"
        f"</head><body>{body_html}</body></html>"
    )


# ── Layouts ───────────────────────────────────────────────────────────────────

def slide_hero(sd: dict, i: int, n: int, s: dict) -> str:
    """Titular enorme centrado verticalmente + subline en color accent."""
    hl = sd.get("headline", "")
    sub = sd.get("subheadline", "")
    badge = sd.get("top_badge", "")

    sub_html = (
        f"<p style='font-family:\"{BOD}\",sans-serif;font-size:36px;"
        f"line-height:1.3;color:{s['acc']};margin-top:40px;'>{sub}</p>"
        if sub else ""
    )

    body = (
        f"<div style='width:1080px;height:1350px;background:{s['bg']};position:relative;'>"
        f"{el_kicker(badge, s['fg'])}"
        "<div style='position:absolute;top:0;left:60px;right:60px;bottom:0;"
        "display:flex;flex-direction:column;justify-content:center;padding-top:60px;'>"
        f"<h1 style='font-family:\"{DIS}\",sans-serif;font-size:118px;line-height:0.92;"
        f"text-transform:uppercase;color:{s['fg']};word-wrap:break-word;'>{hl}</h1>"
        f"{sub_html}"
        "</div>"
        f"{el_counter(i, n, s['fg'])}"
        "</div>"
    )
    return wrap_page(f"Slide {i}", body)


def slide_tesis(sd: dict, i: int, n: int, s: dict) -> str:
    """Full-bleed: solo titular, tipografia maxima, ocupa todo el slide."""
    hl = sd.get("headline", "")
    badge = sd.get("top_badge", "")

    body = (
        f"<div style='width:1080px;height:1350px;background:{s['bg']};position:relative;'>"
        f"{el_kicker(badge, s['fg'])}"
        "<div style='position:absolute;top:0;left:60px;right:60px;bottom:0;"
        "display:flex;flex-direction:column;justify-content:center;'>"
        f"<h1 style='font-family:\"{DIS}\",sans-serif;font-size:160px;line-height:0.87;"
        f"text-transform:uppercase;color:{s['fg']};word-wrap:break-word;"
        f"letter-spacing:-0.01em;'>{hl}</h1>"
        "</div>"
        f"{el_counter(i, n, s['fg'])}"
        "</div>"
    )
    return wrap_page(f"Slide {i}", body)


def slide_statement(sd: dict, i: int, n: int, s: dict) -> str:
    """Titular arriba-centro + barra accent + subheadline + body. Left-aligned."""
    hl = sd.get("headline", "")
    sub = sd.get("subheadline", "")
    body_txt = sd.get("body_text", "")
    badge = sd.get("top_badge", "")

    sub_html = (
        f"<p style='font-family:\"{BOD}\",sans-serif;font-size:28px;line-height:1.4;"
        f"color:{s['acc']};margin-top:28px;'>{sub}</p>"
        if sub else ""
    )
    body_html = (
        f"<p style='font-family:\"{BOD}\",sans-serif;font-size:30px;line-height:1.5;"
        f"color:{s['fg']};opacity:0.85;margin-top:32px;'>{body_txt}</p>"
        if body_txt else ""
    )

    body = (
        f"<div style='width:1080px;height:1350px;background:{s['bg']};position:relative;'>"
        f"{el_kicker(badge, s['fg'])}"
        # Content zone centrada verticalmente entre top:160 y bottom:160
        "<div style='position:absolute;top:160px;left:60px;right:60px;bottom:160px;"
        "display:flex;flex-direction:column;justify-content:center;'>"
        f"<h1 style='font-family:\"{DIS}\",sans-serif;font-size:88px;line-height:0.93;"
        f"text-transform:uppercase;color:{s['fg']};word-wrap:break-word;'>{hl}</h1>"
        f"<div style='width:80px;height:4px;background:{s['acc']};margin-top:40px;'></div>"
        f"{sub_html}"
        f"{body_html}"
        "</div>"
        f"{el_handle(s['fg'])}"
        f"{el_counter(i, n, s['fg'])}"
        "</div>"
    )
    return wrap_page(f"Slide {i}", body)


def slide_grid(sd: dict, i: int, n: int, s: dict) -> str:
    """Titular + linea divisora full-width + bloque de body. Editorial."""
    hl = sd.get("headline", "")
    sub = sd.get("subheadline", "")
    body_txt = sd.get("body_text", "")
    badge = sd.get("top_badge", "")

    sub_html = (
        f"<p style='font-family:\"{BOD}\",sans-serif;font-size:28px;line-height:1.4;"
        f"color:{s['acc']};margin-bottom:20px;'>{sub}</p>"
        if sub else ""
    )
    body_html = (
        f"<p style='font-family:\"{BOD}\",sans-serif;font-size:28px;line-height:1.5;"
        f"color:{s['fg']};opacity:0.9;'>{body_txt}</p>"
        if body_txt else ""
    )

    body = (
        f"<div style='width:1080px;height:1350px;background:{s['bg']};position:relative;'>"
        f"{el_kicker(badge, s['fg'])}"
        "<div style='position:absolute;top:160px;left:60px;right:60px;bottom:160px;"
        "display:flex;flex-direction:column;justify-content:center;'>"
        f"<h1 style='font-family:\"{DIS}\",sans-serif;font-size:80px;line-height:0.93;"
        f"text-transform:uppercase;color:{s['fg']};word-wrap:break-word;'>{hl}</h1>"
        f"<div style='height:2px;background:{s['acc']};margin:48px 0;width:100%;'></div>"
        f"{sub_html}"
        f"{body_html}"
        "</div>"
        f"{el_handle(s['fg'])}"
        f"{el_counter(i, n, s['fg'])}"
        "</div>"
    )
    return wrap_page(f"Slide {i}", body)


def slide_close(sd: dict, i: int, n: int, s: dict) -> str:
    """CTA de cierre con titular + boton."""
    body = (
        f"<div style='width:1080px;height:1350px;background:{s['bg']};position:relative;'>"
        f"{el_kicker('CIERRE', s['fg'])}"
        "<div style='position:absolute;top:0;left:60px;right:60px;bottom:0;"
        "display:flex;flex-direction:column;justify-content:center;'>"
        f"<h1 style='font-family:\"{DIS}\",sans-serif;font-size:100px;line-height:0.92;"
        f"text-transform:uppercase;color:{s['fg']};word-wrap:break-word;'>"
        "EL FUTURO<br>NO SE CONSUME.<br>SE CONSTRUYE.</h1>"
        f"<p style='font-family:\"{BOD}\",sans-serif;font-size:36px;"
        f"color:{s['acc']};margin-top:40px;'>CreaNovas</p>"
        f"<div style='display:inline-block;padding:20px 56px;background:{s['acc']};"
        f"color:{s['bg']};font-family:\"{DIS}\",sans-serif;font-size:28px;"
        "text-transform:uppercase;border-radius:12px;margin-top:48px;width:fit-content;'>"
        "Comenta &quot;CREAR&quot;</div>"
        "</div>"
        f"{el_handle(s['fg'])}"
        "</div>"
    )
    return wrap_page("Cierre", body)


LAYOUT_FUNCS = {
    "hero":      slide_hero,
    "tesis":     slide_tesis,
    "statement": slide_statement,
    "grid":      slide_grid,
    "close":     slide_close,
}


# ── Pipeline principal ────────────────────────────────────────────────────────

def generate_html_slides(day: str) -> bool:
    day_dir = STORAGE_DIR / day
    html_dir = day_dir / "html"
    html_dir.mkdir(parents=True, exist_ok=True)

    copy_path = day_dir / "05_final_copy.json"
    if not copy_path.exists():
        print(f"Error: No se encontro {copy_path}")
        return False

    slides_copy = load_json(copy_path).get("slides_copy", [])
    total = len(slides_copy)
    print(f"Generando {total} slides HTML para {day}...")

    for idx, sd in enumerate(slides_copy, 1):
        layout, surface_name = PLAN[idx - 1] if idx <= len(PLAN) else ("statement", "light")
        surface = SURFACES[surface_name]
        html = LAYOUT_FUNCS[layout](sd, idx, total, surface)
        (html_dir / f"slide{idx}.html").write_text(html, encoding="utf-8")
        print(f"  [OK] slide{idx}.html  ({layout} / {surface_name})")

    generate_index_html(html_dir, total, day)
    return True


def generate_index_html(html_dir: Path, total: int, day: str):
    slides_html = "".join(
        f"<div class='sc'><div class='sw'>"
        f"<iframe src='slide{i}.html' scrolling='no'></iframe>"
        f"</div><p>Slide {i}</p></div>\n"
        for i in range(1, total + 1)
    )
    html = (
        "<!DOCTYPE html><html lang='es'><head><meta charset='UTF-8'>"
        f"<title>Carrusel {day}</title><style>"
        "*{margin:0;padding:0;box-sizing:border-box;}"
        "body{font-family:sans-serif;background:#111;padding:40px;}"
        "h1{text-align:center;margin-bottom:40px;color:#fff;font-size:28px;}"
        ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:32px;justify-items:center;}"
        ".sc{text-align:center;}"
        ".sw{width:360px;height:450px;overflow:hidden;border:1px solid #333;"
        "border-radius:8px;position:relative;}"
        ".sw iframe{width:1080px;height:1350px;border:none;"
        "transform:scale(0.333);transform-origin:top left;"
        "position:absolute;top:0;left:0;}"
        ".sc p{margin-top:8px;font-size:14px;color:#666;}"
        f"</style></head><body><h1>Carrusel {day}</h1>"
        f"<div class='grid'>{slides_html}</div></body></html>"
    )
    (html_dir / "index.html").write_text(html, encoding="utf-8")
    print("  [OK] index.html")


def main():
    parser = argparse.ArgumentParser(description="Generador de slides HTML - CreaNovas")
    parser.add_argument("--day", default="Lunes")
    args = parser.parse_args()

    print("=" * 60)
    print("GENERADOR DE SLIDES HTML - CARRUSEL CREATOR")
    print("=" * 60)
    print()

    if generate_html_slides(args.day):
        print("\n" + "=" * 60)
        print("GENERACION COMPLETADA")
        print("=" * 60)
        print(f"\nAbre: {STORAGE_DIR / args.day / 'html' / 'index.html'}")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
