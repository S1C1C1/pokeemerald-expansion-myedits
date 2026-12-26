"""The land of Lumara: one painter for every route and town of islands 2-8 and Summit Isle.

Each island has its own colours (palettes.py), its own kind of ground and its own way of blocking the road:

  2 Mossgrove   a deep forest with rooms between the trees      6 Duskmoor    dark woods full of dead ends
  3 Emberfall   ash and rock that make the road zigzag          7 Lumen       hedges, flower beds and a paved city
  4 Driftwood   an open beach around a lagoon, a canal city     8 Skyreach    snowy terraces, rock and pines
  5 Stonehaven  cliffs with stairs, and ledges to jump back     Summit Isle   a golden climb to the League

A painter returns a map with `spots`: where people, items, signs and doors go (see lumara_gen.py).
"""
from autotile import GRASS, SAND, TALL, TREE, WATER
from terrain import CREAM, PALE, PALMS, PAVE, PORT, SHOAL, SOIL, THIN, land_class

DOWN, UP, LEFT, RIGHT = ("MOVEMENT_TYPE_FACE_" + d for d in ("DOWN", "UP", "LEFT", "RIGHT"))
W = 30

# island: colours, secondary tileset of the route, of the town
LOOK = {2: ("Moss", "Petalburg", "Petalburg"), 3: ("Ember", "Petalburg", "Lavaridge"), 4: ("Drift", "Dewford", "Dewford"),
        5: ("Stone", "Rustboro", "Rustboro"), 6: ("Dusk", "Mauville", "Mauville"), 7: ("Lumen", "Rustboro", "Rustboro"),
        8: ("Sky", "Mauville", "Mauville"), 9: ("Gold", "EverGrande", None)}
WEATHER = {3: "WEATHER_VOLCANIC_ASH", 6: "WEATHER_SHADE", 8: "WEATHER_SUNNY_CLOUDS"}


def tilesets(n, town=False):
    from palettes import tileset
    look, route, city = LOOK[n]
    return tileset("gTileset_General", look), tileset("gTileset_" + (city if town else route), look)


def route(n, h, base=GRASS, **kw):
    m = land_class()("Route%d" % n, W, h, base, **kw)
    m.spots.update(kai=(14, 4), dock=(14, h - 7), sailor=(12, h - 7))
    m.beach = lambda: m.fill(0, h - 7, W, 2, SAND).fill(0, h - 5, W, 5, WATER)
    return m


def people(m, trainers, npc, items, sign, **more):
    for i, t in enumerate(trainers, 1):
        m.spot("t%d" % i, *t)
    m.spot("npc", *npc)
    for i, p in enumerate(items, 1):
        m.spot("item%d" % i, *p)
    m.spots["sign"] = sign
    m.spots.update(more)
    m.stamp("sign", *sign)
    return m


# --------------------------------------------------------------------------- routes
def route_203():
    m = route(203, 64)
    m.paint(TREE, (0, 0, W, 56))
    m.paint(GRASS, (4, 46, 22, 11), (6, 42, 2, 4), (6, 38, 2, 2), (2, 28, 14, 10), (16, 30, 6, 4), (20, 22, 8, 14), (20, 16, 6, 6),
            (8, 10, 18, 6), (12, 8, 6, 2), (14, 0, 2, 8), (4, 22, 2, 6), (2, 12, 4, 10))
    m.paint(WATER, (10, 28, 5, 3))
    m.paint(TALL, (17, 48, 8, 6), (4, 51, 6, 5), (9, 35, 6, 2), (25, 24, 3, 9), (17, 14, 8, 2), (8, 14, 5, 2), (2, 16, 4, 5))
    m.paint(SAND, (14, 48, 2, 9), (6, 48, 10, 2), (6, 42, 2, 7), (6, 32, 2, 8), (6, 32, 18, 2), (22, 12, 2, 22), (14, 12, 10, 2), (14, 0, 2, 14))
    m.beach()
    m.flowers((11, 51, 2, 2), (5, 46, 5, 1), (3, 29, 2, 2), (20, 22, 2, 2), (3, 12, 1, 1), (2, 13, 1, 1), (17, 10, 4, 1))
    return people(m, [(12, 52, RIGHT, 3), (9, 46, LEFT, 2), (12, 34, UP, 2), (20, 27, RIGHT, 3), (18, 11, DOWN, 2), (24, 19, LEFT, 2)],
                  (17, 55), [(27, 22), (8, 10), (4, 13)], (16, 54), skitty=(3, 15), wild_in=(6, 42), wild_out=(6, 39))


