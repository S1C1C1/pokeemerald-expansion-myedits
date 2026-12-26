"""Draws the Lumara region map (Town Map, Fly map, PokéNav, Pokédex area map), the PokéNav's
zoomed-in town diagrams and the trainer card badges. Called by build_maps.py."""
import math
import os
import random

from PIL import Image

from autotile import SAND, TREE, WATER
from mapdata import ROOT

GRID_W, GRID_H = 28, 15     # cells of the region map the cursor can reach
OFF_X, OFF_Y = 1, 2         # where that grid starts on the screen, in tiles
SEA = ((165, 181, 255), (156, 214, 255))

# map section -> cell. Towns sit north of their route, as in the maps themselves.
POSITIONS = {
    "MAPSEC_SEABRIGHT_TOWN": (3, 12), "MAPSEC_ROUTE_201": (3, 11), "MAPSEC_ROUTE_202": (3, 10), "MAPSEC_CORALPORT_CITY": (4, 10),
    "MAPSEC_MOSSGROVE_TOWN": (8, 6), "MAPSEC_ROUTE_203": (8, 7),
    "MAPSEC_EMBERFALL_TOWN": (3, 2), "MAPSEC_ROUTE_204": (3, 3),
    "MAPSEC_DRIFTWOOD_CITY": (11, 11), "MAPSEC_ROUTE_205": (11, 12),
    "MAPSEC_STONEHAVEN_TOWN": (13, 3), "MAPSEC_ROUTE_206": (13, 4),
    "MAPSEC_DUSKMOOR_TOWN": (16, 8), "MAPSEC_ROUTE_207": (16, 9),
    "MAPSEC_LUMEN_CITY": (21, 11), "MAPSEC_ROUTE_208": (21, 12),
    "MAPSEC_SKYREACH_TOWN": (20, 2), "MAPSEC_ROUTE_209": (20, 3),
    "MAPSEC_LUMARA_LEAGUE": (25, 6), "MAPSEC_ROUTE_210": (25, 7),
    "MAPSEC_BLOSSOM_ISLE": (8, 9), "MAPSEC_HOLLOW_ROCK": (13, 6), "MAPSEC_TIDEPOOL_CAY": (11, 14),
    "MAPSEC_WRECK_REEF": (16, 12), "MAPSEC_STARFALL_ISLE": (20, 6), "MAPSEC_SAFARI_ISLE": (26, 2),
}
OUTER = ("MAPSEC_BLOSSOM_ISLE", "MAPSEC_HOLLOW_ROCK", "MAPSEC_TIDEPOOL_CAY", "MAPSEC_WRECK_REEF", "MAPSEC_STARFALL_ISLE")   # no road, no town
GREEN = ((24, 132, 8), (57, 173, 8), (82, 206, 8), (115, 231, 33))
# centre (in cells), radii (in cells), colours from shore to peak
ISLES = [
    ((3.9, 11.3), (2.3, 2.6), GREEN),
    ((8.5, 7.0), (2.1, 2.3), ((16, 99, 24), (24, 132, 8), (57, 173, 8), (82, 206, 8))),
    ((3.5, 3.0), (2.2, 2.3), ((90, 82, 82), (132, 115, 107), (165, 99, 74), (222, 74, 33))),
    ((11.5, 12.0), (2.3, 1.8), ((231, 214, 148), (247, 239, 189), (115, 231, 33), (57, 173, 8))),
    ((13.5, 4.0), (2.3, 2.1), ((99, 82, 57), (148, 123, 82), (189, 165, 115), (222, 206, 165))),
    ((16.5, 9.0), (2.0, 2.2), ((49, 66, 74), (57, 99, 82), (82, 123, 99), (107, 140, 123))),
    ((21.5, 12.0), (2.4, 2.0), GREEN),
    ((20.5, 3.0), (2.4, 2.2), ((57, 132, 74), (107, 165, 107), (181, 206, 189), (247, 247, 255))),
    ((25.9, 2.5), (1.75, 1.75), ((148, 107, 41), (206, 173, 74), (239, 214, 107), (247, 239, 140))),
    ((25.5, 7.0), (1.7, 2.1), ((99, 82, 57), (189, 165, 115), (82, 206, 8), (247, 239, 140))),
]
FERRY = [(4.6, 11.4), (8.5, 11.4), (8.5, 8.6), (8.5, 5), (3.5, 5), (3.5, 5), (11.5, 5), (11.5, 13.6), (13.5, 13.6), (13.5, 6),
         (16.5, 6), (16.5, 13.6), (21.5, 13.6), (23.5, 13.6), (23.5, 5), (20.5, 5), (25.5, 5), (25.5, 9.2)]
