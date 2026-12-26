"""Builds the Lumara region's maps.

Outdoor maps are painted as a grid of terrain classes (see autotile.py) plus building
"stamps" cut from existing Hoenn maps that use the same tilesets. The autotiler picks the
edge tiles. Running this script (re)writes, for every Lumara map:

  data/layouts/<Name>/map.bin, border.bin and its entry in data/layouts/layouts.json
  data/maps/<Name>/map.json  (scripts.inc is created once and never overwritten)
  the gMapGroup_Lumara entry in data/maps/map_groups.json
  the scripts include in data/event_scripts.s

and saves PNG previews to the directory given with --preview.

Usage: python3 tools/lumara/build_maps.py [--preview DIR]
"""
import json
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(__file__))

from autotile import AutoTiler, WATER, SAND, GRASS, TALL, TREE  # noqa: E402
from mapdata import ROOT, LayoutRenderer, load_layout  # noqa: E402
import annex  # noqa: E402
import seas  # noqa: E402

PRIMARY = "gTileset_General"
SECONDARY = "gTileset_Petalburg"
GROUPS = ("gMapGroup_Lumara", "gMapGroup_Lumara2")       # a warp cannot name map 127 of a group or any after it, so new maps go into the second one
REGION = "REGION_HOENN"  # map.json region field (only used by mapjson's version filter)

# name: (source layout, x, y, w, h, [door offsets])
STAMPS = {
    "big_house": ("LAYOUT_LITTLEROOT_TOWN", 2, 4, 5, 5, [(3, 4)]),
    "lab": ("LAYOUT_LITTLEROOT_TOWN", 3, 12, 7, 5, [(4, 4)]),
    "red_house": ("LAYOUT_PETALBURG_CITY", 9, 16, 4, 4, [(1, 3)]),
    "small_house": ("LAYOUT_OLDALE_TOWN", 4, 4, 4, 4, [(1, 3)]),
    "pokemon_center": ("LAYOUT_PETALBURG_CITY", 19, 13, 4, 4, [(1, 3)]),
    "mart": ("LAYOUT_SLATEPORT_CITY", 12, 23, 4, 4, [(1, 3)]),
    "gym": ("LAYOUT_PETALBURG_CITY", 12, 4, 6, 5, [(3, 4)]),
    "lavaridge_house": ("LAYOUT_LAVARIDGE_TOWN", 11, 12, 4, 4, [(1, 3)]),
    "dewford_house": ("LAYOUT_DEWFORD_TOWN", 16, 11, 4, 4, [(1, 3)]),
    "rustboro_house": ("LAYOUT_RUSTBORO_CITY", 31, 15, 5, 5, [(2, 4)]),
    "verdanturf_house": ("LAYOUT_VERDANTURF_TOWN", 16, 12, 4, 4, [(1, 3)]),
    "mauville_house": ("LAYOUT_MAUVILLE_CITY", 31, 11, 5, 4, [(1, 3)]),
    "mossdeep_house": ("LAYOUT_MOSSDEEP_CITY", 17, 13, 4, 4, [(1, 3)]),
    "stone_house": ("LAYOUT_RUSTBORO_CITY", 28, 24, 5, 5, [(2, 4)]),
    "tan_house": ("LAYOUT_RUSTBORO_CITY", 7, 34, 5, 5, [(2, 4)]),
    "tan_shop": ("LAYOUT_RUSTBORO_CITY", 24, 30, 7, 5, [(3, 4)]),
    "tower": ("LAYOUT_RUSTBORO_CITY", 3, 43, 7, 9, [(2, 8)]),
    "daycare": ("LAYOUT_ROUTE117", 50, 2, 4, 4, [(1, 3)]),
    "long_hall": ("LAYOUT_RUSTBORO_CITY", 9, 25, 9, 6, [(4, 5)]),
    "fountain": ("LAYOUT_RUSTBORO_CITY", 27, 38, 3, 3, []),
    "lamp": ("LAYOUT_RUSTBORO_CITY", 19, 15, 1, 2, []),
    "rustboro_center": ("LAYOUT_RUSTBORO_CITY", 15, 35, 4, 4, [(1, 3)]),
    "rustboro_mart": ("LAYOUT_RUSTBORO_CITY", 15, 42, 4, 4, [(1, 3)]),
    "rustboro_gym": ("LAYOUT_RUSTBORO_CITY", 24, 15, 6, 5, [(3, 4)]),
    "dewford_center": ("LAYOUT_DEWFORD_TOWN", 1, 7, 4, 4, [(1, 3)]),
    "dewford_gym": ("LAYOUT_DEWFORD_TOWN", 5, 13, 6, 5, [(3, 4)]),
    "pier": ("LAYOUT_DEWFORD_TOWN", 12, 9, 1, 2, []),
    "hot_spring": ("LAYOUT_LAVARIDGE_TOWN", 2, 2, 6, 5, []),
    "slateport_house": ("LAYOUT_SLATEPORT_CITY", 4, 16, 4, 4, [(1, 3)]),
    "harbor": ("LAYOUT_SLATEPORT_CITY", 24, 32, 8, 7, [(2, 6)]),
    "market_stall": ("LAYOUT_SLATEPORT_CITY", 3, 41, 4, 3, []),
    "league": ("LAYOUT_EVER_GRANDE_CITY", 13, 0, 11, 6, [(5, 5)]),
    "sign": ("LAYOUT_OLDALE_TOWN", 11, 9, 1, 1, []),
    "flowers": ("LAYOUT_LITTLEROOT_TOWN", 1, 9, 1, 1, []),
}

