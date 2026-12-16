#!/usr/bin/env python3
"""Generate static/og/fake-key-real-alarm.png, the social card for the note
"A Fake Key That Texts Me When Someone Steals It".

A decoy key on a dark ground, alert rings spreading from its bow, and the
phone notification it ends up as.
"""

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "og" / "fake-key-real-alarm.png"
W, H = 1200, 630
SS = 2
NOTO = Path("/usr/share/fonts/truetype/noto")

BG = (20, 24, 38)
BG2 = (28, 34, 54)
CANARY = (255, 196, 46)
CANARY_DIM = (120, 96, 40)
INK = (240, 238, 230)
MUTED = (150, 156, 176)
CARD = (38, 46, 70)


def font(name, size):
    p = NOTO / name
    if not p.exists():
        sys.exit(f"missing font {p}")
    return ImageFont.truetype(str(p), size * SS)


def s(*v):
    return [x * SS for x in v]


def mix(a, b, t):
    return tuple(round(x * (1 - t) + y * t) for x, y in zip(a, b))


def main():
    img = Image.new("RGB", (W * SS, H * SS), BG)
    d = ImageDraw.Draw(img)

    # soft vertical wash
    for y in range(H * SS):
        d.line([(0, y), (W * SS, y)], fill=mix(BG, BG2, y / (H * SS)))

    # alert rings around the key bow
    cx, cy = 230, 215
    for i, r in enumerate((110, 150, 190, 230)):
        col = mix(BG2, CANARY, 0.55 - i * 0.13)
        d.ellipse(s(cx - r, cy - r, cx + r, cy + r), outline=col, width=3 * SS)

    # the key: bow, shaft, teeth
    bowr = 70
    d.ellipse(s(cx - bowr, cy - bowr, cx + bowr, cy + bowr), fill=CANARY)
    d.ellipse(s(cx - 30, cy - 30, cx + 30, cy + 30), fill=BG)
    sx0, sx1, sh = cx + bowr - 10, cx + 330, 22
    d.rectangle(s(sx0, cy - sh / 2, sx1, cy + sh / 2), fill=CANARY)
    for tx, th in ((sx1 - 130, 58), (sx1 - 82, 42), (sx1 - 34, 64)):
        d.rectangle(s(tx, cy + sh / 2 - 2, tx + 30, cy + th), fill=CANARY)

    # cut line through the shaft: the tripwire
    d.rectangle(s(sx0 + 90, cy - 30, sx0 + 104, cy + 30), fill=(30, 36, 58))

    # the notification
    nx, ny, nw, nh = 640, 130, 500, 150
    d.rounded_rectangle(s(nx, ny, nx + nw, ny + nh), radius=22 * SS, fill=CARD)
    d.ellipse(s(nx + 26, ny + 28, nx + 94, ny + 96), fill=CANARY)
    # a tiny canary: body, head, beak
    d.ellipse(s(nx + 42, ny + 48, nx + 80, ny + 80), fill=BG)
    d.ellipse(s(nx + 62, ny + 40, nx + 82, ny + 60), fill=BG)
    d.polygon(s(nx + 80, ny + 48, nx + 90, ny + 52, nx + 80, ny + 56), fill=BG)
    d.text(s(nx + 118, ny + 24), "Canary tripped", font=font("NotoSans-Bold.ttf", 34), fill=INK)
    mono = font("NotoSansMono-Regular.ttf", 24)
    d.text(s(nx + 118, ny + 74), "Action: GetCallerIdentity", font=mono, fill=MUTED)
    d.text(s(nx + 118, ny + 108), "Agent:  aws-cli", font=mono, fill=MUTED)

    # title
    tf = font("NotoSerif-Bold.ttf", 62)
    d.text(s(70, 440), "A fake key that texts me", font=tf, fill=INK)
    d.text(s(70, 515), "when someone steals it", font=tf, fill=CANARY)
    d.text(s(1010, 566), "mrdee.in", font=font("NotoSerif-Bold.ttf", 26), fill=CANARY)

    img = img.resize((W, H), Image.LANCZOS)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.quantize(colors=96, dither=Image.NONE).save(OUT, optimize=True)
    print(OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