def route_204():
    m = route(204, 60)
    m.mountain(1, (0, 0, 4, 53), (26, 0, 4, 53), (4, 0, 10, 8), (16, 0, 10, 8), (4, 42, 16, 5), (4, 30, 22, 5), (4, 18, 14, 5))
    m.mountain(2, (0, 0, 2, 51), (28, 0, 2, 51), (0, 0, 12, 6), (18, 0, 12, 6), (0, 43, 16, 3), (0, 31, 30, 3), (0, 19, 14, 3))
    m.paint(TALL, (5, 50, 7, 3), (10, 39, 9, 3), (11, 27, 13, 3), (4, 26, 2, 4), (5, 10, 8, 7), (23, 11, 3, 6))
    m.paint(SAND, (14, 48, 2, 6), (14, 48, 10, 2), (22, 36, 2, 14), (6, 35, 18, 3), (6, 23, 16, 3), (20, 12, 2, 14),
            (14, 12, 8, 2), (14, 0, 2, 14))
    m.paint(THIN, (4, 39, 1, 3), (5, 38, 1, 3), (24, 38, 1, 3), (25, 40, 1, 2), (25, 26, 1, 3), (18, 18, 1, 3), (4, 14, 1, 3), (25, 8, 1, 3))
    m.boulder((8, 39), (10, 50), (16, 15))
    m.beach()
    m.stones((20, 51), (24, 47), (4, 36), (23, 20), (13, 9))
    m.mouth("wild_in", 7, 34)
    m.mouth("wild_out", 7, 22)
    return people(m, [(18, 50, UP, 2), (21, 41, RIGHT, 2), (13, 38, UP, 2), (8, 29, LEFT, 2), (14, 23, DOWN, 2), (22, 16, LEFT, 2)],
                  (18, 53), [(25, 52), (4, 9), (24, 24)], (16, 51))


def route_205():
    m = route(205, 58, SAND, thin=PALMS)
    m.paint(TREE, (0, 0, 14, 6), (16, 0, 14, 6))
    m.paint(WATER, (0, 8, 3, 43), (27, 8, 3, 43), (0, 14, 5, 7), (26, 22, 4, 9), (0, 36, 6, 7), (24, 42, 6, 5), (10, 20, 10, 12))
    m.paint(SHOAL, (6, 11, 3, 3), (21, 36, 4, 3), (8, 45, 4, 3), (22, 16, 3, 3))
    for x, y, w, h in ((5, 23, 4, 9), (21, 24, 4, 7), (8, 37, 10, 5), (10, 10, 10, 6)):
        m.paint(GRASS, (x, y, w, h)).paint(TALL, (x + 1, y + 1, w - 2, h - 2))
    m.paint(THIN, (4, 10, 1, 3), (23, 10, 1, 3), (24, 11, 1, 3), (5, 16, 1, 3), (19, 46, 1, 3), (20, 47, 1, 3), (4, 46, 1, 3), (11, 33, 1, 3),
            (19, 33, 1, 3), (24, 32, 1, 3), (9, 17, 1, 2), (6, 7, 1, 2), (22, 7, 1, 2), (6, 33, 1, 3))
    m.beach()
    m.stones((13, 44), (18, 18), (7, 21), (21, 50), (3, 24), (25, 40))
    return people(m, [(11, 49, RIGHT, 4), (18, 36, LEFT, 4), (9, 22, LEFT, 3), (24, 20, LEFT, 4), (13, 17, RIGHT, 4), (18, 8, LEFT, 4)],
                  (18, 50), [(4, 31), (26, 18), (25, 48)], (16, 48), bottle=(4, 44))


