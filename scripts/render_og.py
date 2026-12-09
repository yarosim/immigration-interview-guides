#!/usr/bin/env python3
"""Render the 1200x630 Open Graph image. Geometric brand mark only; no photos."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "og.png"
WIDTH, HEIGHT = 1200, 630
NAVY = (11, 61, 145)
GOLD = (242, 182, 0)
RED = (179, 27, 27)
WHITE = (255, 255, 255)
CREAM = (246, 248, 252)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def draw_sheet(draw: ImageDraw.ImageDraw, x: int, y: int, w: int, h: int) -> None:
    draw.rounded_rectangle((x, y, x + w, y + h), radius=18, fill=CREAM)
    fold = 56
    draw.polygon(
        [(x + w - fold, y), (x + w, y + fold), (x + w - fold, y + fold)],
        fill=(214, 222, 238),
    )
    line = GOLD
    for i in range(5):
        yy = y + 110 + i * 42
        draw.rectangle((x + 36, yy, x + w - 48, yy + 10), fill=line if i == 0 else (190, 204, 226))


def main() -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), NAVY)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, WIDTH, 18), fill=GOLD)
    draw.rectangle((0, HEIGHT - 18, WIDTH, HEIGHT), fill=GOLD)
    draw.rectangle((0, 0, 18, HEIGHT), fill=RED)

    draw_sheet(draw, 860, 120, 270, 390)

    label = font(FONT_BOLD, 28)
    title = font(FONT_BOLD, 68)
    sub = font(FONT_REG, 28)
    note = font(FONT_BOLD, 26)

    draw.text((72, 120), "MYPATHWAYUSA", font=label, fill=GOLD)
    draw.text((72, 190), "Free immigration", font=title, fill=WHITE)
    draw.text((72, 275), "interview guides", font=title, fill=WHITE)
    draw.text((72, 390), "128 civics questions", font=sub, fill=CREAM)
    draw.text((72, 432), "Marriage green card  ·  K-1  ·  I-751", font=sub, fill=CREAM)
    draw.rounded_rectangle((72, 500, 360, 556), radius=10, fill=RED)
    draw.text((96, 512), "Not legal advice", font=note, fill=WHITE)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUT, "PNG", optimize=True)
    saved = Image.open(OUT)
    if saved.size != (WIDTH, HEIGHT):
        raise SystemExit(f"unexpected size {saved.size}")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
