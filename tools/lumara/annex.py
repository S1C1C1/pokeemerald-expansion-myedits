"""Adds buildings of other Hoenn cities to a Lumara island's tileset.

A map can only show one city's tiles, so the island gets its own copy of the vanilla tileset with the borrowed
buildings in the free tiles, behind the last vanilla metatile. Writes data/tilesets/secondary/<name>/ and
src/data/door_graphics_lumara.h. Everything the vanilla tileset has keeps its number.
"""
import os
import shutil
import struct

from PIL import Image

GRASS_TILES = (0x2002, 0x2003)
GRASS_COLOUR = "115 197 164"      # shines through at the foot of some buildings
# building -> (source layout, x, y, w, h) or rows of metatiles; doors as offsets
LILYCOVE_ROOF = [[0x2E8] + [0x2E9] * 7 + [0x2EA], [0x2F8] + [0x2F9] * 7 + [0x2FA]]      # belongs to the store, but its own city cuts it off
BUILDINGS = {
    "dept_store": ("LAYOUT_LILYCOVE_CITY", (23, 0, 9, 7), LILYCOVE_ROOF, {}, [(4, 8)]),
    "game_corner": ("LAYOUT_MAUVILLE_CITY", (5, 10, 7, 4), [], {10: 6}, [(3, 3)]),
    "museum": ("LAYOUT_SLATEPORT_CITY", (28, 22, 6, 6), [], {8: 12, 6: 6}, [(2, 4), (3, 4)]),
    "round_bush": ("LAYOUT_SLATEPORT_CITY", (27, 25, 1, 1), [], {}, []),
}
# island tileset -> buildings, metatile whose picture replaces the ground behind them (None: plain grass), tiles a tileset animation writes to
ANNEX = {"gTileset_Rustboro_Lumen": (("dept_store", "game_corner"), 0x2BB, [range(128, 160), range(448, 452)]),
         "gTileset_Rustboro_Stone": (("museum", "round_bush"), None, [range(128, 160), range(448, 452)])}
NUM_TILES = 496         # the last ones are kept free for opening doors
DOORS = [(symbol, *door) for symbol in ("Rustboro_Lumen", "Rustboro_Stone") for door in (
    ("METATILE_Rustboro_Door_Tan", "NORMAL", "RustboroTan"), ("METATILE_Rustboro_Door_Gray", "NORMAL", "RustboroGray"))] + [
         ("Rustboro_Lumen", ("dept_store", 4, 8), "SLIDING", "LilycoveDeptStore")]
WORDS = {}              # building -> rows of map words


def directory(symbol):
    return "data/tilesets/secondary/" + symbol[len("gTileset_"):].lower()


def words(name):
    if not WORDS:
        build()
    return WORDS[name]