ROUTE, ROUTE_EDGE = (247, 214, 82), (231, 165, 0)
TOWN = ["  kkkk  ", " kwwwwk ", "kwrrrrwk", "kwrorrwk", "kwrrrrwk", "kwrrrrwk", " kwwwwk ", "  kkkk  "]
TOWN_COLOURS = {"k": (99, 99, 99), "w": (255, 255, 255), "r": (255, 57, 16), "o": (255, 173, 16)}


def noise(seed, cell):
    rnd = random.Random(seed)
    g = [[rnd.uniform(-1, 1) for _ in range(64)] for _ in range(64)]

    def at(x, y):
        x, y = x / cell, y / cell
        i, j = int(x), int(y)
        u, v = x - i, y - j
        u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
        return (g[j][i] * (1 - u) + g[j][i + 1] * u) * (1 - v) + (g[j + 1][i] * (1 - u) + g[j + 1][i + 1] * u) * v
    return at


def draw():
    img = Image.new("RGB", (240, 160))
    px = img.load()
    for y in range(160):
        for x in range(240):
            px[x, y] = SEA[y % 2]
    for (x0, y0), (x1, y1) in zip(FERRY, FERRY[1:]):        # dotted ferry line, under the islands
        x0, y0, x1, y1 = (int((v + o) * 8) for v, o in ((x0, OFF_X), (y0, OFF_Y), (x1, OFF_X), (y1, OFF_Y)))
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n):
            x, y = x0 + (x1 - x0) * i // n, y0 + (y1 - y0) * i // n
            if (x + y) % 8 < 4:
                px[x, y] = (82, 148, 214)
    big, small = noise(5, 11), noise(9, 4)
    land = {}
    for y in range(160):
        for x in range(240):
            for (cx, cy), (rx, ry), colours in ISLES:
                d = math.hypot(((x + .5) / 8 - OFF_X - cx) / rx, ((y + .5) / 8 - OFF_Y - cy) / ry)
                f = 1 - d + .22 * big(x, y) + .10 * small(x, y)
                if f > .12:
                    land[x, y] = px[x, y] = colours[0 if f < .28 else 1 if f < .5 else 2 if f < .72 else 3]
    for sec in OUTER:                                       # a speck of land each
        cx, cy = ((v + o) * 8 for v, o in zip(POSITIONS[sec], (OFF_X, OFF_Y)))
        for (x0, x1), y in (((2, 6), 1), ((1, 7), 2), ((1, 7), 3), ((1, 7), 4), ((2, 6), 5)):
            for x in range(x0, x1):
                px[cx + x, cy + y] = (231, 214, 148) if y in (1, 5) or x in (x0, x1 - 1) else GREEN[2]
    for sec, (cx, cy) in POSITIONS.items():
        if sec in OUTER or sec == "MAPSEC_SAFARI_ISLE":
            continue
        left, top = (cx + OFF_X) * 8, (cy + OFF_Y) * 8
        for j in range(8):
            for i in range(8):
                if "ROUTE" in sec:
                    side = i in (0, 7) if sec != "MAPSEC_ROUTE_202" else (i == 0 or j == 0)
                    px[left + i, top + j] = ROUTE_EDGE if side else ROUTE
                elif TOWN[j][i] != " ":
                    px[left + i, top + j] = TOWN_COLOURS[TOWN[j][i]]
    return img