for _name, (_, _box, _roof, _, _doors) in annex.BUILDINGS.items():       # not in the vanilla tileset: annex.py brings them in
    STAMPS[_name] = (None, 0, 0, _box[2], _box[3] + len(_roof), _doors)

_layout_cache = {}


# A cave mouth in a mound, from tiles every outdoor tileset shares
SOLID = 1 << 10
MOUND = [[0x068, 0x069, 0x069, 0x069, 0x06A], [0x070, 0x071, 0x071, 0x071, 0x072], [0x078, 0x079, 0x0A7, 0x079, 0x07A]]
STAMPS["cave_mound"] = (None, 0, 0, 5, 3, [(2, 2)])
# Grass you can't walk on, around the tile where the lighthouse object stands
BASE = [[0x3001 | SOLID] * 3, [0x3001 | SOLID, 0x3001, 0x3001 | SOLID]]
# A pen of picket fence with a gate, around walkable grass
PEN = [[0x148, 0x149, 0x149, 0x149, 0x14A], [0x140, 1, 1, 1, 0x142], [0x140, 1, 1, 1, 0x142], [0x140, 1, 1, 1, 0x142], [0x148, 0x149, 1, 0x149, 0x14A]]
STAMPS["pen"] = (None, 0, 0, 5, 5, [])
STAMPS["lighthouse_base"] = (None, 0, 0, 3, 2, [])


def stamp_words(name):
    if name == "cave_mound":
        return [[t | (0 if t == 0x0A7 else SOLID) for t in row] for row in MOUND]
    if name == "pen":
        return [[t | (0x3000 if t == 1 else SOLID) for t in row] for row in PEN]
    if name == "lighthouse_base":
        return BASE
    if name in annex.BUILDINGS:
        return annex.words(name)
    src, sx, sy, w, h, _ = STAMPS[name]
    if src not in _layout_cache:
        _layout_cache[src] = load_layout(src)
    l, blocks = _layout_cache[src]
    return [[blocks[(sy + y) * l["width"] + sx + x] for x in range(w)] for y in range(h)]


