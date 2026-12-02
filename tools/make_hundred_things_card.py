#!/usr/bin/env python3
"""Generate static/og/hundred-things.png for the note "A Hundred Things in Twelve Days".

Notebook paper with the numbers 1-100: the early stretch in plain ink, the
private middle (31-60) blacked out, and the late items the essay quotes
highlighted.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "og" / "hundred-things.png"
W, H, SS = 1200, 630, 2
NOTO = Path("/usr/share/fonts/truetype/noto")
PAPER, RULE, MARGIN_RED = (247, 241, 226), (196, 214, 232), (226, 140, 140)
INK, MUTED, BLACK, HI = (34, 38, 52), (120, 114, 104), (28, 28, 30), (255, 214, 92)
QUOTED = {61, 66, 67, 71, 72, 81, 82, 88}


def font(name, size):
    p = NOTO / name
    if not p.exists():
        sys.exit(f"missing font {p}")
    return ImageFont.truetype(str(p), size * SS)


def s(*v):
    return [x * SS for x in v]


def main():
    img = Image.new("RGB", (W * SS, H * SS), PAPER)
    d = ImageDraw.Draw(img)
    for y in range(70, H, 40):
        d.line(s(0, y, W, y), fill=RULE, width=2 * SS)
    d.line(s(96, 0, 96, H), fill=MARGIN_RED, width=3 * SS)

    title = font("NotoSerifDisplay-Bold.ttf", 58)
    sub = font("NotoSerif-Italic.ttf", 28)
    num = font("NotoSerif-Regular.ttf", 22)
    d.text(s(130, 40), "A hundred things", font=title, fill=INK)
    d.text(s(130, 110), "in twelve days", font=title, fill=INK)
    d.text(s(132, 200), "The first twenty were easy. The interesting", font=sub, fill=MUTED)
    d.text(s(132, 238), "ones started somewhere after sixty.", font=sub, fill=MUTED)

    x0, y0, cw, rh = 132, 300, 102, 26  # 10 x 10 grid of numbers
    for n in range(1, 101):
        r, c = divmod(n - 1, 10)
        x, y = x0 + c * cw, y0 + r * rh
        label = f"{n}."
        if 31 <= n <= 60:  # the private middle, blacked out
            d.rectangle(s(x - 4, y + 3, x + 58, y + 23), fill=BLACK)
            continue
        if n in QUOTED:
            d.rectangle(s(x - 4, y + 3, x + 46, y + 23), fill=HI)
        d.text(s(x, y), label, font=num, fill=INK if n > 60 else MUTED)

    d.text(s(132, 574), "mrdee.in", font=font("NotoSerif-Bold.ttf", 26), fill=(196, 120, 20))
    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT, "PNG", optimize=True)
    if OUT.stat().st_size > 300 * 1024:
        img.convert("P", palette=Image.ADAPTIVE, colors=128).save(OUT, "PNG", optimize=True)
    print(OUT.relative_to(ROOT), f"{OUT.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
