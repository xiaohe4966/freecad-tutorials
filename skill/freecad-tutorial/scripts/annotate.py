# -*- coding: utf-8 -*-
# Annotate FreeCAD screenshots: red rings + numbered badges (coords in 1080-view space, scaled to actual)
from PIL import Image, ImageDraw, ImageFont
import os

SRC = "/Users/xiaohem6/WorkBuddy/2026-12-31-15-10-59/freecad_shots"
DST = os.path.join(SRC, "annotated")
os.makedirs(DST, exist_ok=True)

FONT_PATH = "/System/Library/Fonts/Helvetica.ttc"

RED = (255, 59, 48)
YELLOW = (255, 214, 10)
WHITE = (255, 255, 255)

# annotations: {image: [(num, cx, cy, half_w, half_h, kind)]}
# kind: 'ring' = ellipse ring; 'spot' = small ring (icon)
ANN = {
    "00_startup": [
        (1, 157, 33, 36, 13, "ring"),
        (2, 45, 78, 40, 14, "ring"),
        (3, 540, 597, 60, 8, "ring"),
        (4, 360, 300, 130, 90, "ring"),
    ],
    "01_partdesign": [
        (1, 157, 33, 38, 14, "ring"),
        (2, 150, 115, 55, 20, "ring"),
    ],
    "02_body": [
        (1, 168, 49, 12, 9, "spot"),
        (2, 30, 93, 30, 12, "ring"),
        (3, 965, 160, 110, 25, "ring"),
    ],
    "03_plane_select": [
        (1, 985, 152, 20, 9, "spot"),
        (2, 915, 253, 90, 10, "ring"),
        (3, 950, 360, 100, 50, "ring"),
    ],
    "04_sketch_rect": [
        (1, 600, 317, 100, 60, "ring"),
        (2, 966, 170, 90, 10, "ring"),
        (3, 300, 49, 150, 9, "ring"),
        (4, 660, 49, 110, 9, "ring"),
        (5, 985, 135, 20, 9, "spot"),
    ],
    "05_sketch_constrained": [
        (1, 966, 170, 60, 10, "ring"),
        (2, 598, 405, 40, 10, "spot"),
        (3, 722, 345, 30, 20, "spot"),
        (4, 966, 310, 90, 60, "ring"),
    ],
    "06_pad_dialog": [
        (1, 204, 49, 12, 9, "spot"),
        (2, 965, 240, 105, 100, "ring"),
        (3, 1000, 224, 45, 8, "ring"),
        (4, 985, 153, 20, 9, "spot"),
    ],
    "07_solid_done": [
        (1, 600, 340, 220, 180, "ring"),
        (2, 30, 105, 30, 14, "ring"),
        (3, 1048, 72, 25, 25, "ring"),
    ],
    "08_sketch_outside_body": [
        (1, 45, 105, 40, 12, "ring"),
        (2, 325, 345, 85, 60, "ring"),
        (3, 60, 365, 55, 45, "ring"),
    ],
    "09_pad_error_dialog": [
        (1, 540, 293, 75, 25, "ring"),
        (2, 547, 313, 15, 7, "spot"),
        (3, 48, 130, 40, 9, "ring"),
    ],
}

def font(sz):
    return ImageFont.truetype(FONT_PATH, sz)

def annotate(name):
    im = Image.open(os.path.join(SRC, name + ".png")).convert("RGB")
    W, H = im.size
    s = W / 1080.0
    dr = ImageDraw.Draw(im)
    f_big = font(int(26 * s / 1.6))
    for (num, cx, cy, hw, hh, kind) in ANN.get(name, []):
        x, y, rw, rh = cx * s, cy * s, hw * s, hh * s
        lw = max(3, int(2.2 * s / 1.4))
        # ring
        dr.ellipse([x - rw, y - rh, x + rw, y + rh], outline=RED, width=lw)
        # badge: above-left of ring; if that would cover toolbar rows (<90px
        # view space), place it below the ring; clamp x inside image
        br = int(16 * s / 1.6)
        bx = max(br + 6, x - rw)
        if y - rh - br * 2 < 90 * s:
            by = y + rh + br * 2
        else:
            by = y - rh
        dr.ellipse([bx - br, by - br * 2, bx + br, by], fill=YELLOW, outline=RED, width=max(2, lw // 2))
        fnum = font(int(br * 1.4))
        tb = dr.textbbox((0, 0), str(num), font=fnum)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        dr.text((bx - tw / 2 - tb[0], by - br * 2 + (br * 2 - th) / 2 - tb[1]), str(num),
                font=fnum, fill=(0, 0, 0))
    out = os.path.join(DST, name + ".png")
    im.save(out)
    print("saved", out, W, H)

for n in ANN:
    annotate(n)
print("ALL ANNOTATED")