class OutdoorMap:
    def __init__(self, name, width, height, base=GRASS):
        self.name = name
        self.width = width
        self.height = height
        self.grid = [[base] * width for _ in range(height)]
        self.fixed = {}  # (x, y) -> block word
        self.doors = []  # (x, y) per door, in stamp order

    def fill(self, x, y, w, h, cls):
        for yy in range(max(y, 0), min(y + h, self.height)):
            for xx in range(max(x, 0), min(x + w, self.width)):
                self.grid[yy][xx] = cls
        return self

    def stamp(self, name, x, y):
        words = stamp_words(name)
        for dy, row in enumerate(words):
            for dx, word in enumerate(row):
                self.fixed[(x + dx, y + dy)] = word
                if self.grid[y + dy][x + dx] not in (GRASS, SAND):
                    self.grid[y + dy][x + dx] = GRASS
        doors = [(x + ox, y + oy) for ox, oy in STAMPS[name][5]]
        self.doors.extend(doors)
        return doors[0] if doors else None

    def blocks(self, tiler):
        ids = tiler.tile(self.grid)
        out = []
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) in self.fixed:
                    out.append(self.fixed[(x, y)])
                else:
                    mid = ids[y * self.width + x]
                    if mid is None:
                        raise ValueError("%s: no tile for %s at %d,%d" % (self.name, self.grid[y][x], x, y))
                    out.append(tiler.block_word(mid))
        for (x, y), mid in {**self.shores(), **self.ponds()}.items():
            if (x, y) not in self.fixed:
                out[y * self.width + x] = tiler.block_word(mid)
        return out

    def cell(self, x, y):
        return self.grid[min(max(y, 0), self.height - 1)][min(max(x, 0), self.width - 1)]

    def around(self, x, y, test):
        """Which sides (north, south, west, east) and corners (nw, ne, sw, se) pass the test?"""
        look = lambda *steps: tuple(int(test(self.cell(x + a, y + b))) for a, b in steps)
        return look((0, -1), (0, 1), (-1, 0), (1, 0)), look((-1, -1), (1, -1), (-1, 1), (1, 1))

    def shores(self):
        """The rim of a beach lies in the water. Hoenn has no example for every bend, and the tiler then guesses."""
        out = {}
        for y in range(self.height):
            for x in range(self.width):
                (n, south, w, e), (nw, ne, _, _) = self.around(x, y, lambda c: c == SAND)
                if self.grid[y][x] == SAND and self.cell(x, y - 1) == WATER:        # only this side of the rim lies on the beach
                    left, right = self.cell(x - 1, y - 1) == SAND, self.cell(x + 1, y - 1) == SAND
                    out[x, y] = 0x11C if left == right else 0x13E if left else 0x13D
                if self.grid[y][x] == SAND and n and self.cell(x, y + 1) == WATER and GRASS in (self.cell(x - 1, y), self.cell(x + 1, y)) and w != e:
                    out[x, y] = 0x120 if e else 0x122       # no round corner above the rim
                if self.grid[y][x] != WATER or w and e or n and south:
                    continue
                if n:
                    out[x, y] = 0x146 if w else 0x145 if e else 0x12C
                elif w or e:
                    turn = self.cell(x - 1 if w else x + 1, y - 1) == WATER
                    out[x, y] = (0x11D if turn else 0x125) if w else 0x11B if turn else 0x123
                elif nw != ne:
                    out[x, y] = 0x12D if nw else 0x12B
        return out

    def ponds(self):
        """Ponds with land jutting into them get the plain shaded bank all round; the other one has no such corners."""
        out, seen = {}, set()
        dry = lambda c: c not in (WATER, SAND)
        for start in ((x, y) for y in range(self.height) for x in range(self.width) if self.grid[y][x] == WATER):
            if start in seen:
                continue
            body, todo = {start}, [start]
            while todo:
                x, y = todo.pop()
                for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if p not in body and 0 <= p[0] < self.width and 0 <= p[1] < self.height and self.grid[p[1]][p[0]] == WATER:
                        body.add(p)
                        todo.append(p)
            seen |= body
            if any(x in (0, self.width - 1) or y in (0, self.height - 1) for x, y in body):
                continue
            bank = {p: self.around(*p, dry) for p in body}
            if not any(not any(sides) and any(corners) or sum(sides) == 1 and any(
                    corners[i] and not sides[i // 2] and not sides[2 + i % 2] for i in range(4)) for sides, corners in bank.values()):
                continue
            for p, ((n, s, w, e), corners) in bank.items():
                out[p] = (0x188 if w else 0x18A if e else 0x189) if n else 0x190 if w else 0x192 if e else 0x198 if corners[0] else 0x19A if corners[1] else 0x170
        return out


# ---------------------------------------------------------------------------
# Map designs
# ---------------------------------------------------------------------------

def seabright_town():
    m = OutdoorMap("SeabrightTown", 24, 22)
    m.fill(0, 0, 24, 2, TREE).fill(0, 0, 2, 15, TREE).fill(22, 0, 2, 15, TREE)
    m.fill(11, 0, 2, 15, SAND)                  # main path north to Route 201
    m.fill(5, 8, 15, 1, SAND)                   # path joining the front doors
    m.fill(4, 14, 9, 1, SAND)
    m.fill(0, 15, 24, 3, SAND)                  # beach
    m.fill(0, 18, 24, 4, WATER)                 # sea, where the ferry lands
    m.events = {}
    aunt = m.stamp("big_house", 3, 3)
    lab = m.stamp("lab", 14, 3)
    house = m.stamp("red_house", 4, 10)
    m.stamp("sign", 9, 9)
    m.stamp("sign", 13, 14)
    for fx, fy in ((2, 9), (3, 9), (8, 12), (9, 12), (20, 10), (21, 10), (16, 12), (17, 12)):
        m.stamp("flowers", fx, fy)
    m.door_ids = {"aunt": aunt, "lab": lab, "house": house}
    return m


def route_201():
    m = OutdoorMap("Route201", 24, 40)
    m.fill(0, 0, 2, 40, TREE).fill(22, 0, 2, 40, TREE)
    m.fill(0, 0, 24, 2, TREE).fill(0, 37, 24, 3, TREE)
    m.fill(11, 37, 2, 3, SAND)                  # gap to Seabright Town
    m.fill(11, 0, 2, 2, SAND)                   # gap to Route 202
    # winding path
    m.fill(11, 0, 2, 9, SAND).fill(11, 8, 8, 2, SAND).fill(17, 8, 2, 14, SAND)
    m.fill(11, 20, 8, 2, SAND).fill(11, 20, 2, 19, SAND)
    # tall grass, trees and a pond
    m.fill(3, 3, 6, 4, TALL).fill(15, 2, 6, 4, TREE)
    m.fill(3, 9, 6, 6, WATER)
    m.fill(13, 11, 4, 6, TALL)
    m.fill(3, 18, 7, 6, TALL)
    m.fill(14, 24, 7, 7, TALL)
    m.fill(3, 27, 6, 6, TREE)
    m.fill(19, 12, 3, 6, TREE)
    m.stamp("sign", 13, 35)
    seas.landing("ROUTE201", m)
    return m


def route_202():
    m = OutdoorMap("Route202", 50, 20)
    m.fill(0, 0, 50, 3, TREE).fill(0, 0, 2, 20, TREE)
    m.fill(2, 14, 9, 6, TREE).fill(13, 14, 3, 6, TREE)
    m.fill(11, 8, 2, 12, SAND)                  # up from Route 201
    m.fill(11, 8, 39, 2, SAND)                  # east to Coralport City
    m.fill(16, 12, 34, 2, SAND)                 # beach
    m.fill(16, 14, 34, 6, WATER)
    m.fixed[16, 14] = 0x190 | 1 << 12          # the bank below the beach, without a corner of its own
    m.fill(48, 0, 2, 8, TREE)
    m.fill(18, 3, 9, 4, TALL).fill(34, 3, 10, 4, TALL).fill(20, 10, 9, 2, TALL)
    m.fill(28, 2, 4, 5, TREE).fill(3, 4, 6, 4, TALL)
    m.stamp("sign", 13, 10)
    seas.landing("ROUTE202", m)
    return m


def coralport_city():
    from terrain import PALE, PAVE, PORT, land_class
    m = land_class()("CoralportCity", 50, 30, pave=PORT)
    m.fill(0, 0, 50, 2, TREE).fill(0, 0, 2, 8, TREE).fill(48, 0, 2, 20, TREE)
    m.fill(0, 8, 26, 2, SAND)                   # main street from Route 202
    m.fill(0, 12, 4, 2, SAND).fill(0, 14, 4, 16, WATER)   # matches the shore of Route 202
    m.fill(10, 9, 2, 9, SAND)                   # down to the beach
    m.fill(5, 16, 13, 2, SAND)
    m.fill(4, 18, 22, 2, SAND)                  # beach
    m.fill(22, 9, 2, 10, SAND)
    m.fill(4, 20, 46, 10, WATER)
    m.fill(7, 6, 1, 2, SAND).fill(13, 6, 1, 2, SAND).fill(21, 6, 2, 2, SAND)
    m.fill(26, 8, 22, 12, PAVE)                 # the market square and the port
    m.door_ids = {k: m.stamp(*where) for k, where in dict(
        pc=("pokemon_center", 6, 3), mart=("mart", 12, 3), gym=("gym", 18, 2), house1=("red_house", 5, 12), house2=("slateport_house", 13, 12),
        house3=("harbor", 39, 10), house4=("slateport_house", 28, 4), house5=("slateport_house", 35, 4), rater=("slateport_house", 18, 12)).items()}
    m.stamp("sign", 25, 7)
    m.stamp("sign", 3, 10)
    for x, y, who in ((27, 10, "vendor"), (33, 10, "vendor2"), (27, 15, "npc1"), (33, 15, "npc2")):
        m.stamp("market_stall", x, y)
        m.spots[who] = (x + 1, y + 1)
    m.spots.update(npc3=(32, 14), npc4=(42, 8))
    m.flowers((3, 3, 2, 2), (16, 13, 1, 1), (25, 4, 2, 3), (33, 4, 1, 3), (40, 4, 7, 3))
    seas.landing("CORALPORT_CITY", m)
    return m


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def write_layout(layout_id, name, width, height, blocks, border, primary=PRIMARY, secondary=SECONDARY):
    d = os.path.join(ROOT, "data/layouts", name)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "map.bin"), "wb") as f:
        f.write(struct.pack("<%dH" % len(blocks), *blocks))
    with open(os.path.join(d, "border.bin"), "wb") as f:
        f.write(struct.pack("<4H", *border))
    path = os.path.join(ROOT, "data/layouts/layouts.json")
    data = json.load(open(path))
    entry = {
        "id": layout_id,
        "name": name + "_Layout",
        "width": width,
        "height": height,
        "primary_tileset": primary,
        "secondary_tileset": secondary,
        "border_filepath": "data/layouts/%s/border.bin" % name,
        "blockdata_filepath": "data/layouts/%s/map.bin" % name,
        "layout_version": "emerald",
    }
    layouts = [l for l in data["layouts"] if l.get("id") != layout_id]
    layouts.append(entry)
    data["layouts"] = layouts
    with open(path, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def write_map(name, map_json, script_stub=""):
    d = os.path.join(ROOT, "data/maps", name)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "map.json"), "w") as f:
        json.dump(map_json, f, indent=2, ensure_ascii=False)
        f.write("\n")
    scripts = os.path.join(d, "scripts.inc")
    if not os.path.exists(scripts):
        with open(scripts, "w") as f:
            f.write("%s_MapScripts::\n\t.byte 0\n%s" % (name, script_stub))
    # map group
    path = os.path.join(ROOT, "data/maps/map_groups.json")
    groups = json.load(open(path))
    for group in GROUPS:
        if group not in groups["group_order"]:
            groups["group_order"].append(group)
            groups[group] = []
    if not any(name in groups[group] for group in GROUPS):
        groups[GROUPS[-1]].append(name)
        assert len(groups[GROUPS[-1]]) < 127
    with open(path, "w") as f:
        json.dump(groups, f, indent=2, ensure_ascii=False)
        f.write("\n")
    # scripts include
    es = os.path.join(ROOT, "data/event_scripts.s")
    text = open(es).read()
    inc = '\t.include "data/maps/%s/scripts.inc"\n' % name
    if inc not in text:
        # Lumara only exists in the merged build, so its scripts sit in their own guarded block.
        marker = "\t@ Lumara maps (generated by tools/lumara/build_maps.py)\n.if MERGED_REGIONS\n"
        if marker not in text:
            anchor = '\t.include "data/maps/OldaleTown/scripts.inc"\n'
            text = text.replace(anchor, anchor + marker + ".endif\n", 1)
        text = text.replace(marker, marker + inc, 1)
        with open(es, "w") as f:
            f.write(text)


