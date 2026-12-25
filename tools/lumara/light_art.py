"""Draws the art for Lumbral's two moves (the swallowed sun and its light) and for the Duskmoor
lighthouse and the letter in a bottle. Run by hand; the results are committed.
"""
import os

import numpy as np
from PIL import Image

from mapdata import ROOT

ANIMS = os.path.join(ROOT, "graphics/battle_anims/sprites")
MISC = os.path.join(ROOT, "graphics/object_events/pics/misc")
BACK = (152, 208, 160)


def save(px, pal, *where):
    pal = (pal + [(0, 0, 0)] * 16)[:16]
    im = Image.fromarray(px.astype(np.uint8), "P")
    im.putpalette([v for c in pal for v in c])
    im.save(os.path.join(*where), bits=4)


# ---- the swallowed sun: all three sprites share one palette
SUN = [BACK, (8, 8, 24), (24, 16, 48), (56, 32, 80), (112, 40, 40), (168, 72, 24), (216, 112, 24), (248, 160, 40),
       (255, 200, 72), (255, 224, 128), (255, 240, 184), (255, 255, 255)]


def polar(size):
    c = (size - 1) / 2
    y, x = np.mgrid[0:size, 0:size]
    return np.hypot(x - c, y - c), np.arctan2(y - c, x - c)


def corona(r, a, inner, reach, spikes, phase):
    """Palette index of a burning ring that starts at `inner`; the flames reach out in uneven spikes."""
    wave = .5 + .32 * np.cos(spikes * a + phase) + .18 * np.cos((spikes + 5) * a - 2 * phase)
    t = (r - inner) / (reach * (.35 + .65 * wave))
    return np.where(t < 1, np.clip(11 - np.floor(np.clip(t, 0, 1) * 7), 5, 11), 0)


def eclipse():
    r, a = polar(64)
    px = corona(r, a, 17, 14, 9, .6)
    px = np.where(r < 18, 3, px)
    px = np.where(r < 16.5, 2, px)
    px = np.where(r < 13, 1, px)
    glint = (r > 16) & (r < 20.5) & (np.abs(a + 2.2) < .32)     # the last bead of sunlight
    px = np.where(glint, 11, px)
    save(px, SUN, ANIMS, "eclipse.png")


def burst():
    r, a = polar(64)
    px = corona(r, a, 11, 21, 12, 0)
    px = np.where(r < 12, 11, px)
    save(px, SUN, ANIMS, "sunburst.png")


def mote():
    out = np.zeros((32, 16))
    r, a = polar(16)
    x, y = np.abs(r * np.cos(a)), np.abs(r * np.sin(a))
    for i, (core, arm) in enumerate(((2.2, 7.6), (1.3, 4.6))):
        px = np.where((np.minimum(x, y) < 1) & (np.maximum(x, y) < arm), 8, 0)
        px = np.where((x + y) < core * 2.2, 7, px)
        px = np.where((np.minimum(x, y) < 1) & (np.maximum(x, y) < arm * .6), 10, px)
        px = np.where(r < core, 11, px)
        out[i * 16:i * 16 + 16] = px
    save(out, SUN, ANIMS, "light_mote.png")


# ---- overworld: lighthouse (unlit, lit) and bottle, one palette
OW = [BACK, (24, 24, 40), (72, 72, 96), (120, 124, 148), (176, 180, 196), (224, 228, 232), (40, 56, 96), (64, 88, 136), (96, 128, 176),
      (120, 72, 48), (64, 40, 40), (248, 184, 56), (255, 232, 136), (255, 255, 255), (88, 168, 152), (168, 224, 200)]
INK, S1, S2, S3, S4, N1, N2, N3, WOOD, WOOD_D, GOLD, GLOW, WHITE, GLASS, GLASS_L = range(1, 16)


def shaded(tones, u):
    """Tone for a cylinder, u from -1 (left) to 1 (right): light from the left."""
    return tones[min(len(tones) - 1, int((u + 1) / 2 * len(tones)))]