def route_206():
    m = route(206, 66)
    m.mountain(1, (0, 0, 3, 59), (27, 0, 3, 59), (3, 0, 11, 8), (16, 0, 11, 8))
    m.mountain(2, (0, 0, 11, 6), (19, 0, 11, 6))
    for y, stairs, tall in ((50, 6, 2), (42, 20, 1), (25, 18, 2), (18, 6, 2), (10, 14, 1)):
        m.cliffs(y, (stairs,), tall=tall)
    m.mountain(1, (3, 31, 24, 5)).mountain(2, (0, 32, 30, 3))
    m.paint(TALL, (18, 53, 8, 5), (10, 46, 11, 4), (10, 38, 9, 4), (13, 28, 5, 3), (9, 22, 9, 3), (17, 13, 9, 4), (3, 37, 4, 4))
    m.paint(PAVE, (14, 52, 2, 8), (6, 52, 10, 2), (6, 44, 2, 6), (6, 44, 16, 2), (20, 43, 2, 1), (20, 36, 2, 6), (8, 36, 14, 2), (8, 27, 2, 3),
            (8, 28, 12, 2), (18, 27, 2, 1), (18, 20, 2, 6), (6, 20, 14, 2), (6, 12, 2, 6), (6, 12, 10, 2), (14, 11, 2, 1), (14, 0, 2, 10))
    m.ledge(4, 42, 4)
    m.boulder((23, 45), (22, 21), (4, 55), (10, 14))
    m.beach()
    m.stones((25, 48), (4, 23), (24, 12), (22, 28), (9, 56))
    m.mouth("wild_in", 8, 35)
    m.mouth("wild_out", 8, 26)
    return people(m, [(11, 54, UP, 2), (14, 43, DOWN, 2), (15, 38, UP, 2), (13, 27, DOWN, 2), (12, 22, UP, 2), (10, 11, DOWN, 2)],
                  (12, 57), [(26, 44), (3, 22), (26, 30)], (16, 57))


def route_207():
    m = route(207, 64)
    m.paint(TREE, (0, 0, W, 56))
    m.paint(GRASS, (4, 48, 22, 9), (12, 40, 6, 8), (4, 32, 22, 8), (6, 28, 2, 4), (6, 24, 2, 2), (2, 16, 12, 8), (14, 18, 6, 4), (20, 12, 8, 14), (12, 8, 14, 4),
            (14, 0, 2, 8), (26, 34, 2, 2), (2, 12, 2, 4), (2, 50, 2, 2), (0, 56, W, 1))
    m.paint(WATER, (17, 33, 6, 4))
    m.paint(TALL, (18, 38, 8, 2), (9, 33, 5, 4), (8, 17, 4, 3), (25, 16, 3, 8), (5, 52, 7, 4), (17, 8, 6, 2), (12, 42, 2, 5), (4, 22, 8, 2))
    m.paint(SAND, (14, 38, 2, 19), (6, 38, 10, 2), (6, 28, 2, 12), (6, 20, 2, 6), (6, 20, 18, 2), (22, 10, 2, 12), (14, 10, 10, 2), (14, 0, 2, 12))
    m.paint(THIN, (10, 49, 1, 3), (18, 49, 1, 3), (19, 50, 1, 3), (5, 48, 1, 3), (4, 33, 1, 3), (24, 32, 1, 3), (5, 17, 1, 3), (12, 16, 1, 2), (20, 15, 1, 3),
            (21, 23, 1, 3), (25, 12, 1, 3), (24, 8, 1, 2), (13, 8, 1, 2), (16, 44, 1, 3))
    m.beach()
    return people(m, [(12, 53, RIGHT, 3), (8, 35, LEFT, 2), (11, 37, DOWN, 2), (12, 19, DOWN, 2), (21, 18, RIGHT, 2), (18, 9, DOWN, 2)],
                  (18, 54), [(20, 25), (2, 23), (25, 39)], (16, 55), wild_in=(6, 28), wild_out=(6, 25), lighthouse=(23, 55), phantump=[(27, 34), (2, 12), (2, 51)])


