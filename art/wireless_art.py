#!/usr/bin/env python3
"""Stage 4 (1985) pictures.

  wireless : the set's face, the whole screen (the wireless screen,
             src/wireless.asm): a 1930s-looking cathedral cabinet, the
             grille with its fretwork, the paper tag over the grille's right
             half (its text is printed by the game, on white paper, rows
             4-8, cells 16-30), the dial
             window black (rows 10-19, the green settings go there), a
             brass bezel, three knobs on the base, rows 21-23 black for
             the keys.
  brownsbay: (stage 4 step 2) Janet Boyd's house at Brown's Bay, 1 March
             1711, evening (rows 0-13): a turf fire, nets drying on the
             rafters, Janet mending a net by the fire, Bessie kneading
             at the table, the blue cloak on its peg by the door. Two
             ordinary women at home: the echo that clears them.
  attic    : the attic at Braehead, 1985 (rows 0-13): the slope of the
             roof, a skylight's grey daylight, tea chests, the set on the
             boards with the dust sheet half off it, its dial faintly green.

Nothing here is copied from any game: a plain wooden wireless.
Writes art/<name>.scr and art/<name>.png (preview).
"""
import math
import os
from PIL import Image, ImageDraw
from render import Pic, scr_preview, K, BLUE, GREEN, YELLOW, WHITE, BR

HERE = os.path.dirname(os.path.abspath(__file__))

# the wireless screen's layout, in character cells (src/wireless.asm uses
# the same numbers)
TAG = (16, 4, 15, 5)         # col, row, width, height: the paper tag
WIN = (10, 19)               # the dial window's rows


def wood(p, pts, base=0.34):
    p.poly(pts, base, YELLOW)


def wireless():
    p = Pic((0, 24), ink=YELLOW, seed=1985)
    p.rect(0, 0, 255, 191, 0.0)
    # the cabinet: a cathedral arch on a body, the whole width
    cx = 128
    top, shoulder = 2, 60
    arch = [(cx + 112 * math.cos(a), shoulder - (shoulder - top) * math.sin(a))
            for a in [math.pi * i / 40 for i in range(41)]]
    wood(p, [(16, 78), (16, shoulder)] + arch[::-1] + [(240, shoulder), (240, 78)])
    p.rect(2, 76, 253, 168, 0.34, YELLOW)                       # the body
    for y in range(78, 168, 5):                                 # the grain, faint
        p.line([(4, y + (y * 3) % 2), (251, y + 1)], 0.26)
    # the grille: an inner arch, cloth behind, fretwork in front
    gx0, gx1, gy0, gy1 = 44, 212, 12, 72
    inner = [(cx + 84 * math.cos(a), 44 - 32 * math.sin(a))
             for a in [math.pi * i / 40 for i in range(41)]]
    grille = [(gx0, gy1), (gx0, 44)] + inner[::-1] + [(gx1, 44), (gx1, gy1)]
    p.poly(grille, 0.04, YELLOW)
    rays = p.lum.copy()                                         # sunburst fretwork, inside the grille only
    d = ImageDraw.Draw(rays)
    for k in range(-6, 7):
        ang = math.pi / 2 + k * 0.2
        d.line([(cx, gy1 + 6), (cx + 120 * math.cos(ang), gy1 + 6 - 120 * math.sin(ang))],
               fill=int(0.6 * 255), width=3)
    mask = Image.new("L", rays.size, 0)
    ImageDraw.Draw(mask).polygon(grille, fill=255)
    p.lum.paste(rays, (0, 0), mask)
    p.ellipse((cx - 18, gy1 - 12, cx + 18, gy1 + 24), 0.40, YELLOW)   # the hub
    # the cabinet edge over the fretwork's ends
    edge = [(cx + 96 * math.cos(a), 46 - 40 * math.sin(a))
            for a in [math.pi * i / 40 for i in range(41)]]
    for a, b in zip(edge, edge[1:]):
        p.line([a, b], 0.6, 3)
    p.line([(32, 46), (32, 76)], 0.6, 3)
    p.line([(224, 46), (224, 76)], 0.6, 3)
    # the tag (the game prints it): black here; its string up to the hub
    c, r, w, h = TAG
    p.rect(c * 8 - 4, r * 8 - 4, (c + w) * 8 + 3, (r + h) * 8 + 3, 0.0)
    p.line([(c * 8 - 4, r * 8), (cx - 10, 14), (cx - 40, 10)], 0.9, 1, WHITE)
    # the dial window: black glass in a brass bezel
    y0, y1 = WIN[0] * 8, (WIN[1] + 1) * 8
    p.rect(6, y0 - 4, 249, y1 + 3, 0.85, YELLOW + BR)
    p.rect(8, y0 - 2, 247, y1 + 1, 0.0)
    p.rect(8, y0, 247, y1 - 1, 0.0)
    # three knobs on the base
    for kx in (40, 128, 216):
        p.ellipse((kx - 8, 162, kx + 8, 174), 0.75, YELLOW + BR)
        p.ellipse((kx - 3, 165, kx + 3, 171), 0.35)
    p.rect(0, 176, 255, 191, 0.0)                               # rows 22-23: the keys
    p.grain(3)
    return p


