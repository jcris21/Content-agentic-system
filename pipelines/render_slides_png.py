"""
Renderiza cada slideN.html del folder html/ a su PNG estático 1080x1350
en el mismo folder.

Uso:
  python pipelines/render_slides_png.py --html-dir "storage/runs/Carousel-slices/Lunes/html"
"""
import argparse, glob, os
from playwright.sync_api import sync_playwright


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html-dir", required=True)
    args = ap.parse_args()

    slides = sorted(
        glob.glob(os.path.join(args.html_dir, "slide*.html")),
        key=lambda p: int("".join(c for c in os.path.basename(p) if c.isdigit())),
    )
    if not slides:
        raise SystemExit("No se encontraron slideN.html")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for slide in slides:
            url = "file:///" + os.path.abspath(slide).replace("\\", "/")
            page.goto(url, wait_until="networkidle")
            page.wait_for_timeout(1500)  # deja cargar fuentes y poster del video
            png = os.path.splitext(slide)[0] + ".png"
            page.screenshot(path=png, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            print("PNG:", png)
        browser.close()


if __name__ == "__main__":
    main()