def route_208():
    m = route(208, 60)
    m.paint(TREE, (0, 0, 2, 52), (28, 0, 2, 52), (0, 0, 14, 6), (16, 0, 14, 6))
    m.paint(THIN, *[(x, y, w, 2) for y, gap in ((46, 4), (36, 24), (26, 4), (16, 24)) for x, w in ((2, gap - 2), (gap + 2, 26 - gap))])
    m.paint(TALL, (18, 50, 9, 3), (7, 41, 7, 4), (20, 31, 7, 4), (16, 21, 11, 4), (3, 11, 9, 4))
    m.paint(WATER, (11, 31, 6, 3), (18, 7, 4, 2))
    m.paint(PAVE, (14, 48, 2, 5), (4, 48, 12, 2), (4, 38, 2, 11), (4, 38, 22, 2), (24, 28, 2, 12), (4, 28, 22, 2), (4, 18, 2, 12), (4, 18, 22, 2),
            (24, 10, 2, 10), (14, 10, 12, 2), (14, 0, 2, 12), (11, 25, 1, 1))
    m.beach()
    m.flowers(*[(x, y, 1, 1) for x in range(16, 27) for y in range(41, 45) if (x + y) % 2])
    m.flowers((9, 31, 1, 3), (18, 31, 1, 3), (6, 51, 6, 1), (6, 8, 7, 1), (17, 8, 1, 1), (22, 8, 1, 1), (2, 22, 2, 1), (6, 22, 2, 3), (7, 31, 1, 3), (16, 13, 7, 1))
    return people(m, [(9, 50, UP, 2), (12, 40, UP, 2), (15, 30, UP, 2), (23, 33, RIGHT, 2), (15, 20, UP, 2), (19, 12, UP, 2)],
                  (12, 52), [(27, 45), (2, 34), (27, 8)], (16, 51), gloam_at=(9, 20))


def route_209():
    m = route(209, 72)
    m.mountain(1, (0, 0, 4, 65), (26, 0, 4, 65), (4, 0, 10, 8), (16, 0, 10, 8), (10, 42, 13, 3))
    m.mountain(2, (0, 0, 2, 63), (28, 0, 2, 63), (0, 0, 12, 6), (18, 0, 12, 6))
    for y, stairs, tall in ((56, 14, 2), (48, 22, 1), (31, 18, 2), (24, 8, 2), (16, 20, 1)):
        m.cliffs(y, (stairs,), tall=tall)
    m.mountain(1, (4, 38, 22, 4)).mountain(2, (0, 39, 30, 2))
    m.paint(TALL, (17, 59, 8, 4), (5, 51, 8, 5), (9, 33, 8, 3), (20, 34, 6, 3), (10, 29, 7, 2), (11, 22, 12, 2), (5, 10, 8, 6))
    m.paint(PALE, (14, 58, 2, 8), (14, 50, 2, 6), (14, 50, 10, 2), (22, 49, 2, 1), (22, 46, 2, 2), (6, 46, 18, 2), (6, 42, 2, 5), (6, 33, 2, 4),
            (6, 36, 14, 2), (18, 33, 2, 4), (18, 28, 2, 4), (8, 28, 12, 2), (8, 26, 2, 3), (8, 20, 2, 4), (8, 20, 14, 2), (20, 17, 2, 4), (20, 12, 2, 4),
            (14, 12, 8, 2), (14, 0, 2, 14))
    m.paint(THIN, (5, 59, 1, 3), (7, 60, 1, 3), (10, 59, 1, 3), (24, 52, 1, 3), (18, 53, 1, 3), (23, 27, 1, 3), (24, 28, 1, 3), (5, 28, 1, 3), (4, 33, 1, 3),
            (5, 17, 1, 3), (23, 9, 1, 3), (24, 11, 1, 3), (24, 19, 1, 3), (17, 9, 1, 2))
    m.ledge(5, 48, 4), m.ledge(10, 16, 4)
    m.boulder((22, 33), (13, 18))
    m.beach()
    m.stones((12, 62), (20, 54), (9, 45), (21, 29), (6, 23))
    m.mouth("wild_in", 6, 41)
    m.mouth("wild_out", 6, 32)
    return people(m, [(12, 60, RIGHT, 3), (18, 52, UP, 2), (13, 45, DOWN, 2), (12, 35, DOWN, 2), (13, 27, DOWN, 2), (15, 19, DOWN, 2)],
                  (18, 64), [(25, 54), (25, 43), (4, 21)], (16, 63))