def obj(gfx, x, y, script, movement="MOVEMENT_TYPE_FACE_DOWN", local_id=None, flag="0",
        trainer_type="TRAINER_TYPE_NONE", sight="0", rx=0, ry=0):
    o = {}
    if local_id:
        o["local_id"] = local_id
    o.update({
        "graphics_id": gfx, "x": x, "y": y, "elevation": 3, "movement_type": movement,
        "movement_range_x": rx, "movement_range_y": ry, "trainer_type": trainer_type,
        "trainer_sight_or_berry_tree_id": sight, "script": script, "flag": flag,
    })
    return o


def warp(x, y, dest, dest_id):
    return {"x": x, "y": y, "elevation": 0, "dest_map": dest, "dest_warp_id": str(dest_id)}


def sign(x, y, script, facing="BG_EVENT_PLAYER_FACING_ANY"):
    return {"type": "sign", "x": x, "y": y, "elevation": 0, "player_facing_dir": facing, "script": script}


def trigger(x, y, var, value, script):
    return {"type": "trigger", "x": x, "y": y, "elevation": 3, "var": var, "var_value": str(value), "script": script}


def map_json(map_id, name, layout, mapsec, music, map_type, connections=(), objects=(), warps=(),
             coords=(), bgs=(), weather="WEATHER_SUNNY", show_name=True, cycling=True, escaping=False,
             battle_scene="MAP_BATTLE_SCENE_NORMAL"):
    return {
        "id": map_id, "name": name, "layout": layout, "music": music, "region": REGION,
        "region_map_section": mapsec, "requires_flash": False, "weather": weather,
        "map_type": map_type, "allow_cycling": cycling, "allow_escaping": escaping,
        "allow_running": True, "show_map_name": show_name, "battle_scene": battle_scene,
        "connections": list(connections), "object_events": list(objects),
        "warp_events": list(warps), "coord_events": list(coords), "bg_events": list(bgs),
    }


