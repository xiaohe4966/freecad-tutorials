#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate a cheat-sheet PNG: Sketcher tool icons + names + shortcuts.

Requires icons exported by dump_shortcuts.py (icon dir with <command>.png).
Usage:
  python3 make_cheatsheet.py <icons_dir> <output.png> [--font /System/Library/Fonts/STHeiti\\ Medium.ttc]

Edit the ROWS definitions to choose which tools appear.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

BG = (26, 30, 38); CARD = (34, 40, 52); TXT = (232, 234, 240)
YEL = (255, 214, 10); GRN = (48, 209, 88); MUT = (154, 164, 178)

# rows: (section_title, title_color, [(command, label, shortcut, highlighted)])
ROWS = [
    ("FreeCAD 草图 · 标注尺寸（尺寸约束）速查", YEL, [
        ("Sketcher_ConstrainDistanceX", "水平尺寸（线长/两点水平距离）", "L", 1),
        ("Sketcher_ConstrainDistanceY", "垂直尺寸", "I", 1),
        ("Sketcher_ConstrainDistance", "距离尺寸（任意两点）", "K, D", 1),
        ("Sketcher_ConstrainRadiam", "半径/直径（圆弧自动判断）★推荐", "K, S", 1),
        ("Sketcher_ConstrainRadius", "半径尺寸", "K, R", 0),
        ("Sketcher_ConstrainDiameter", "直径尺寸", "K, O", 0),
        ("Sketcher_ConstrainAngle", "角度尺寸", "K, A", 1),
        ("Sketcher_ConstrainLock", "锁定位置", "K, L", 0),
        ("Sketcher_ConstrainHorVer", "水平/垂直智能", "A", 0),
    ]),
    ("常用几何约束", GRN, [
        ("Sketcher_ConstrainCoincidentUnified", "重合", "C", 0),
        ("Sketcher_ConstrainHorizontal", "水平", "H", 0),
        ("Sketcher_ConstrainVertical", "竖直", "V", 0),
        ("Sketcher_ConstrainParallel", "平行", "P", 0),
        ("Sketcher_ConstrainPerpendicular", "垂直正交", "N", 0),
        ("Sketcher_ConstrainTangent", "相切/共线", "T", 0),
        ("Sketcher_ConstrainEqual", "相等", "E", 0),
        ("Sketcher_ConstrainSymmetric", "对称", "S", 0),
    ]),
]

CW, CH = 210, 158


def draw_row(items, y0, im, dr, font):
    x = 30
    for (cmd, name, sk, hot) in items:
        dr.rounded_rectangle([x, y0, x + CW - 14, y0 + CH - 10], 12, fill=CARD,
                             outline=(YEL if hot else (62, 72, 88)), width=2 if hot else 1)
        ic = Image.open(os.path.join(ICONS, cmd + ".png")).convert("RGBA").resize((52, 52), Image.LANCZOS)
        im.alpha_composite(ic, (x + (CW - 14) // 2 - 26, y0 + 12))
        short = name.split("（")[0]; rest = name[len(short):]
        fnt = font(15); fsk = font(15)
        w = dr.textbbox((0, 0), short, font=fnt)[2]
        dr.text((x + (CW - 14) // 2 - w / 2, y0 + 72), short, font=fnt, fill=TXT)
        if rest:
            fnt2 = font(11)
            w2 = dr.textbbox((0, 0), rest, font=fnt2)[2]
            dr.text((x + (CW - 14) // 2 - w2 / 2, y0 + 94), rest, font=fnt2, fill=MUT)
        w3 = dr.textbbox((0, 0), sk, font=fsk)[2] + 18
        cy = y0 + 118
        dr.rounded_rectangle([x + (CW - 14) // 2 - w3 / 2, cy, x + (CW - 14) // 2 + w3 / 2, cy + 24],
                             7, fill=(0, 0, 0), outline=YEL, width=1)
        dr.text((x + (CW - 14) // 2 - w3 / 2 + 9, cy + 2), sk, font=fsk, fill=YEL)
        x += CW


if __name__ == "__main__":
    ICONS = sys.argv[1]
    OUT = sys.argv[2]
    FONT_PATH = "/System/Library/Fonts/STHeiti Medium.ttc"
    if "--font" in sys.argv:
        FONT_PATH = sys.argv[sys.argv.index("--font") + 1]

    def F(sz): return ImageFont.truetype(FONT_PATH, sz)

    n_cols = max(len(r[2]) for r in ROWS)
    W = 30 + n_cols * CW + 20
    y = 100
    for _t, _c, items in ROWS:
        y += CH + 50
    H = y + 50

    im = Image.new("RGBA", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((30, 26), ROWS[0][0], font=F(26), fill=ROWS[0][1])
    dr.text((30, 64), "用法：先选中 线段 / 两个点 / 圆 → 按快捷键（或点图标）→ 弹窗输入数值 → 回车", font=F(15), fill=TXT)

    y = 96
    for title, color, items in ROWS[1:]:
        pass
    # first row title already drawn above; draw subsequent rows
    y = 96
    draw_row(ROWS[0][2], y, im, dr, F)
    y += CH + 50
    for title, color, items in ROWS[1:]:
        dr.text((30, y - 34), title, font=F(20), fill=color)
        draw_row(items, y, im, dr, F)
        y += CH + 50

    dr.text((30, H - 28), "来源：直接读取本机 FreeCAD 配置的真实快捷键 · 悬停工具栏图标也会显示名字和快捷键", font=F(13), fill=MUT)
    im.convert("RGB").save(OUT, quality=92)
    print("saved", OUT, im.size)