def route_210():
    m = route(210, 62)
    m.paint(TREE, (0, 0, W, 2), (0, 0, 2, 10), (28, 0, 2, 10))
    m.mountain(1, (0, 10, 3, 45), (27, 10, 3, 45), (3, 10, 11, 6), (16, 10, 11, 6))
    m.mountain(2, (0, 11, 11, 3), (19, 11, 11, 3))
    for y, stairs, tall in ((44, 8, 2), (36, 22, 1), (26, 6, 2)):
        m.cliffs(y, (stairs,), tall=tall)
    m.paint(TALL, (17, 47, 9, 6), (11, 40, 14, 4), (9, 31, 12, 4), (9, 18, 4, 4), (3, 17, 4, 4))
    m.paint(PAVE, (14, 46, 2, 10), (8, 46, 8, 2), (8, 38, 2, 6), (8, 38, 16, 2), (22, 37, 2, 1), (22, 28, 2, 8), (6, 28, 18, 2), (6, 24, 2, 2), (6, 23, 16, 2),
            (14, 10, 2, 14), (7, 8, 15, 2))
    m.paint(TREE, (4, 48, 6, 4), (24, 30, 2, 4))
    m.ledge(4, 36, 4)
    m.spots["league"] = m.stamp("league", 9, 2)
    m.beach()
    m.flowers((3, 4, 4, 2), (23, 4, 4, 2), (12, 48, 1, 5), (17, 46, 8, 1), (11, 29, 1, 1), (10, 25, 8, 1), (13, 17, 1, 3), (16, 17, 1, 3))
    m.stones((4, 41), (25, 25), (12, 21))
    return people(m, [(12, 50, RIGHT, 3), (15, 37, DOWN, 2), (14, 30, UP, 2), (11, 25, UP, 2), (12, 19, RIGHT, 3)],
                  (18, 54), [(26, 39), (3, 33), (3, 24)], (16, 53), kai=(14, 12), gloam_at=(19, 19))


ROUTES = {203: route_203, 204: route_204, 205: route_205, 206: route_206, 207: route_207, 208: route_208, 209: route_209, 210: route_210}


# --------------------------------------------------------------------------- towns
# Door order never changes: Pokémon Center, Gym, the first house, then the shop and the other homes.
def town(name, w, h, base=GRASS, **kw):
    m = land_class()(name, w, h, base, **kw)
    m.doors_by = {}
    return m


def build(m, **places):
    for key, (stamp, x, y) in places.items():
        m.doors_by[key] = m.stamp(stamp, x, y)
    return m


def finish(m, sign, gymsign, dock, sailor, npcs, **more):
    for name, p in (("sign", sign), ("gymsign", gymsign)):
        m.stamp("sign", *p)
        m.spots[name] = p
    m.spots.update(dock=dock, sailor=sailor, **more)
    for name, p in more.items():
        if name.endswith("_sign"):
            m.stamp("sign", *p)
    for i, p in enumerate(npcs, 1):
        m.spot("npc%d" % i, *p)
    return m


