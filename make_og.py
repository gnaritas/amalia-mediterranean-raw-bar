#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Amália Mediterranean Raw Bar.
Deep garnet field (fado/moody-red), cream serif wordmark, gold hairline, cobalt azulejo
grid band along the bottom with an oyster glyph medallion. Shop identity only — no builder
tokens. Hard fit assertions."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
OXBLOOD = (42, 15, 24)
GARNET = (61, 22, 34)
CREAM = (246, 239, 226)
GOLD_HI = (217, 164, 90)
DIM = (199, 178, 153)
AZUL = (29, 78, 143)
AZUL_HI = (63, 126, 196)

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def SANS(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), GARNET)
dr = ImageDraw.Draw(img)

# vertical garnet gradient (oxblood top-left -> garnet)
for y in range(H - 110):
    t = y / max(1, H - 110)
    r = int(OXBLOOD[0] + (GARNET[0] - OXBLOOD[0]) * t * .65)
    g = int(OXBLOOD[1] + (GARNET[1] - OXBLOOD[1]) * t * .65)
    b = int(OXBLOOD[2] + (GARNET[2] - OXBLOOD[2]) * t * .65)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# azulejo grid band bottom (CSS-like: cobalt field + cream hairline grid + cobalt-light overlay squares)
BAND = 110
dr.rectangle([(0, H - BAND), (W, H)], fill=AZUL)
for x in range(0, W, 55):
    dr.line([(x, H - BAND), (x, H)], fill=(AZUL_HI[0], AZUL_HI[1], AZUL_HI[2]), width=2)
for yy in range(H - BAND, H, 55):
    dr.line([(0, yy), (W, yy)], fill=(AZUL_HI[0], AZUL_HI[1], AZUL_HI[2]), width=2)
for x in range(0, W, 110):
    for yy in range(H - BAND, H, 110):
        dr.rectangle([(x + 6, yy + 6), (x + 49, yy + 49)], outline=CREAM, width=2)
        dr.ellipse([(x + 20, yy + 20), (x + 35, yy + 35)], fill=CREAM)

# gold hairline above the band
dr.line([(0, H - BAND - 6), (W, H - BAND - 6)], fill=GOLD_HI, width=3)

# oyster glyph (line art) top-right, echoing the site mark
def oyster(cx, cy, s, lw, shell, inner):
    dr.ellipse([(cx - 110 * s, cy - 78 * s), (cx + 110 * s, cy + 78 * s)], outline=shell, width=lw)
    dr.arc([(cx - 96 * s, cy - 96 * s), (cx + 96 * s, cy + 66 * s)], start=200, end=340, fill=inner, width=lw)
    dr.ellipse([(cx - 12 * s, cy - 20 * s), (cx + 12 * s, cy + 4 * s)], fill=(63, 126, 196))
oyster(1030, 210, .9, 7, CREAM, GOLD_HI)

# text block left
dr.text((76, 60), "DOYLESTOWN · BUCKS COUNTY, PENNSYLVANIA", font=SANS(22), fill=GOLD_HI)
dr.text((72, 110), "Amália", font=SERIF(150), fill=CREAM)
dr.text((78, 276), "Mediterranean Raw Bar", font=SERIF(64), fill=GOLD_HI)
# gold rule
dr.line([(80, 372), (560, 372)], fill=GOLD_HI, width=4)
dr.text((78, 396), "Portuguese kitchen · full raw bar · BYOB", font=SANS(34), fill=CREAM)
dr.text((78, 448), "Open daily for lunch & dinner — 52 E. State Street", font=SANS(28), fill=DIM)

# wordmark must clear the medallion
wm = dr.textlength("Mediterranean Raw Bar", font=SERIF(64))
assert wm < 900, f"wordmark {wm} collides medallion"
w2 = dr.textlength("Open daily for lunch & dinner — 52 E. State Street", font=SANS(28))
assert w2 < 940, f"line2 {w2} collides medallion"

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