def build():
    from mapdata import ROOT, TILESET_DIRS, LayoutRenderer, Tileset, load_layout
    for symbol, (names, ground, animated) in ANNEX.items():
        vanilla = "_".join(symbol.split("_")[:2])
        base, out = Tileset(vanilla), os.path.join(ROOT, directory(symbol))
        metatiles, attributes = list(base.metatiles), list(base.attributes)
        first = len(metatiles)
        taken = {(e & 0x3FF) - 512 for m in metatiles for e in m} | {t for r in animated for t in r} | {0}
        free = [t for t in range(NUM_TILES) if t not in taken]
        sheet, known, numbers = base.tiles_img.copy(), {}, {}
        behind = metatiles[ground - 512] if ground else GRASS_TILES + GRASS_TILES[::-1] + (0,) * 4
        behind = behind[:4] if any(e & 0x3FF for e in behind[:4]) else behind[4:]
        paving = ground and max(LayoutRenderer("gTileset_General", vanilla).metatile_image(ground).convert("RGB").getcolors())[1]
        shutil.copytree(os.path.join(ROOT, TILESET_DIRS[vanilla], "palettes"), os.path.join(out, "palettes"), dirs_exist_ok=True)

        for name in names:
            layout, (x0, y0, w, h), roof, pals, _ = BUILDINGS[name]
            l, blocks = load_layout(layout)
            r = LayoutRenderer(l["primary_tileset"], l["secondary_tileset"])
            for a, b in pals.items():
                rows = open(os.path.join(ROOT, r.secondary.dir, "palettes/%02d.pal" % a), newline="").read()
                open(os.path.join(out, "palettes/%02d.pal" % b), "w", newline="").write(rows.replace(GRASS_COLOUR, "%d %d %d" % paving) if ground else rows)

            def tile(e):
                if e & 0x3FF < 512:
                    return e
                im = r.secondary.tile((e & 0x3FF) - 512)
                key = im.tobytes()
                if key not in known:
                    known[key] = 512 + (free.pop(0) if any(key) else 0)
                    if any(key):
                        t = known[key] - 512
                        sheet.paste(im, (t % base.tiles_per_row * 8, t // base.tiles_per_row * 8))
                    else:
                        known[key] = 0
                pal = e >> 12
                assert pal < 6 or pal in pals, (name, pal)
                return known[key] | e & 0xC00 | pals.get(pal, pal) << 12

            def metatile(m):
                if m < 512:
                    return m
                if (name, m) not in numbers:
                    entry = r.metatile_entry(m)
                    metatiles.append(tuple(behind[i] if i < 4 and (e in GRASS_TILES or not ground) else tile(e) for i, e in enumerate(entry)))
                    attributes.append(r.secondary.attributes[m - 512])
                    numbers[name, m] = 511 + len(metatiles)
                return numbers[name, m]
            source = [[1 << 10 | m for m in row] for row in roof] + [[blocks[(y0 + y) * l["width"] + x0 + x] for x in range(w)] for y in range(h)]
            WORDS[name] = [[v & 0xFC00 | metatile(v & 0x3FF) for v in row] for row in source]
        assert len(metatiles) <= 512
        sheet.save(os.path.join(out, "tiles.png"))
        open(os.path.join(out, "metatiles.bin"), "wb").write(b"".join(struct.pack("<8H", *m) for m in metatiles))
        open(os.path.join(out, "metatile_attributes.bin"), "wb").write(struct.pack("<%dH" % len(attributes), *attributes))
        print("%s: %d new metatiles, %d tiles left" % (symbol, len(metatiles) - first, len(free)))
    entries = []
    for tileset, door, sound, art in DOORS:
        if isinstance(door, tuple):
            door = "0x%03X" % (WORDS[door[0]][door[2]][door[1]] & 0x3FF)
        entries.append("    {\n        .metatileNum = %s,\n        .tileset = &gTileset_%s,\n        .sound = DOOR_SOUND_%s,\n        .size = DOOR_SIZE_1x2,\n"
                       "        .tiles = sDoorAnimTiles_%s,\n        .palettes = sDoorAnimPalettes_%s\n    },\n" % (door, tileset, sound, art, art))
    open(os.path.join(ROOT, "src/data/door_graphics_lumara.h"), "w").write(
        "// Generated by tools/lumara/annex.py: doors of the tilesets that only Lumara has\n" + "".join(entries))


def declarations(symbol, body):
    """The tileset's own tiles and metatiles in place of the vanilla ones"""
    import re
    name, d = symbol[len("gTileset_"):], directory(symbol)
    o = ('static const u32 sTilesetTiles_%s[] = INCGFX_U32("%s/tiles.png", ".4bpp.fastSmol");\n' % (name, d)
         + 'static const u16 sMetatiles_%s[] = INCBIN_U16("%s/metatiles.bin");\n' % (name, d)
         + 'static const u16 sMetatileAttributes_%s[] = INCBIN_U16("%s/metatile_attributes.bin");\n' % (name, d))
    for kind in ("TilesetTiles", "Metatiles", "MetatileAttributes"):
        body, n = re.subn(r"\bg%s_\w+" % kind, "s%s_%s" % (kind, name), body)
        assert n == 1
    return o, body