def mossgrove_town():
    m = town("MossgroveTown", 30, 30)
    m.paint(TREE, (0, 0, 22, 2), (0, 0, 2, 30), (2, 24, 12, 6), (16, 24, 6, 6))
    m.paint(SAND, (22, 0, 2, 30)).paint(WATER, (24, 0, 6, 30)).paint(TREE, (22, 28, 8, 2), (6, 20, 8, 4), (2, 18, 2, 6), (18, 2, 4, 2))
    m.paint(PALE, (2, 9, 21, 2), (14, 9, 2, 21), (6, 8, 1, 1), (15, 8, 1, 1), (5, 17, 11, 2), (14, 21, 6, 2), (20, 11, 3, 3))
    build(m, pc=("pokemon_center", 5, 4), gym=("gym", 12, 3), house=("small_house", 4, 13), house2=("small_house", 17, 17))
    m.paint(THIN, (9, 12, 1, 3), (3, 11, 1, 2), (20, 5, 1, 3), (21, 17, 1, 3))
    m.flowers((2, 4, 2, 4), (10, 4, 1, 4), (9, 15, 4, 1), (16, 16, 6, 1), (16, 23, 6, 1), (2, 2, 9, 1), (16, 12, 1, 1))
    return finish(m, (12, 12), (19, 7), (22, 13), (23, 12), [(8, 12), (18, 11, LEFT), (12, 19, DOWN)], quest=[(16, 14), (17, 14)])


def emberfall_town():
    m = town("EmberfallTown", 36, 32)
    m.paint(WATER, (0, 0, 6, 32)).paint(SAND, (6, 0, 2, 32))
    m.mountain(1, (6, 0, 30, 3), (31, 0, 5, 32), (6, 28, 8, 4), (16, 28, 20, 4)).mountain(2, (12, 0, 24, 2), (33, 0, 3, 32))
    m.paint(SAND, (6, 9, 25, 2), (14, 9, 2, 23), (12, 8, 1, 1), (21, 8, 1, 1), (12, 18, 16, 2), (24, 4, 7, 7))
    build(m, pc=("pokemon_center", 11, 4), gym=("gym", 17, 3), house=("lavaridge_house", 10, 14), mart=("mart", 18, 14), house2=("lavaridge_house", 25, 14),
          deleter=("lavaridge_house", 27, 22))
    m.stamp("hot_spring", 25, 4)
    m.paint(TALL, (18, 22, 6, 4))
    m.paint(THIN, (8, 4, 1, 3), (9, 20, 1, 3), (10, 21, 1, 3), (23, 13, 1, 3), (17, 24, 1, 2))
    m.boulder((8, 24), (24, 25)).stones((12, 24), (30, 12), (22, 12), (9, 12), (28, 27))
    return finish(m, (12, 12), (23, 8), (7, 13), (6, 12), [(17, 12), (28, 11, UP), (20, 20, UP)])


def driftwood_city():
    m = town("DriftwoodCity", 46, 38, SAND, thin=PALMS)
    m.paint(TREE, (0, 0, 46, 2), (0, 0, 2, 38), (2, 34, 12, 4), (16, 34, 30, 4))
    m.paint(WATER, (40, 2, 6, 32), (20, 2, 3, 32), (23, 31, 17, 3), (36, 28, 4, 3))
    for x, y, w, h in ((3, 10, 14, 2), (25, 13, 9, 7), (3, 27, 9, 5), (33, 3, 5, 4)):
        m.paint(GRASS, (x, y, w, h))
    m.paint(PAVE, (27, 15, 5, 3))
    m.paint(GRASS, (8, 20, 10, 6))
    m.stamp("pen", 8, 21)
    build(m, pc=("dewford_center", 4, 5), gym=("dewford_gym", 26, 5), house=("dewford_house", 4, 13), mart=("mart", 11, 5),
          house2=("dewford_house", 12, 13), house3=("dewford_house", 4, 22), house4=("dewford_house", 26, 22), house5=("dewford_house", 33, 23), daycare=("daycare", 14, 22))
    m.paint(GRASS, (11, 5, 4, 5))
    for y in (11, 19, 28):
        for x in (20, 21, 22):
            m.stamp("pier", x, y)
            m.fill(x, y, 1, 2, WATER)
    m.paint(THIN, (18, 4, 1, 3), (24, 4, 1, 3), (18, 14, 1, 3), (24, 23, 1, 3), (31, 26, 1, 3), (9, 6, 1, 3), (36, 4, 1, 3), (37, 9, 1, 3), (18, 24, 1, 3),
            (38, 20, 1, 3), (10, 14, 1, 3))
    m.flowers((3, 10, 14, 1), (25, 13, 9, 1), (25, 19, 9, 1), (4, 28, 7, 1), (4, 30, 7, 1), (34, 4, 2, 2))
    return finish(m, (13, 20), (33, 9), (38, 16), (39, 15), [(8, 19), (24, 17, RIGHT), (29, 16, DOWN), (36, 19, RIGHT), (9, 26, DOWN)], vendor=(16, 19), daycare_sign=(13, 26), pen=[(10, 23), (9, 22)])


