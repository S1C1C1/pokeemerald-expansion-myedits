"""Shared helpers for reading and rendering Emerald-format map layouts.

Used by the Lumara map builder (build_maps.py) and for previewing maps as PNG images,
since there is no visual map editor in this environment.
"""
import json
import os
import re
import struct

from PIL import Image

import annex
import palettes

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

NUM_TILES_IN_PRIMARY = 512
NUM_METATILES_IN_PRIMARY = 512
NUM_PALS_IN_PRIMARY = 6


def _read(path):
    with open(os.path.join(ROOT, path), "rb") as f:
        return f.read()


def _tileset_dirs():
    """Map tileset symbol (gTileset_X) -> data directory, via the C tileset tables."""
    headers = open(os.path.join(ROOT, "src/data/tilesets/headers.h")).read()
    graphics = open(os.path.join(ROOT, "src/data/tilesets/graphics.h")).read()
    graphics += open(os.path.join(ROOT, "src/graphics.c")).read()
    tiles_paths = dict(re.findall(r'(gTilesetTiles_\w+)\[\] = INCGFX_U32\("([^"]+)/tiles\.png"', graphics))
    result = {}
    for name, body in re.findall(r"const struct Tileset (gTileset_\w+) =\s*\{(.*?)\};", headers, re.S):
        m = re.search(r"\.tiles = (gTilesetTiles_\w+)", body)
        if m and m.group(1) in tiles_paths:
            result[name] = tiles_paths[m.group(1)]
    return result


TILESET_DIRS = _tileset_dirs()


class Tileset:
    def __init__(self, symbol):
        self.symbol = symbol
        vanilla, _, look = symbol[len("gTileset_"):].partition("_")
        recoloured = look in palettes.LOOKS
        self.dir = TILESET_DIRS["gTileset_" + vanilla if recoloured else symbol]
        if symbol in annex.ANNEX:
            self.dir = annex.directory(symbol)
        img = Image.open(os.path.join(ROOT, self.dir, "tiles.png"))
        self.tiles_img = img
        self.tiles_per_row = img.size[0] // 8
        self.num_tiles = self.tiles_per_row * (img.size[1] // 8)
        data = _read(os.path.join(self.dir, "metatiles.bin"))
        self.metatiles = [struct.unpack_from("<8H", data, i * 16) for i in range(len(data) // 16)]
        attrs = _read(os.path.join(self.dir, "metatile_attributes.bin"))
        self.attributes = list(struct.unpack("<%dH" % (len(attrs) // 2), attrs))
        self.palettes = []
        for i in range(16):
            path = os.path.join(ROOT, self.dir, "palettes", "%02d.pal" % i)
            colors = []
            if os.path.exists(path):
                lines = open(path).read().split("\n")[3:19]
                colors = [tuple(int(v) for v in line.split()) for line in lines if line.strip()]
            self.palettes.append(colors + [(0, 0, 0)] * (16 - len(colors)))
        if recoloured:
            self.palettes = palettes.recolour(self.palettes, look, vanilla == "General")

    def tile(self, index):
        x = (index % self.tiles_per_row) * 8
        y = (index // self.tiles_per_row) * 8
        return self.tiles_img.crop((x, y, x + 8, y + 8))


class LayoutRenderer:
    def __init__(self, primary, secondary):
        self.primary = Tileset(primary)
        self.secondary = Tileset(secondary)
        self._cache = {}

    def metatile_entry(self, metatile_id):
        if metatile_id < NUM_METATILES_IN_PRIMARY:
            mts = self.primary.metatiles
            idx = metatile_id
        else:
            mts = self.secondary.metatiles
            idx = metatile_id - NUM_METATILES_IN_PRIMARY
        return mts[idx] if idx < len(mts) else None

    def behavior(self, metatile_id):
        if metatile_id < NUM_METATILES_IN_PRIMARY:
            attrs, idx = self.primary.attributes, metatile_id
        else:
            attrs, idx = self.secondary.attributes, metatile_id - NUM_METATILES_IN_PRIMARY
        return attrs[idx] & 0xFF if idx < len(attrs) else 0

    def _palette(self, num):
        ts = self.primary if num < NUM_PALS_IN_PRIMARY else self.secondary
        return ts.palettes[num]

    def _tile_image(self, entry):
        tile_index = entry & 0x3FF
        hflip = entry & 0x400
        vflip = entry & 0x800
        pal = self._palette((entry >> 12) & 0xF)
        if tile_index < NUM_TILES_IN_PRIMARY:
            ts, idx = self.primary, tile_index
        else:
            ts, idx = self.secondary, tile_index - NUM_TILES_IN_PRIMARY
        if idx >= ts.num_tiles:
            return None
        src = ts.tile(idx)
        out = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
        px = src.load()
        o = out.load()
        for y in range(8):
            for x in range(8):
                c = px[x, y] & 0xF
                if c:
                    o[x, y] = pal[c] + (255,)
        if hflip:
            out = out.transpose(Image.FLIP_LEFT_RIGHT)
        if vflip:
            out = out.transpose(Image.FLIP_TOP_BOTTOM)
        return out

    def metatile_image(self, metatile_id):
        if metatile_id in self._cache:
            return self._cache[metatile_id]
        img = Image.new("RGBA", (16, 16), self._palette(0)[0] + (255,))
        entry = self.metatile_entry(metatile_id)
        if entry:
            for layer in range(2):
                for i in range(4):
                    t = self._tile_image(entry[layer * 4 + i])
                    if t:
                        img.alpha_composite(t, ((i % 2) * 8, (i // 2) * 8))
        self._cache[metatile_id] = img
        return img

    def render(self, blocks, width, height, grid=False):
        img = Image.new("RGBA", (width * 16, height * 16))
        for y in range(height):
            for x in range(width):
                img.paste(self.metatile_image(blocks[y * width + x] & 0x3FF), (x * 16, y * 16))
        return img


def load_layout(layout_id):
    layouts = json.load(open(os.path.join(ROOT, "data/layouts/layouts.json")))["layouts"]
    for l in layouts:
        if l.get("id") == layout_id:
            data = _read(l["blockdata_filepath"])
            blocks = list(struct.unpack("<%dH" % (len(data) // 2), data))
            return l, blocks
    raise KeyError(layout_id)


def render_layout(layout_id, out_path):
    l, blocks = load_layout(layout_id)
    r = LayoutRenderer(l["primary_tileset"], l["secondary_tileset"])
    r.render(blocks, l["width"], l["height"]).save(out_path)


if __name__ == "__main__":
    import sys
    render_layout(sys.argv[1], sys.argv[2])