def conn(map_id, direction, offset=0):
    return {"map": map_id, "offset": offset, "direction": direction}


def coralport_gym_blocks():
    """An original gym room built from the electric gym's tiles: the leader's dais and
    the entrance hall come from the source layout, the hall in between is new."""
    src, blocks = load_layout("LAYOUT_MAUVILLE_CITY_GYM")
    w = src["width"]
    rows = [blocks[y * w:(y + 1) * w] for y in range(src["height"])]
    floor = rows[16][4]
    pole_top, pole_bottom = rows[10][0], rows[11][0]
    top = [list(r) for r in rows[0:9]]
    for x in (4, 5):          # remove the electric barrier in front of the dais
        top[6][x] = floor
        top[7][x] = floor
    middle = [[floor] * w for _ in range(6)]
    for x, y in ((1, 0), (8, 0), (3, 3), (6, 3), (0, 3), (9, 3)):
        middle[y][x] = pole_top
        middle[y + 1][x] = pole_bottom
    bottom = [list(r) for r in rows[15:21]]
    bottom[0][0] = floor      # drop the source's floor switch and wall stub
    bottom[0][7] = bottom[0][8] = bottom[0][9] = floor
    out = []
    for r in top + middle + bottom:
        out.extend(r)
    return src, out


def build(preview_dir=None):
    import lumara_maps
    annex.build()
    tiler = AutoTiler()
    water = tiler.block_word(tiler.fill[(WATER, None)].most_common(1)[0][0])
    tree = tiler.block_word(tiler.fill[(TREE, (0, 0))].most_common(1)[0][0])
    built = {}
    for m in (seabright_town(), route_201(), route_202(), coralport_city()):
        blocks = m.blocks(tiler)
        built[m.name] = m
        secondary = "gTileset_Slateport" if m.name == "CoralportCity" else SECONDARY
        border = [water] * 4 if m.name in ("SeabrightTown", "CoralportCity") else [tree] * 4
        write_layout(lumara_maps.LAYOUTS[m.name], m.name, m.width, m.height, blocks, border, secondary=secondary)
        if preview_dir:
            LayoutRenderer(PRIMARY, secondary).render(blocks, m.width, m.height).save(os.path.join(preview_dir, m.name + ".png"))

    src, gym = coralport_gym_blocks()
    border = [gym[0]] * 4
    write_layout("LAYOUT_CORALPORT_CITY_GYM", "CoralportCity_Gym", src["width"], len(gym) // src["width"],
                 gym, border, src["primary_tileset"], src["secondary_tileset"])
    if preview_dir:
        LayoutRenderer(src["primary_tileset"], src["secondary_tileset"]).render(
            gym, src["width"], len(gym) // src["width"]).save(os.path.join(preview_dir, "CoralportCity_Gym.png"))

    for name, data in lumara_maps.maps(built):
        write_map(name, data)

    import lumara_gen
    lumara_gen.generate(tiler, built, preview_dir)


if __name__ == "__main__":
    sys.modules["build_maps"] = sys.modules["__main__"]
    preview = None
    if "--preview" in sys.argv:
        preview = sys.argv[sys.argv.index("--preview") + 1]
    build(preview)