def attic():
    p = Pic((0, 14), ink=WHITE, seed=1986)
    PH = 112
    p.rect(0, 0, 255, PH - 1, 0.0)
    # the slope of the roof: rafters running down to the left
    for k in range(0, 300, 30):
        p.line([(k, 0), (k - 80, PH)], 0.16, 3)
    p.poly([(0, 0), (256, 0), (256, 8), (0, 40)], 0.08)
    # the skylight, grey daylight falling in a shaft
    p.poly([(176, 6), (232, 2), (236, 30), (180, 34)], 0.85, WHITE + BR)
    p.line([(206, 4), (208, 32)], 0.2)
    p.poly([(180, 34), (236, 30), (250, PH), (150, PH)], 0.16, WHITE)
    # the boards
    for y in (84, 92, 102):
        p.line([(0, y), (255, y)], 0.12)
    # tea chests, left, in the dark
    p.rect(14, 54, 54, 90, 0.18, WHITE)
    p.rect(40, 62, 74, 92, 0.24, WHITE)
    p.line([(14, 60), (54, 60)], 0.05)
    # the set: a cathedral shape on the boards, the sheet pulled off it
    sx, sy = 128, 96
    arc = [(sx + 28 * math.cos(a), sy - 40 - 20 * math.sin(a))
           for a in [math.pi * i / 20 for i in range(21)]]
    p.poly([(sx - 28, sy), (sx - 28, sy - 40)] + arc[::-1] + [(sx + 28, sy - 40), (sx + 28, sy)], 0.45, YELLOW)
    arc2 = [(sx + 18 * math.cos(a), sy - 40 - 12 * math.sin(a))
            for a in [math.pi * i / 20 for i in range(21)]]
    p.poly([(sx - 18, sy - 30), (sx - 18, sy - 40)] + arc2[::-1] + [(sx + 18, sy - 40), (sx + 18, sy - 30)],
           0.08, YELLOW)                                        # the grille
    for k in range(-2, 3):
        p.line([(sx, sy - 30), (sx + 10 * k, sy - 50)], 0.5, 1)
    p.rect(sx - 20, sy - 22, sx + 20, sy - 17, 0.0)
    p.rect(sx - 18, sy - 21, sx + 18, sy - 18, 0.7, GREEN + BR)  # the dial, faintly lit
    for kx in (sx - 14, sx, sx + 14):                           # knobs
        p.ellipse((kx - 3, sy - 11, kx + 3, sy - 5), 0.8, YELLOW)
    p.line([(sx - 26, sy - 32), (sx - 40, sy - 20)], 1.0, 1, WHITE)  # the tag's string
    p.poly([(sx - 48, sy - 20), (sx - 36, sy - 22), (sx - 34, sy - 14), (sx - 46, sy - 12)], 1.0, WHITE + BR)
    # the dust sheet, in folds on the boards to the right
    p.poly([(sx + 20, sy - 36), (sx + 40, sy - 20), (sx + 70, sy - 6), (sx + 96, sy + 6),
            (sx + 60, sy + 10), (sx + 24, sy + 4)], 0.7, WHITE)
    for k in range(4):
        p.line([(sx + 24 + 8 * k, sy - 28 + 6 * k), (sx + 34 + 14 * k, sy + 6)], 0.4)
    p.grain(4)
    return p