def lighthouse(lit):
    px = np.zeros((64, 64), int)

    def row(y, half, tones):
        x0, x1 = int(round(32 - half)), int(round(31 + half))
        for x in range(x0, x1 + 1):
            px[y, x] = INK if x in (x0, x1) else shaded(tones, (x - 31.5) / half)
    stone, navy = [S4, S4, S4, S3, S3, S2], [N3, N3, N2, N2, N2, N1]
    for y in range(24, 60):                         # the tower widens towards the ground
        row(y, 8 + (y - 24) * 4 / 35, navy if (y - 24) // 7 % 2 else stone)
    for y in range(60, 64):                         # footing
        row(y, 15, [S3, S3, S2, S2, S1])
    px[60, 17:47] = INK
    px[63, 17:47] = INK
    for y in range(20, 24):                         # gallery
        row(y, 11, [S4, S3, S3, S2, S1])
    px[20, 21:43] = px[23, 21:43] = INK
    for x in range(21, 43, 3):                      # railing
        px[17:20, x] = S1
    px[17, 21:43] = S2
    lamp = [GLOW, WHITE, WHITE, WHITE, GLOW, GOLD] if lit else [N3, N2, N1, N1, N1, N1]
    for y in range(9, 20):
        row(y, 6, lamp)
    px[9:20, 29] = px[9:20, 34] = GOLD if lit else S1
    for y in range(2, 9):                           # roof
        row(y, 1.5 + (y - 2) * 1.1, [N3, N2, N2, N1])
    px[8, 23:41] = INK
    px[0:2, 31:33] = INK
    for y in range(50, 60):                         # door
        half = 4 if y > 51 else 3 if y == 51 else 2
        for x in range(32 - half - 1, 32 + half + 1):
            px[y, x] = INK if x in (32 - half - 1, 31 + half + 1) or y == 50 else WOOD if x % 3 else WOOD_D
    px[55, 34] = GOLD
    for y in (29, 42):                              # windows
        px[y:y + 5, 30:34] = INK
        px[y + 1:y + 4, 31:33] = GLOW if lit else N1
    if lit:                                         # two beams, thinning out as they go
        for x in range(64):
            d = abs(x - 31.5)
            if d > 8:
                h = 1 + d * .17
                for y in range(64):
                    e = abs(y - 13.5)
                    if e < h and px[y, x] == 0 and ((x + y) % 2 == 0 or d + e * 2 < 17):
                        px[y, x] = GLOW if e < h * .6 else GOLD
    save(px, OW, MISC, "lighthouse_%s.png" % ("lit" if lit else "dark"))


def bottle():
    rows = ["................", "................", "................", "................", "................",
            "..........KK....", ".........KwwK...", "........KgwK....", ".....KKKKggK....", "....KlGGGGK.....", "...KlGWWGGgK....",
            "...KGWWWWGgK....", "...KGGWWGGgK....", "....KgGGggK.....", ".....KKKKK......", "................"]
    key = {".": 0, "K": INK, "w": WOOD, "g": GLASS, "G": GLASS_L, "l": WHITE, "W": WHITE}
    save(np.array([[key[c] for c in r] for r in rows]), OW, MISC, "letter_bottle.png")


def tide_stone():
    """A standing stone, worn smooth, with a glowing spiral."""
    px = np.zeros((32, 16), int)
    for y in range(8, 31):
        half = min(6.5, 2.5 + (y - 8) * .9) + (1 if y > 27 else 0)
        for x in range(16):
            u = (x - 7.5) / half
            if abs(u) <= 1:
                px[y, x] = shaded([S4, S3, S3, S2, S1], u)
            if abs(x - 7.5) > half - 1 and abs(u) <= 1:
                px[y, x] = INK
    px[8, 6:10] = px[30, 1:15] = INK
    spiral = ["..ggg..", ".g...g.", "g..g..g", "g.g.g.g", "g.g..g.", ".g.....", "..gggg."]
    for j, row in enumerate(spiral):
        for i, c in enumerate(row):
            if c == "g":
                px[14 + j, 4 + i] = GLASS_L if j < 4 else GLASS
    for x in (4, 6, 8, 10):
        px[24, x] = px[26, x + 1 if x < 10 else 5] = S1
    save(px, OW, MISC, "tide_stone.png")


eclipse(), burst(), mote(), lighthouse(False), lighthouse(True), bottle(), tide_stone()
with open(os.path.join(ROOT, "graphics/object_events/palettes/lumara_light.pal"), "w", newline="") as f:
    f.write("\r\n".join(["JASC-PAL", "0100", "16"] + ["%d %d %d" % c for c in OW]) + "\r\n")
