"""Example-based autotiler for maps that use the Emerald gTileset_General primary tileset.

Every cell of the existing Hoenn outdoor maps is labelled with a terrain class
(water, sand, grass, tall grass, tree, rock, other). For each primary metatile we then
remember which neighbourhood patterns it appears in. A new map is painted as a grid of
terrain classes, and each cell gets the metatile that Hoenn's own maps use for the same
pattern, so shorelines, tree borders and sand/grass edges come out right without having
to hand-pick hundreds of edge tiles.
"""
import collections
import json
import os
import pickle
import struct

from mapdata import ROOT, LayoutRenderer, NUM_METATILES_IN_PRIMARY, TILESET_DIRS

WATER, SAND, GRASS, TALL, TREE, ROCK, OTHER = "W", "S", "G", "T", "F", "R", "X"

WATER_BEHAVIORS = {0x10, 0x12, 0x15}   # pond, deep, ocean
TALL_GRASS = 0x02
SAND_BEHAVIORS = {0x06, 0x21}          # deep sand, sand

CACHE = os.path.join(os.path.dirname(__file__), ".autotile_cache.pkl")

_renderers = {}


def renderer(primary, secondary):
    key = (primary, secondary)
    if key not in _renderers:
        _renderers[key] = LayoutRenderer(primary, secondary)
    return _renderers[key]


def _avg_color(img):
    px = [p for p in img.getdata() if p[3]]
    n = len(px) or 1
    return tuple(sum(p[i] for p in px) / n for i in range(3))


_class_cache = {}


def classify(r, metatile_id, collision):
    key = (r.secondary.symbol if metatile_id >= NUM_METATILES_IN_PRIMARY else "", metatile_id, collision)
    if key in _class_cache:
        return _class_cache[key]
    beh = r.behavior(metatile_id)
    red, green, blue = _avg_color(r.metatile_image(metatile_id))
    if beh in WATER_BEHAVIORS:
        c = WATER
    elif beh == TALL_GRASS:
        c = TALL
    elif collision:
        if green > red + 8 and green > blue:
            c = TREE
        elif red > blue + 20 and abs(red - green) < 60:
            c = ROCK
        else:
            c = OTHER
    elif beh in SAND_BEHAVIORS or (red > blue + 40 and red >= green - 5 and green > blue + 20):
        c = SAND
    elif green > red + 8 and green > blue:
        c = GRASS
    else:
        c = OTHER
    _class_cache[key] = c
    return c


LUMARA_LAYOUTS = {"SeabrightTown", "CoralportCity", "MossgroveTown", "EmberfallTown", "DriftwoodCity", "StonehavenTown",
                  "DuskmoorTown", "LumenCity", "SkyreachTown", "BlossomIsle", "TidepoolCay", "HollowRock", "WreckReef",
                  "StarfallIsle"} | {"Route%d" % n for n in range(201, 211)}


def _general_layouts():
    layouts = json.load(open(os.path.join(ROOT, "data/layouts/layouts.json")))["layouts"]
    for l in layouts:
        if l["name"].split("_")[0] in LUMARA_LAYOUTS:
            continue               # never learn from our own output
        if l.get("primary_tileset") == "gTileset_General" and l.get("secondary_tileset", "0") in TILESET_DIRS:
            yield l


OFFSETS8 = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]


def build_model():
    """Return (sig8, sig4, fill, defaults) learned from every General-tileset layout."""
    sig8 = collections.defaultdict(collections.Counter)
    sig4 = collections.defaultdict(collections.Counter)
    fill = collections.defaultdict(collections.Counter)
    blockinfo = collections.defaultdict(collections.Counter)  # metatile -> Counter of (collision, elevation)
    for l in _general_layouts():
        w, h = l["width"], l["height"]
        data = open(os.path.join(ROOT, l["blockdata_filepath"]), "rb").read()
        blocks = struct.unpack("<%dH" % (len(data) // 2), data)
        r = renderer(l["primary_tileset"], l["secondary_tileset"])
        cls = [classify(r, b & 0x3FF, (b >> 10) & 3) for b in blocks]
        for y in range(h):
            for x in range(w):
                b = blocks[y * w + x]
                mid = b & 0x3FF
                blockinfo[mid][(b >> 10) & 3, b >> 12] += 1
                if mid >= NUM_METATILES_IN_PRIMARY or x == 0 or y == 0 or x == w - 1 or y == h - 1:
                    continue
                c = cls[y * w + x]
                if c == OTHER:
                    continue
                n8 = tuple(cls[(y + dy) * w + x + dx] for dx, dy in OFFSETS8)
                if OTHER in n8:
                    continue
                parity = (x % 2, y % 2)
                sig8[(c, n8, parity if c == TREE else None)][mid] += 1
                sig4[(c, (n8[1], n8[3], n8[4], n8[6]), parity if c == TREE else None)][mid] += 1
                if all(n == c for n in n8):
                    fill[(c, parity if c == TREE else None)][mid] += 1
    defaults = {mid: cnt.most_common(1)[0][0] for mid, cnt in blockinfo.items()}
    return dict(sig8), dict(sig4), dict(fill), defaults


def load_model():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, "rb"))
    model = build_model()
    pickle.dump(model, open(CACHE, "wb"))
    return model


# Metatiles the classifier files under a terrain class but that look wrong when used as
# terrain (e.g. 0x148 is a fence post that sits among trees in a few maps, 0x004 is flowers).
BANNED = {0x148, 0x004}


class AutoTiler:
    def __init__(self, preferred_fill=None):
        self.sig8, self.sig4, self.fill, self.defaults = load_model()
        self.preferred_fill = preferred_fill or {}

    def block_word(self, mid):
        collision, elevation = self.defaults.get(mid, (0, 3))
        return mid | (collision << 10) | (elevation << 12)

    def pick(self, grid, x, y):
        h, w = len(grid), len(grid[0])

        def at(xx, yy):
            xx = min(max(xx, 0), w - 1)
            yy = min(max(yy, 0), h - 1)
            return grid[yy][xx]

        c = grid[y][x]
        parity = (x % 2, y % 2) if c == TREE else None
        n8 = tuple(at(x + dx, y + dy) for dx, dy in OFFSETS8)
        if all(n == c for n in n8) and (c, parity) in self.preferred_fill:
            return self.preferred_fill[(c, parity)]
        for table, key in ((self.sig8, (c, n8, parity)),
                           (self.sig4, (c, (n8[1], n8[3], n8[4], n8[6]), parity))):
            if key in table:
                for mid, _ in table[key].most_common():
                    if mid not in BANNED:
                        return mid
        if (c, parity) in self.fill:
            return self.fill[(c, parity)].most_common(1)[0][0]
        return None

    def tile(self, grid):
        """grid: list of strings/lists of terrain class letters. Returns list of metatile ids (None = no match)."""
        out = []
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                out.append(self.pick(grid, x, y))
        return out
