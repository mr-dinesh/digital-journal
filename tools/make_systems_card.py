#!/usr/bin/env python3
"""Generate static/og/systems.png for the note "I Need a System to Be Myself".

A 2026 timeline on notebook paper: each system is a bar that just stops.
Voice notes (started 2 Dec) is drawn dotted, running to mid-January.
"""

import datetime as dt
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "og" / "systems.png"
W, H, SS = 1200, 630, 2
NOTO = Path("/usr/share/fonts/truetype/noto")
PAPER, RULE, MARGIN_RED = (247, 241, 226), (196, 214, 232), (226, 140, 140)
INK, MUTED, ACCENT = (34, 38, 52), (120, 114, 104), (196, 120, 20)
START, END = dt.date(2026, 5, 1), dt.date(2027, 1, 31)
X0, X1 = 140, 1120
BARS = [  # label, start, end, colour, dotted
    ("Push-ups", dt.date(2026, 6, 11), dt.date(2026, 7, 22), (70, 110, 160), False),
    ("Daily Lines", dt.date(2026, 9, 22), dt.date(2026, 10, 28), (170, 80, 70), False),
    ("Voice notes", dt.date(2026, 12, 2), dt.date(2027, 1, 13), ACCENT, True),
]


def font(name, size):
    p = NOTO / name
    if not p.exists():
        sys.exit(f"missing font {p}")
    return ImageFont.truetype(str(p), size * SS)


def s(*v):
    return [x * SS for x in v]


def xpos(d):
    return X0 + (X1 - X0) * (d - START).days / (END - START).days


def main():
    img = Image.new("RGB", (W * SS, H * SS), PAPER)
    d = ImageDraw.Draw(img)
    for y in range(70, H, 40):
        d.line(s(0, y, W, y), fill=RULE, width=2 * SS)
    d.line(s(96, 0, 96, H), fill=MARGIN_RED, width=3 * SS)

    d.text(s(130, 40), "I need a system", font=font("NotoSerifDisplay-Bold.ttf", 60), fill=INK)
    d.text(s(130, 112), "to be myself", font=font("NotoSerifDisplay-Bold.ttf", 60), fill=INK)
    sub = font("NotoSerif-Italic.ttf", 28)
    d.text(s(132, 200), "My systems last about six weeks.", font=sub, fill=MUTED)
    d.text(s(132, 238), "I've started to think that might be fine.", font=sub, fill=MUTED)

    small = font("NotoSerif-Regular.ttf", 19)
    axis_y = 540
    d.line(s(X0, axis_y, X1, axis_y), fill=MUTED, width=2 * SS)
    m = START
    while m <= END:
        x = xpos(m)
        d.line(s(x, axis_y - 6, x, axis_y + 6), fill=MUTED, width=2 * SS)
        d.text(s(x - 14, axis_y + 10), m.strftime("%b"), font=small, fill=MUTED)
        m = (m.replace(day=28) + dt.timedelta(days=4)).replace(day=1)

    label = font("NotoSerif-Bold.ttf", 22)
    for i, (name, a, b, col, dotted) in enumerate(BARS):
        y = 330 + i * 62
        xa, xb = xpos(a), xpos(b)
        if dotted:
            x = xa
            while x < xb:
                d.rectangle(s(x, y, min(x + 14, xb), y + 22), fill=col)
                x += 22
        else:
            d.rectangle(s(xa, y, xb, y + 22), fill=col)
        d.text(s(xa, y - 30), name, font=label, fill=INK)

    d.text(s(132, 584), "mrdee.in", font=font("NotoSerif-Bold.ttf", 24), fill=ACCENT)
    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT, "PNG", optimize=True)
    if OUT.stat().st_size > 300 * 1024:
        img.convert("P", palette=Image.ADAPTIVE, colors=128).save(OUT, "PNG", optimize=True)
    print(OUT.relative_to(ROOT), f"{OUT.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
