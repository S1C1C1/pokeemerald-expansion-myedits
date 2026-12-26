"""More ground to paint with: mountains, cliffs with stairs, ledges, paving, soil, thin trees and shoals.

Land is an IslandMap whose cells can also be marked with the classes below. autotile.py still picks the tiles
for water, sand, grass and big trees; the rest is put together here from fixed sets of tiles.
"""
from autotile import GRASS, SAND, TALL, TREE, WATER

PAVE, PALE, SOIL, THIN, SHOAL = "P", "A", "D", "Y", "L"
SOLID, FLOOR = 1 << 10, 3 << 12
NINE = {    # top, middle and bottom rows of a patch on grass
    PAVE: (0x100, 0x101, 0x102, 0x108, 0x109, 0x10A, 0x110, 0x111, 0x112),
    PALE: (0x1D0, 0x1D1, 0x1D2, 0x1D8, 0x1D9, 0x1DA, 0x1E0, 0x1E1, 0x1E2),
    SOIL: (0x103, 0x104, 0x105, 0x10B, 0x10C, 0x10D, 0x113, 0x114, 0x115),
}
PORT = (0x208, 0x209, 0x20A, 0x210, 0x211, 0x212, 0x218, 0x219, 0x21A)     # Slateport's quays
CREAM = (0x2E0, 0x2E1, 0x2E2, 0x2E8, 0x2BB, 0x2EA, 0x2F0, 0x2F1, 0x2F2)    # Rustboro's squares
ROAD = (0x2F8, 0x2F9, 0x2FA, 0x300, 0x301, 0x302, 0x308, 0x309, 0x30A)     # a street on CREAM
WOODS, PALMS = (0x00E, 0x0C6, 0x016), (0x239, 0x243, 0x23A)