def tile_up(img):
    """-> (tiles image with palette indices from 112, palette, 30x20 grid of tile numbers)"""
    palette, tiles, grid = [(255, 0, 255)], {}, []
    for ty in range(20):
        for tx in range(30):
            t = []
            for c in img.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8)).getdata():
                if c not in palette:
                    palette.append(c)
                t.append(palette.index(c) + 112)
            grid.append(tiles.setdefault(tuple(t), len(tiles)))
    assert len(palette) <= 48 and len(tiles) <= 256, (len(palette), len(tiles))
    rows = (len(tiles) + 15) // 16
    sheet = Image.new("P", (128, rows * 8), 112 + palette.index(SEA[0]))
    sheet.putpalette([0] * 336 + [v for c in palette for v in c] + [0] * (768 - 336 - 3 * len(palette)))
    for t, n in tiles.items():
        im = Image.new("P", (8, 8))
        im.putdata(t)
        sheet.paste(im, (n % 16 * 8, n // 16 * 8))
    return sheet, palette, grid


def write_region_map():
    sheet, palette, grid = tile_up(draw())
    sea = grid[-1]
    pal = "JASC-PAL\n0100\n48\n" + "".join("%d %d %d\n" % c for c in palette + [(0, 0, 0)] * (48 - len(palette)))
    at = lambda x, y: grid[y * 30 + x] if x < 30 and y < 20 else sea
    nav = bytes(at(x, y) for y in range(64) for x in range(64))
    dex = b"".join(at(x, y).to_bytes(2, "little") for y in range(32) for x in range(32))
    for base, tilemap in (("graphics/pokenav/region_map/map_lumara", nav), ("graphics/pokedex/region_map_lumara", dex)):
        p = os.path.join(ROOT, base)
        sheet.save(p + ".png")
        open(p + ".pal", "w", newline="\r\n").write(pal)
        open(p + ".bin", "wb").write(tilemap)
    cells = {c: s for s, c in POSITIONS.items()}
    assert len(cells) == len(POSITIONS)
    with open(os.path.join(ROOT, "src/data/region_map/region_map_layout_lumara.h"), "w") as f:
        f.write("// Generated by tools/lumara/lumara_region_map.py\n"
                "static const mapsec_u8_t sRegionMapSections_Lumara[MAP_HEIGHT][MAP_WIDTH] = {\n")
        for y in range(GRID_H):
            f.write("    {%s},\n" % ", ".join(cells.get((x, y), "MAPSEC_NONE") for x in range(GRID_W)))
        f.write("};\n")


def write_city_maps(towns):
    """towns: name -> (OutdoorMap, {(x, y): tile} for its buildings). 10x10 diagrams for the zoomed PokéNav map."""
    for name, (m, buildings) in towns.items():
        cells = []
        for cy in range(10):
            for cx in range(10):
                x0, x1, y0, y1 = cx * m.width // 10, (cx + 1) * m.width // 10, cy * m.height // 10, (cy + 1) * m.height // 10
                kinds = [m.grid[y][x] for y in range(y0, y1) for x in range(x0, x1)]
                edge = cx in (0, 9) or cy in (0, 9)
                n = len(kinds)
                tile = 0x18 if kinds.count(WATER) * 2 > n else 7 if kinds.count(TREE) * 2 >= n else 1
                if edge and tile == 1 and not kinds.count(SAND):
                    tile = 7
                cells.append(tile)
        for (x, y), tile in buildings.items():
            cells[y * 10 // m.height * 10 + x * 10 // m.width] = tile
        with open(os.path.join(ROOT, "graphics/pokenav/region_map/city_maps/%s_0.bin" % name), "wb") as f:
            f.write(b"".join((0x3000 | t).to_bytes(2, "little") for t in cells))


# --------------------------------------------------------------------------- badges
BADGE_COLOURS = {   # palette of the badge sheet; index 0 is transparent
    ".": 0, "K": 1, "W": 2, "y": 3, "Y": 4, "g": 5, "G": 6, "r": 7, "R": 8, "b": 9, "B": 10, "t": 11, "T": 12, "p": 13, "P": 14, "s": 15}
BADGE_PALETTE = [(136, 96, 112), (0, 0, 0), (255, 255, 255), (255, 231, 90), (222, 156, 24), (132, 231, 90), (33, 148, 57),
                 (255, 140, 66), (214, 49, 24), (140, 206, 255), (49, 115, 214), (214, 189, 148), (148, 115, 82),
                 (189, 148, 239), (107, 66, 173), (198, 206, 222)]
BADGES = [
    # Spark: a lightning bolt
    """
................
.......KKKKKK...
......KWyyyYK...
......KyyyYK....
.....KWyyYK.....
.....KyyyK......
....KWyyYKKKK...
....KyyyyyyYK...
....KKKKyyYK....
.......KyYK.....
......KWyK......
......KyYK......
.....KyYK.......
.....KYK........
.....KK.........
................""",
    # Bloom: a six-petalled flower
    """
................
......KKKK......
.....KWggGK.....
..KKKKgggGKKKK..
.KWggGKggKWggGK.
.KgggGGKKgggGGK.
.KgggGKyyKgggGK.
..KKKKyWyYKKKK..
..KKKKyyyYKKKK..
.KWggGKYYKWggGK.
.KgggGgKKgggGGK.
.KggGGKggKggGGK.
..KKKKWggGKKKK..
.....KgggGK.....
......KKKK......
................""",
    # Ember: a flame
    """
.......KK.......
......KrK.......
......KrrK......
.....KrrrK.KK...
..KK.KrrRKKrK...
..KrKrrrRrKrRK..
..KrrrrRrrrrRK..
.KrrrrRyrRrrRRK.
.KrrRryyrrrrRRK.
.KrrryyyyrryRRK.
.KrryyWyyyyyRRK.
.KRryyWWyyyrRRK.
..KRryWWWyyRRK..
...KRRyyyrRRK...
....KKRRRRKK....
......KKKK......""",
    # Tide: a curling wave
    """
................
.....KKKKKK.....
...KKWWbbbbKK...
..KWWbbbbbbbbK..
..KWbbbBBBBbbbK.
.KWbbbBKKKKBbbK.
.KbbbBK...KWbBK.
.KbbbK....KbBK..
.KbbbK.....KK...
.KbbbBK.......K.
.KbbbbBKK...KKBK
.KBbbbbbBKKKBbBK
..KBbbbWWbbbbBK.
...KBBbbbbbBBK..
....KKBBBBBKK...
......KKKKK.....""",
    # Cairn: three stacked stones
    """
................
......KKKK......
.....KWttTK.....
.....KttTTK.....
......KKKK......
....KKttttKK....
...KWttttttTK...
...KttttttTTK...
...KTttttTTTK...
....KKKKKKKK....
..KKttttttttKK..
.KWttttttttttTK.
.KtttttttttTTTK.
.KTttttttTTTTTK.
..KKKKKKKKKKKK..
................""",
    # Shade: a wisp with two eyes
    """
.....KKKKKK.....
...KKpppppPKK...
..KWpppppppPPK..
..KppppppppPPK..
.KWpppppppppPPK.
.KppKKppppKKPPK.
.KppKWKppKWKPPK.
.KppKKKppKKKPPK.
.KppppppppppPPK.
.KpppppppppPPPK.
.KppppKKKKpPPPK.
.KpppppppppPPPK.
.KppPpppPppPPPK.
.KpPKPppKPpPKPK.
.KPK.KPPK.KPK.K.
..K...KK...K....""",
    # Prism: a faceted crystal splitting light
    """
.......KK.......
......KWsK......
......KWsK......
.....KWWssK.....
.....KWbsPK.....
....KWWbpsPK....
....KWbbppPK....
...KWWbbppsPK...
...KWbbyrppPK...
..KWWbgyrrpsPK..
..KWbggyyrrpPK..
.KWWbggyyrrpsPK.
.KWbgggyyrrrpPK.
.KssssssssssssK.
..KKKKKKKKKKKK..
................""",
    # Scale: a dragon's scale
    """
................
..KKKKKKKKKKKK..
.KWbbbbbbbbbBBK.
.KbWbbbKKbbbBBK.
.KbbKKKyyKKKBBK.
.KbKWyyyyyyYKBK.
.KbKyyyyyyyYKBK.
.KbKyyKKKKyYKBK.
.KbbKyyBBYYKBBK.
..KbKyyyYYYKBK..
..KbbKyyYYKBBK..
...KbbKyYKBBK...
....KbbKKBBK....
.....KKbBKK.....
.......KK.......
................""",
]


def write_badges():
    sheet = Image.new("P", (128, 16))
    sheet.putpalette([v for c in BADGE_PALETTE for v in c])
    for n, art in enumerate(BADGES):
        rows = art.split()
        assert len(rows) == 16 and all(len(r) == 16 for r in rows), (n, [len(r) for r in rows])
        for y, row in enumerate(rows):
            for x, c in enumerate(row):
                sheet.putpixel((n * 16 + x, y), BADGE_COLOURS[c])
    d = os.path.join(ROOT, "graphics/trainer_card/lumara")
    os.makedirs(d, exist_ok=True)
    sheet.save(os.path.join(d, "badges.png"), bits=4)


# --------------------------------------------------------------------------- PokéNav labels
GLYPHS = {
    "L": "1... 1... 1... 1... 1... 1... 1... 1... 1111", "U": "1..1 1..1 1..1 1..1 1..1 1..1 1..1 1..1 .11.",
    "M": "1...1 1...1 11.11 11.11 1.1.1 1.1.1 1.1.1 1...1 1...1", "A": ".11. 1..1 1..1 1..1 1..1 1111 1..1 1..1 1..1",
    "R": "111. 1..1 1..1 1..1 111. 1..1 1..1 1..1 1..1", "P": "111. 1..1 1..1 1..1 1..1 111. 1... 1... 1...", " ": ".. " * 9}


def label(text, spacing):
    """-> {(x, y): palette index} of white text with the PokéNav's grey shadow"""
    out, x = {}, 0
    for ch in text:
        rows = GLYPHS[ch].split()
        for y, row in enumerate(rows):
            for i, c in enumerate(row):
                if c == "1":
                    out[x + i, y] = 1
                    for dx, dy in ((1, 0), (0, 1), (1, 1)):
                        out.setdefault((x + i + dx, y + dy), 2)
        x += len(rows[0]) + spacing
    return out


def write_nav_labels():
    d = os.path.join(ROOT, "graphics/pokenav")
    header = Image.open(os.path.join(d, "left_headers/hoenn_map.png"))
    for y in range(7, 17):
        for x in range(3, 56):
            header.putpixel((x, y), 8)
    for (x, y), c in label("LUMARA MAP", 1).items():
        header.putpixel((4 + x, 7 + y), c)
    header.save(os.path.join(d, "left_headers/lumara_map.png"), bits=4)

    option = Image.open(os.path.join(d, "options/hoenn_map.png"))      # four 32x16 pieces, left to right
    for x in range(15, 128):
        for y in range(4, 14):
            option.putpixel((x % 32, x // 32 * 16 + y), 4)
    for (x, y), c in label("LUMARA MAP", 2).items():
        x += 16
        option.putpixel((x % 32, x // 32 * 16 + 4 + y), c)
    option.save(os.path.join(d, "options/lumara_map.png"), bits=4)
