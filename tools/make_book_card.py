#!/usr/bin/env python3
"""Generate static/og/book-off-the-shelf.png for the journal post
"The Book That Wouldn't Come Off the Shelf".

A closed book with a small padlock (the book you can't take away), with faint
sound-wave arcs rising off it — the way it finally got shared: as a voice.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "og" / "book-off-the-shelf.png"
W, H, SS = 1200, 630, 2
NOTO = Path("/usr/share/fonts/truetype/noto")
PAPER = (247, 241, 226)
INK, MUTED = (34, 38, 52), (120, 114, 104)
COVER, COVER_DK, PAGES = (74, 96, 120), (54, 72, 92), (236, 228, 210)
LOCK = (198, 150, 70)
WAVE = (150, 170, 150)
WORD = (196, 120, 20)


def font(name, size):
    p = NOTO / name
    if not p.exists():
        sys.exit(f"missing font {p}")
    return ImageFont.truetype(str(p), size * SS)


def s(*v):
    return [x * SS for x in v]


def wrap(draw, text, fnt, max_px):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_px:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W * SS, H * SS), PAPER)
    d = ImageDraw.Draw(img)

    # faint shelf line
    d.line(s(0, 500, W, 500), fill=(214, 204, 186), width=3 * SS)

    # ---- illustration: a standing closed book on the right ----
    bx, by, bw, bh = 820, 150, 230, 320      # book cover box
    # sound-wave arcs rising off the top-right (the fix: it became a voice)
    for i, r in enumerate((70, 115, 160)):
        box = s(bx + bw - 40 - r, by - 40 - r, bx + bw - 40 + r, by - 40 + r)
        d.arc(box, start=-70, end=-20, fill=WAVE, width=(5 - i) * SS)

    # pages (right edge), then cover, then spine
    d.rectangle(s(bx + bw, by + 8, bx + bw + 16, by + bh + 8), fill=PAGES)
    for k in range(6):
        d.line(s(bx + bw + 4, by + 24 + k * 48, bx + bw + 14, by + 24 + k * 48),
               fill=(206, 196, 176), width=2 * SS)
    d.rectangle(s(bx, by, bx + bw, by + bh), fill=COVER)
    d.rectangle(s(bx, by, bx + 26, by + bh), fill=COVER_DK)   # spine
    d.rectangle(s(bx + 46, by + 40, bx + bw - 26, by + 150), outline=PAGES, width=3 * SS)

    # padlock over the fore-edge
    lx, ly = bx + bw - 20, by + bh - 110
    d.arc(s(lx - 2, ly - 34, lx + 54, ly + 22), start=180, end=360, fill=LOCK, width=9 * SS)
    d.rounded_rectangle(s(lx - 16, ly, lx + 68, ly + 72), radius=10 * SS, fill=LOCK)
    d.ellipse(s(lx + 20, ly + 26, lx + 32, ly + 38), fill=COVER_DK)

    # ---- text block on the left ----
    title = font("NotoSerifDisplay-Bold.ttf", 60)
    sub = font("NotoSerif-Italic.ttf", 29)
    words = "The Book That Wouldn't Come Off the Shelf"
    lines = wrap(d, words, title, (bx - 110) * SS)
    y = 130
    for ln in lines:
        d.text(s(80, y), ln, font=title, fill=INK)
        y += 74
    y += 18
    for ln in ("Sold to me in four seconds.", "Then it wouldn't leave the shop."):
        d.text(s(82, y), ln, font=sub, fill=MUTED)
        y += 40

    d.text(s(82, 560), "mrdee.in", font=font("NotoSerif-Bold.ttf", 26), fill=WORD)

    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT, "PNG", optimize=True)
    if OUT.stat().st_size > 300 * 1024:
        img.convert("P", palette=Image.ADAPTIVE, colors=128).save(OUT, "PNG", optimize=True)
    print(OUT.relative_to(ROOT), f"{OUT.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