def brownsbay():
    p = Pic((0, 14), ink=YELLOW, seed=1987)
    PH = 112
    p.rect(0, 0, 255, PH - 1, 0.0)
    # the back wall, whitewashed, catching the firelight; the floor
    p.rect(0, 22, 255, 86, 0.02)
    p.rect(0, 86, 255, PH - 1, 0.0)
    # rafters, and nets hanging from them in loops
    for x in range(10, 256, 48):
        p.line([(x, 0), (x + 20, 22)], 0.25, 3)
    p.line([(0, 20), (255, 20)], 0.3, 2)
    for x0 in (100, 150, 196):
        for k in range(0, 40, 5):
            p.line([(x0 + k, 21), (x0 + 6 + k * 0.8, 40 + (k % 10))], 0.4, 1, WHITE)
        p.line([(x0, 30), (x0 + 40, 32)], 0.35, 1, WHITE)
    # the hearth, left: a turf fire, its glow on the wall and floor
    p.rect(8, 64, 60, 90, 0.18)
    p.glow(34, 80, 46, 0.55, YELLOW, squash=0.7)
    p.poly([(20, 88), (26, 74), (34, 68), (42, 74), (48, 88)], 1.0, YELLOW + BR)
    p.rect(14, 86, 54, 90, 0.4)
    # Janet, seated by the fire, the net across her lap, bent to the needle
    jx = 78
    p.poly([(jx - 16, 98), (jx - 12, 66), (jx, 58), (jx + 12, 66), (jx + 18, 98)], 0.45, YELLOW)
    p.ellipse((jx - 8, 42, jx + 8, 60), 0.75, YELLOW)            # her face, lit from the fire
    p.ellipse((jx - 8, 44, jx, 58), 0.9, YELLOW + BR)
    p.poly([(jx - 10, 50), (jx - 9, 40), (jx, 37), (jx + 9, 40), (jx + 6, 44), (jx - 6, 44), (jx - 8, 50)],
           0.7, WHITE)                                          # her cap
    p.line([(jx - 4, 51), (jx - 1, 52)], 0.15)
    p.line([(jx - 24, 92), (jx + 22, 80)], 0.6, 1, WHITE)       # the net in her hands
    for k in range(-20, 22, 6):
        p.line([(jx + k, 78), (jx + k + 4, 94)], 0.5, 1, WHITE)
    # Bessie at the table, right, her sleeves up, kneading
    bx = 186
    p.rect(150, 76, 230, 82, 0.4)                               # the table
    p.rect(156, 82, 160, 100, 0.25)
    p.rect(222, 82, 226, 100, 0.25)
    p.poly([(bx - 14, 78), (bx - 12, 56), (bx, 50), (bx + 12, 56), (bx + 14, 78)], 0.4, WHITE)
    p.ellipse((bx - 8, 32, bx + 8, 50), 0.8, YELLOW)
    p.poly([(bx - 9, 38), (bx - 8, 30), (bx, 28), (bx + 8, 30), (bx + 6, 34), (bx - 6, 34)], 0.5, WHITE)
    p.line([(bx - 4, 42), (bx - 1, 42)], 0.15)
    p.line([(bx + 2, 42), (bx + 5, 42)], 0.15)
    p.ellipse((bx - 14, 70, bx + 14, 78), 0.85, WHITE)          # the dough
    p.glow(212, 66, 26, 0.45, YELLOW)                           # a rush light on the table
    p.rect(211, 68, 213, 76, 0.9, WHITE)
    p.ellipse((210, 63, 214, 68), 1.0, YELLOW + BR)
    p.line([(bx - 12, 60), (bx - 8, 72)], 0.6, 3, YELLOW)       # her arms
    p.line([(bx + 12, 60), (bx + 8, 72)], 0.6, 3, YELLOW)
    # the door, far right, and the blue cloak on its peg beside it
    p.rect(238, 26, 255, 86, 0.04)
    p.poly([(224, 30), (230, 28), (236, 34), (238, 70), (220, 72)], 0.55, BLUE + BR)
    p.grain(4)
    return p


if __name__ == "__main__":
    for name, fn in (("wireless", wireless), ("attic", attic), ("brownsbay", brownsbay)):
        scr = fn().to_scr()
        open(os.path.join(HERE, name + ".scr"), "wb").write(scr)
        scr_preview(scr, os.path.join(HERE, name + ".png"))
        print(name + ".scr written")