def stonehaven_town():
    m = town("StonehavenTown", 42, 40)
    m.paint(WATER, (0, 0, 6, 40)).paint(SAND, (6, 28, 2, 12))
    m.mountain(1, (6, 0, 36, 3), (37, 0, 5, 40), (6, 0, 3, 26), (6, 38, 8, 2), (16, 36, 21, 4)).mountain(2, (6, 0, 36, 2), (39, 0, 3, 40))
    m.cliffs(13, (20,), 6, 31, 2).cliffs(26, (14,), 6, 31, 2)
    m.paint(PAVE, (20, 10, 2, 3), (20, 15, 2, 7), (10, 22, 25, 2), (14, 24, 2, 2), (14, 28, 2, 12), (14, 34, 16, 2), (12, 11, 20, 2))
    build(m, pc=("pokemon_center", 11, 18), gym=("gym", 18, 5), house=("stone_house", 27, 17), mart=("mart", 16, 18), house2=("stone_house", 26, 29), house3=("stone_house", 28, 6),
          museum=("museum", 11, 4))
    for x, y in ((10, 7), (10, 8), (17, 7), (17, 8)):
        m.stamp("round_bush", x, y)
    m.paint(PAVE, (12, 22, 1, 1), (13, 10, 2, 1))
    m.paint(TREE, (32, 30, 4, 4), (10, 30, 2, 4))
    m.boulder((24, 17), (34, 18), (18, 30), (26, 4), (34, 9)).stones((24, 30), (33, 24), (9, 16), (22, 33))
    m.flowers((29, 23, 1, 1), (24, 9, 2, 2), (33, 21, 3, 1), (18, 33, 4, 1))
    return finish(m, (12, 30), (24, 8), (7, 32), (6, 31), [(17, 25), (24, 20, DOWN), (15, 11, DOWN)], quest=[(17, 32)], museum_sign=(18, 10))


def duskmoor_town():
    m = town("DuskmoorTown", 30, 34)
    m.paint(TREE, (0, 0, 22, 2), (0, 0, 2, 34), (2, 30, 12, 4), (16, 30, 6, 4), (18, 12, 4, 4), (2, 2, 2, 8), (8, 20, 6, 4), (18, 2, 4, 2))
    m.paint(SAND, (22, 0, 2, 34)).paint(WATER, (24, 0, 6, 34), (3, 22, 4, 4)).paint(TREE, (22, 32, 8, 2))
    m.paint(SAND, (4, 9, 19, 2), (14, 9, 2, 25), (5, 18, 11, 2), (14, 24, 6, 2), (20, 11, 3, 1), (6, 8, 1, 1), (15, 8, 1, 1))
    build(m, pc=("pokemon_center", 5, 4), gym=("gym", 12, 3), house=("verdanturf_house", 4, 14), house2=("verdanturf_house", 17, 20), house3=("verdanturf_house", 8, 24))
    m.paint(THIN, (3, 11, 1, 2), (20, 5, 1, 3), (21, 17, 1, 3), (16, 16, 1, 3), (10, 4, 1, 3), (21, 25, 1, 3))
    m.paint(TALL, (17, 17, 3, 2))
    return finish(m, (12, 12), (19, 7), (22, 13), (23, 12), [(7, 12), (17, 11, LEFT), (13, 27, RIGHT)], quest=[(9, 13), (10, 13)])