def land_class():
    from lumara_gen import IslandMap

    class Land(IslandMap):
        def __init__(self, name, width, height, base=GRASS, thin=WOODS, pave=None):
            super().__init__(name, height, base, width)
            self.rock, self.cliff, self.roads = {}, set(), set()
            self.thin = thin
            self.nine = dict(NINE, **({PAVE: pave} if pave else {}))

        # ---- painting
        def cells(self, *rects):
            return {(xx, yy) for x, y, w, h in rects for yy in range(max(y, 0), min(y + h, self.height))
                    for xx in range(max(x, 0), min(x + w, self.width))}

        def paint(self, cls, *rects):
            for r in rects:
                self.fill(*r, cls)
            return self

        def mountain(self, level, *rects):
            for c in self.cells(*rects):
                self.rock[c] = max(level, self.rock.get(c, 0))
            return self

        def level(self, cls, *rects):
            """Cuts flat ground out of a mountain."""
            for c in self.cells(*rects):
                self.rock.pop(c, None)
            return self.paint(cls, *rects)

        def cliffs(self, y, stairs=(), x=0, w=None, tall=1):
            """A rock face across the map; `stairs` are the left columns of two-wide steps."""
            for yy in range(y, y + tall):
                for xx in range(x, x + (w or self.width)):
                    if (xx, yy) in self.rock:
                        continue
                    if xx in stairs or xx - 1 in stairs:
                        self.fixed[xx, yy] = 0x0AF if xx in stairs else 0x0CF
                    else:
                        self.cliff.add((xx, yy))
            return self

        def ledge(self, x, y, w):
            for xx in range(x, x + w):
                self.fixed[xx, y] = 0x087 | SOLID | FLOOR
            return self

        def road(self, *rects):
            self.roads |= self.cells(*rects)
            return self.paint(PAVE, *rects)

        def mouth(self, name, x, y):
            """The way into a cave, in the bottom row of a rock face."""
            self.fixed[x, y] = 0x0A7
            self.spots[name] = (x, y)
            return self

        def boulder(self, *places):
            """Single rocks, two by two."""
            for x, y in places:
                self.mountain(1, (x, y, 2, 2))
            return self

        def flowers(self, *rects):
            for x, y in sorted(self.cells(*rects)):
                if self.grid[y][x] == GRASS and (x, y) not in self.fixed:
                    self.stamp("flowers", x, y)
            return self

        def stones(self, *places):
            for x, y in places:
                self.fixed[x, y] = (0x0E2 if self.grid[y][x] == SAND else 0x0E0) | SOLID | FLOOR
            return self

        # ---- tiles
        def blocks(self, tiler):
            real = self.grid
            self.grid = [[{PAVE: GRASS, PALE: GRASS, SOIL: GRASS, SHOAL: SAND, THIN: SAND if self.palm(real, x, y) else GRASS}.get(c, c)
                          for x, c in enumerate(row)] for y, row in enumerate(real)]
            extra = {}
            for y in range(self.height):
                for x in range(self.width):
                    c = real[y][x]
                    if (x, y) in self.rock:
                        extra[x, y] = self.rock_tile(x, y) | SOLID
                        self.grid[y][x] = SAND if self.sandy(real, x, y) else GRASS
                    elif (x, y) in self.cliff:
                        extra[x, y] = self.cliff_tile(x, y) | SOLID
                    elif c in self.nine:
                        extra[x, y] = self.patch(real, x, y) | FLOOR
                    elif c == THIN:
                        up, down = self.at(real, x, y - 1) == THIN, self.at(real, x, y + 1) == THIN
                        lone = PALMS if self.palm(real, x, y) else WOODS
                        extra[x, y] = lone[1 if up and down else 2 if up else 0] | SOLID
                    elif c == SHOAL:
                        extra[x, y] = self.pool(real, x, y) | FLOOR
            for x, y in self.sea(real):
                # sand to the south has its rim on the beach itself; palms stand in sand
                near = {SAND if self.at(real, i, j) == THIN else self.at(real, i, j) for i, j in ((x, y - 1), (x - 1, y), (x + 1, y), (x - 1, y - 1), (x + 1, y - 1))
                        if (i, max(j, 0)) not in self.rock and (self.at(real, i, j) != THIN or self.at(self.grid, i, j) == SAND)}
                if SAND not in near:
                    extra[x, y] = 0x1170
            self.fixed = {**extra, **self.fixed}
            out = super().blocks(tiler)
            self.grid = real
            return out

        def palm(self, g, x, y):
            """Palms stand in sand; on grass they would bring a square of it along."""
            if self.thin is not PALMS:
                return False
            while y and g[y - 1][x] == THIN:
                y -= 1
            beside = []
            while y < self.height and g[y][x] == THIN:
                beside += [self.at(g, x - 1, y), self.at(g, x + 1, y)]
                y += 1
            return beside.count(GRASS) < len(beside) / 2

        def sea(self, g):
            """Water that reaches the edge of the map; the rest is ponds."""
            todo = [(x, y) for x in range(self.width) for y in range(self.height)
                    if g[y][x] == WATER and (x in (0, self.width - 1) or y in (0, self.height - 1))]
            seen = set(todo)
            while todo:
                x, y = todo.pop()
                for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if p not in seen and 0 <= p[0] < self.width and 0 <= p[1] < self.height and g[p[1]][p[0]] == WATER:
                        seen.add(p)
                        todo.append(p)
            return seen

        def at(self, g, x, y):
            return g[min(max(y, 0), self.height - 1)][min(max(x, 0), self.width - 1)]

        def sandy(self, g, x, y):
            near = [self.at(g, x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                    if (x + dx, y + dy) not in self.rock and (x + dx, y + dy) not in self.cliff]
            return near.count(SAND) + near.count(SHOAL) > len(near) / 2

        def rock_tile(self, x, y):
            lv = self.rock[x, y]

            def low(dx, dy):
                p = min(max(x + dx, 0), self.width - 1), min(max(y + dy, 0), self.height - 1)
                return self.rock.get(p, lv if p in self.cliff and dx else 0) < lv
            n, s, w, e = low(0, -1), low(0, 1), low(-1, 0), low(1, 0)
            sand = self.sandy(self.grid, x, y)
            if lv > 1:
                return {(1, 0, 1, 0): 0x073, (1, 0, 0, 1): 0x06D, (0, 1, 1, 0): 0x07B, (0, 1, 0, 1): 0x07D, (0, 1, 0, 0): 0x07C,
                        (0, 0, 1, 0): 0x073, (0, 0, 0, 1): 0x075}.get((n, s, w, e), 0x089 if low(-1, 1) else 0x074 if low(1, 1) else 0x071)
            t = {(1, 0, 1, 0): 0x068, (1, 0, 0, 0): 0x069, (1, 0, 0, 1): 0x06A, (0, 0, 1, 0): 0x070, (0, 0, 0, 1): 0x072,
                 (0, 1, 1, 0): 0x078, (0, 1, 0, 0): 0x079, (0, 1, 0, 1): 0x07A}.get((n, s, w, e))
            if t is None:
                assert not (n and s or w and e), "%s: rock too thin at %d,%d" % (self.name, x, y)
                for side, foot, inner in ((-1, 0x089, 0x073), (1, 0x074, 0x075)):     # where a cliff meets the mountain
                    if (x + side, y) in self.cliff:
                        return foot if low(side, 1) else inner
                return 0x089 if low(-1, 1) else 0x074 if low(1, 1) else 0x0BE if low(-1, -1) else 0x0BF if low(1, -1) else 0x071
            return {0x068: 0x080, 0x069: 0x081, 0x06A: 0x082, 0x070: 0x088, 0x072: 0x08A, 0x078: 0x090, 0x07A: 0x092}.get(t, t) if sand else t

        def cliff_tile(self, x, y):
            same = lambda dx, dy: (x + dx, y + dy) in self.cliff or (x + dx, y + dy) in self.rock or not 0 <= x + dx < self.width
            if (x, y + 1) in self.cliff:
                return 0x07C
            left, right = same(-1, 0) or (x - 1, y) in self.fixed, same(1, 0) or (x + 1, y) in self.fixed
            return 0x079 if left and right else 0x078 if right else 0x07A if left else 0x079

        def patch(self, g, x, y):
            c = g[y][x]
            nine = self.nine[c]
            if (x, y) in self.roads:
                out = lambda dx, dy: 0 <= x + dx < self.width and 0 <= y + dy < self.height and (x + dx, y + dy) not in self.roads
                nine = ROAD if nine is CREAM else nine
            else:
                out = lambda dx, dy: self.at(g, x + dx, y + dy) != c and (x + dx, y + dy) not in self.fixed
            row = 0 if out(0, -1) else 2 if out(0, 1) and not (nine is PORT and self.at(g, x, y + 1) == WATER) else 1
            col = 0 if out(-1, 0) else 2 if out(1, 0) else 1
            return nine[row * 3 + col]

        def pool(self, g, x, y):
            dry = lambda dx, dy: self.at(g, x + dx, y + dy) != SHOAL
            t = {(1, 0, 0, 1): 0x18D, (1, 0, 1, 0): 0x18E, (0, 1, 0, 1): 0x185, (0, 1, 1, 0): 0x186, (0, 1, 0, 0): 0x196, (1, 0, 0, 0): 0x1A6,
                 (0, 0, 0, 1): 0x19D, (0, 0, 1, 0): 0x19F}.get((dry(0, -1), dry(0, 1), dry(-1, 0), dry(1, 0)))
            return t or next((m for m, dx, dy in ((0x195, 1, 1), (0x197, -1, 1), (0x1A5, 1, -1), (0x1A7, -1, -1)) if dry(dx, dy)), 0x19E)
    return Land
