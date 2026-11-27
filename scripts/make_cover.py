# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10.1", "cairosvg>=2.7"]
# ///
"""Render a book cover as a JPEG: a plain sans title over a line-art emblem.

Usage: uv run scripts/make_cover.py "<title>" "<author>" out.jpg [emblem.svg]

Every cover follows one scheme, so the shelf reads as a series: a flat
background colour, the title in capitals at the top, and one object from the
story drawn as outline art in a darker shade of the background, large enough
to run off the edges. The emblem is optional; without it the cover is the
title alone.

The emblem SVG is line art on a 1000x1000 viewBox. Its fill, stroke colour,
default stroke width and line caps are set here, so every emblem draws in the
same hand; the file supplies only the shapes.

The colour comes from a `data-palette="<name>"` attribute on the emblem's
<svg> element, naming one of PALETTES below; without one it is picked from
the title, so a story keeps its cover across rebuilds either way. The size is Kindle's recommended 1600x2560.
"""

import hashlib
import io
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2560
TITLE_WIDTH = W - 260
TITLE_TOP = 180
TEXT = "#f2e46b"
EMBLEM_SIZE = 1900
EMBLEM_CENTRE_Y = 1320
STROKE = 16

# name: (background, emblem ink), a saturated jacket colour and a darker shade.
PALETTES = {
    "brick": ("#c4553a", "#8f3a26"),
    "teal": ("#2f8a7c", "#1f5f55"),
    "magenta": ("#b0457f", "#7a2c57"),
    "blue": ("#3f86b8", "#2a5d82"),
    "orange": ("#d07a2c", "#93531a"),
    "olive": ("#6b7f3a", "#4a5927"),
    "violet": ("#6a5aa8", "#463a78"),
    "crimson": ("#a8424a", "#742a31"),
}

# Tried in order before falling back to fontconfig, then to Pillow's own font.
TITLE_FONTS = [
    "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf",
    "/System/Library/Fonts/Supplemental/Futura.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
AUTHOR_FONTS = [
    "/usr/share/fonts/opentype/urw-base35/URWGothic-Book.otf",
    "/System/Library/Fonts/Supplemental/Futura.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def palette(title: str, emblem: str | None) -> tuple[str, str]:
    """The emblem's `data-palette`, if it names one, else one picked from the title."""
    named = re.search(r'<svg[^>]*\bdata-palette="([a-z]+)"', emblem or "")
    if named and named.group(1) in PALETTES:
        return PALETTES[named.group(1)]
    if named:
        sys.exit(f"make_cover: unknown palette {named.group(1)!r}; "
                 f"choose one of {', '.join(PALETTES)}")
    digest = hashlib.sha256(title.encode("utf-8")).digest()
    return list(PALETTES.values())[digest[0] % len(PALETTES)]


def loads(path: str) -> bool:
    try:
        ImageFont.truetype(path, 10)
        return True
    except OSError:
        return False


def font_path(candidates: list[str], pattern: str) -> str | None:
    for path in candidates:
        if loads(path):
            return path
    if shutil.which("fc-match"):
        out = subprocess.run(["fc-match", "-f", "%{file}", pattern],
                             capture_output=True, text=True).stdout.strip()
        if out and loads(out):
            return out
    return None


def load(path: str | None, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size) if path else ImageFont.load_default(size)


def wrap(draw: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and draw.textlength(trial, font=font) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line] if line else lines


def fit_title(draw, title, path):
    """Largest size at which the title fits in at most four lines."""
    for size in range(300, 60, -10):
        font = load(path, size)
        lines = wrap(draw, title, font, TITLE_WIDTH)
        if len(lines) <= 4 and all(draw.textlength(ln, font=font) <= TITLE_WIDTH
                                   for ln in lines):
            return font, lines, size
    font = load(path, 60)
    return font, wrap(draw, title, font, TITLE_WIDTH), 60


def emblem_svg(svg: str, ink: str) -> str:
    """Wrap the emblem's shapes in the house style: unfilled, one ink, one weight."""
    body = re.sub(r"<\?xml[^>]*\?>", "", svg)
    body = re.sub(r"</?svg[^>]*>", "", body)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" '
            f'width="{EMBLEM_SIZE}" height="{EMBLEM_SIZE}">'
            f'<g fill="none" stroke="{ink}" stroke-width="{STROKE}" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')


def draw_emblem(img: Image.Image, svg: str, ink: str) -> None:
    import cairosvg

    png = cairosvg.svg2png(bytestring=emblem_svg(svg, ink).encode("utf-8"))
    layer = Image.open(io.BytesIO(png)).convert("RGBA")
    img.paste(layer, ((W - EMBLEM_SIZE) // 2, EMBLEM_CENTRE_Y - EMBLEM_SIZE // 2), layer)


def render(title: str, author: str, emblem: str | None = None) -> Image.Image:
    bg, ink = palette(title, emblem)
    img = Image.new("RGB", (W, H), bg)
    if emblem:
        draw_emblem(img, emblem, ink)
    draw = ImageDraw.Draw(img)

    font, lines, size = fit_title(draw, title.upper(), font_path(TITLE_FONTS, "sans:bold"))
    y = TITLE_TOP
    for ln in lines:
        draw.text((W // 2, y), ln, font=font, fill=TEXT, anchor="ma")
        y += int(size * 1.02)

    author_font = load(font_path(AUTHOR_FONTS, "sans"), 96)
    draw.text((W // 2, H - 200), author.upper(), font=author_font, fill=TEXT, anchor="ms")
    return img


def main() -> None:
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    title, author, out = sys.argv[1:4]
    emblem = Path(sys.argv[4]).read_text(encoding="utf-8") if len(sys.argv) == 5 else None
    render(title, author, emblem).save(out, "JPEG", quality=90)
    print(out)


if __name__ == "__main__":
    main()