def lumen_city():
    m = town("LumenCity", 64, 44, pave=CREAM)
    m.paint(WATER, (0, 0, 6, 44)).paint(TREE, (6, 0, 58, 4), (60, 0, 4, 44), (0, 40, 14, 4), (16, 40, 48, 4))
    m.paint(PAVE, (6, 4, 53, 35), (14, 39, 2, 5))
    for r in ((25, 29, 9, 3), (47, 30, 11, 8)):
        m.paint(GRASS, r)
    m.road((6, 14, 52, 2), (14, 14, 2, 30), (14, 27, 44, 2), (33, 14, 2, 15), (45, 14, 2, 15))
    build(m, pc=("rustboro_center", 9, 9), gym=("rustboro_gym", 36, 8), house=("rustboro_house", 8, 20), mart=("rustboro_mart", 16, 9),
          house2=("tower", 23, 5), house3=("rustboro_house", 38, 20), house4=("tan_house", 18, 32), house5=("tan_shop", 27, 33), house6=("rustboro_house", 38, 32),
          store=("dept_store", 48, 5), corner=("game_corner", 50, 21))
    m.stamp("fountain", 23, 20)
    m.paint(TREE, (8, 32, 4, 4), (36, 36, 2, 2), (48, 32, 2, 4), (56, 32, 2, 4))
    m.stamp("fountain", 51, 32)
    for x, y in ((12, 17), (17, 17), (31, 17), (36, 17), (17, 24), (31, 24), (36, 24), (12, 29), (17, 29), (34, 11), (21, 11), (7, 11), (24, 29), (35, 30), (43, 17), (43, 24), (47, 17), (58, 11), (47, 11), (58, 17), (48, 25), (58, 25)):
        m.stamp("lamp", x, y)
    m.flowers((26, 30, 7, 1), (8, 36, 4, 1), (8, 31, 4, 1), (51, 30, 3, 1), (51, 36, 3, 2))
    return finish(m, (16, 20), (43, 13), (7, 17), (6, 16), [(11, 16), (28, 22, LEFT), (22, 24, UP), (30, 16, DOWN), (15, 36, UP), (52, 17, UP), (55, 26, UP), (52, 35, DOWN)],
                  quest=[(19, 21), (20, 21)], vendor=(20, 17), vendor2=(28, 18), store_sign=(50, 16), corner_sign=(55, 25))


def skyreach_town():
    m = town("SkyreachTown", 40, 38)
    m.mountain(1, (0, 0, 34, 3), (0, 0, 4, 38), (4, 34, 10, 4), (16, 34, 24, 4)).mountain(2, (0, 0, 34, 2), (0, 0, 2, 38))
    m.paint(SAND, (32, 26, 2, 8)).paint(WATER, (34, 0, 6, 34)).cliffs(12, (10,), 4, 27, 2).cliffs(24, (24,), 4, 28, 2)
    m.mountain(1, (31, 0, 3, 26))
    m.paint(PALE, (10, 10, 2, 2), (10, 10, 17, 2), (10, 14, 2, 8), (6, 21, 24, 2), (24, 23, 2, 1), (24, 26, 2, 7), (14, 32, 19, 2), (14, 32, 2, 6))
    build(m, pc=("pokemon_center", 5, 17), gym=("gym", 22, 5), house=("mauville_house", 24, 16), mart=("mart", 13, 17), house2=("mauville_house", 6, 5), house3=("mauville_house", 18, 27), reminder=("mauville_house", 26, 27))
    m.paint(THIN, (5, 14, 1, 3), (20, 15, 1, 3), (21, 16, 1, 3), (30, 15, 1, 3), (13, 4, 1, 3), (14, 5, 1, 3), (18, 5, 1, 3), (29, 5, 1, 3), (5, 27, 1, 3), (7, 28, 1, 3), (10, 31, 1, 3))
    m.boulder((8, 15), (28, 9), (10, 26)).stones((16, 15), (12, 32), (5, 10))
    m.flowers((17, 21, 1, 1), (4, 23, 4, 1), (18, 23, 4, 1), (7, 9, 3, 1))
    return finish(m, (12, 28), (29, 8), (32, 32), (33, 31), [(16, 14), (22, 31, DOWN), (15, 8, RIGHT)])


TOWNS = {2: mossgrove_town, 3: emberfall_town, 4: driftwood_city, 5: stonehaven_town, 6: duskmoor_town, 7: lumen_city, 8: skyreach_town}
