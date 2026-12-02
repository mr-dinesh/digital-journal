#!/usr/bin/env python3
"""Generate static/og/idea-list.png, the social card for the note
"What Happened to My Idea List".

A ruled notebook page with the nineteen light bulbs from the March list:
five lit (the ideas that got built), fourteen still dark.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "og" / "idea-list.png"
W, H = 1200, 630
SS = 2  # draw at 2x, then downsample, for smooth circles
NOTO = Path("/usr/share/fonts/truetype/noto")

PAPER = (247, 241, 226)
RULE = (196, 214, 232)
MARGIN_RED = (226, 140, 140)
INK = (34, 38, 52)
MUTED = (110, 106, 98)
LIT = (255, 196, 46)
GLOW = (255, 226, 140)
DARK = (205, 199, 186)
BASE = (150, 144, 132)
TOTAL, BUILT = 19, (1, 4, 6, 11, 15)  # which bulbs are lit; spread out, not first five


def font(name, size):
    p = NOTO / name
    if not p.exists():
        sys.exit(f"missing font {p}")
    return ImageFont.truetype(str(p), size * SS)


def s(*v):
    return [x * SS for x in v]


def bulb(d, cx, cy, r, lit):
    if lit:
        for k, a in ((2.0, 60), (1.55, 110)):  # soft glow rings
            g = tuple(round(c * a / 255 + p * (1 - a / 255)) for c, p in zip(GLOW, PAPER))
            d.ellipse(s(cx - r * k, cy - r * k, cx + r * k, cy + r * k), fill=g)
    d.ellipse(s(cx - r, cy - r, cx + r, cy + r), fill=LIT if lit else DARK)
    # neck and screw base
    nw = r * 0.55
    d.rectangle(s(cx - nw, cy + r * 0.75, cx + nw, cy + r * 1.35), fill=LIT if lit else DARK)
    for i in range(3):
        y = cy + r * 1.35 + i * r * 0.22
        d.rectangle(s(cx - nw, y, cx + nw, y + r * 0.15), fill=BASE)
    if lit:  # filament
        d.line(s(cx - r * 0.3, cy + r * 0.2, cx, cy - r * 0.25, cx + r * 0.3, cy + r * 0.2),
               fill=(196, 120, 20), width=3 * SS)


def main():
    img = Image.new("RGB", (W * SS, H * SS), PAPER)
    d = ImageDraw.Draw(img)

    for y in range(70, H, 40):  # ruled lines
        d.line(s(0, y, W, y), fill=RULE, width=2 * SS)
    d.line(s(96, 0, 96, H), fill=MARGIN_RED, width=3 * SS)

    title = font("NotoSerifDisplay-Bold.ttf", 64)
    sub = font("NotoSerif-Italic.ttf", 30)
    foot = font("NotoSerif-Bold.ttf", 26)

    d.text(s(130, 52), "What happened to", font=title, fill=INK)
    d.text(s(130, 128), "my idea list", font=title, fill=INK)
    d.text(s(132, 228), "Nineteen ideas one Sunday night in March.", font=sub, fill=MUTED)
    d.text(s(132, 268), "Eight months later, five were real.", font=sub, fill=MUTED)

    # 19 bulbs: rows of 10 and 9
    r, gap = 20, 96
    for i in range(TOTAL):
        row, col = divmod(i, 10)
        cx = 172 + col * gap + (gap // 2 if row else 0)
        cy = 390 + row * 110
        bulb(d, cx, cy, r, i in BUILT)

    d.text(s(132, 562), "mrdee.in", font=foot, fill=(196, 120, 20))
    d.text(s(880, 566), "5 lit · 14 waiting", font=font("NotoSerif-Italic.ttf", 24), fill=MUTED)

    img = img.resize((W, H), Image.LANCZOS)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    if OUT.stat().st_size > 300 * 1024:
        img.convert("P", palette=Image.ADAPTIVE, colors=128).save(OUT, "PNG", optimize=True)
    print(OUT.relative_to(ROOT), f"{OUT.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
