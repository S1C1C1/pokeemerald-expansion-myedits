"""Painters for places you walk through: rock caves and forest mazes.

A Maze is a coarse grid of rooms joined by a random tree of passages (same seed, same map), so there is always
one way through and plenty of dead ends. Cave turns it into rock from Hoenn's cave tileset, wood() into trees.
"""
import random
from collections import deque

SOLID, LOW = 1 << 10, 3 << 12
FLOOR, ROCK, POOL, SAND, ICE, RIM = ".", "#", "~", ",", "=", "_"
# corners and edges of a block of rock, then its inner corners: floor to the south-east, south-west, and north
SETS = {
    "brown": dict(nine=(0x208, 0x209, 0x20A, 0x210, 0x211, 0x212, 0x218, 0x219, 0x21A), se=0x21B, sw=0x21C, n=0x223, floor=0x201, bare=0x211,
                  exit=0x207, glow=0x259, down=0x23F, up=(0x20F, 0x216), stones=(0x202, 0x203)),
    "grey": dict(nine=(0x2E8, 0x2E9, 0x2EA, 0x2F0, 0x2F1, 0x2F2, 0x2F8, 0x2F9, 0x2FA), se=0x2EB, sw=0x2EC, n=0x2F3, floor=0x2F5, bare=0x2F1,
                 exit=0x2F6, glow=0x2E6, down=0x23F, up=None, stones=(0x2ED, 0x2EE)),
    "ice": dict(nine=(0x378, 0x379, 0x37A, 0x380, 0x381, 0x382, 0x388, 0x389, 0x38A), se=0x37B, sw=0x37C, n=0x383, floor=0x38E, bare=0x385,
                exit=0x386, glow=0x339, down=0x38B, up=(0x377, 0x37F), stones=(0x37D, 0x37E)),
}
CROSS = ((0, 1), (0, -1), (1, 0), (-1, 0))


class Maze:
    def __init__(self, seed, cols, rows, cw, ch, start, end, loops=0, step=1, size=((4, 7), (4, 6)), hall=2, edge=2, halls=()):
        self.r = r = random.Random(seed)
        self.cols, self.rows, self.start, self.end = cols, rows, start, end
        self.w, self.h = cols * cw + 2 * edge, rows * ch + 2 * edge
        self.links = set()
        seen, stack = {start}, [start]
        while stack:
            c = stack[-1]
            near = [n for n in self.beside(c) if n not in seen]
            if not near:
                stack.pop()
                continue
            n = r.choice(near)
            self.links |= {(c, n), (n, c)}
            seen.add(n)
            stack.append(n)
        for _ in range(loops):
            c = r.choice(sorted(seen))
            n = r.choice(self.beside(c))
            self.links |= {(c, n), (n, c)}
        self.route = self.way(start, end)
        self.open, self.rooms = set(), {}
        even = lambda v: v // step * step
        for c in sorted(seen):
            x0, y0 = edge + c[0] * cw, edge + c[1] * ch
            mx, my = even(x0 + cw // 2 - 1), even(y0 + ch // 2 - 1)      # the middle, two by two, is always open
            room = set()
            for _ in range(1 if c in halls else 2):
                w, h = even(r.randint(*size[0])), even(r.randint(*size[1]))
                lo, hi = max(x0 + 1, mx + 2 - w), min(mx, x0 + cw - 1 - w)
                x = even(r.randint(min(lo, hi), hi)) if hi >= x0 + 1 else x0 + step
                lo, hi = max(y0 + 1, my + 2 - h), min(my, y0 + ch - 1 - h)
                y = even(r.randint(min(lo, hi), hi)) if hi >= y0 + 1 else y0 + step
                x, y = max(x, x0 + step), max(y, y0 + step)
                room |= {(i, j) for i in range(x, x + w) for j in range(y, y + h)}
            room |= {(mx + i, my + j) for i in (0, 1) for j in (0, 1)}
            self.rooms[c] = room
            self.open |= room
            self.middle = getattr(self, "middle", {})
            self.middle[c] = (mx, my)
        self.hall = set()
        for a, b in sorted(self.links):
            if a < b:
                (ax, ay), (bx, by) = self.middle[a], self.middle[b]
                self.hall |= {(i, j) for i in range(min(ax, bx), max(ax, bx) + hall) for j in range(min(ay, by), max(ay, by) + hall)}
        self.open |= self.hall
        self.ends = [c for c in sorted(seen) if c not in (start, end) and sum(1 for a, _ in self.links if a == c) == 1]

    def beside(self, c):
        return [n for n in ((c[0] + dx, c[1] + dy) for dx, dy in CROSS) if 0 <= n[0] < self.cols and 0 <= n[1] < self.rows]

    def way(self, a, b):
        back, todo = {a: None}, deque([a])
        while todo:
            c = todo.popleft()
            for n in self.beside(c):
                if (c, n) in self.links and n not in back:
                    back[n] = c
                    todo.append(n)
        out = [b]
        while back[out[-1]]:
            out.append(back[out[-1]])
        return out[::-1]


def inside(room, w, h, gap=1):
    """Places where a w x h patch fits in a room with floor all around it."""
    return [(x, y) for x, y in sorted(room)
            if all((x + i, y + j) in room for i in range(-gap, w + gap) for j in range(-gap, h + gap))]


class Cave:
    """rows of rock and floor; `spots` holds the ways in and out and the places for items."""
    def __init__(self, name, maze, style, exits=(), ups=(), downs=(), pools=0, sand=0, ice=0, stones=0, gems=(), keep=()):
        self.name, self.maze, self.style = name, maze, SETS[style]
        self.width, self.height = maze.w, maze.h + 2
        r, m = maze.r, maze
        thin = True
        while thin:         # rock needs two tiles; a single one between a room and its passage falls away
            thin = {(x, y) for x in range(1, self.width - 1) for y in range(1, m.h - 1) if (x, y) not in m.open
                    and ({(x - 1, y), (x + 1, y)} <= m.open or {(x, y - 1), (x, y + 1)} <= m.open)}
            m.open |= thin
            m.hall |= thin
        self.cell = {p: FLOOR for p in m.open}
        self.fixed, self.spots, self.busy = {}, {}, set()
        for i, c in enumerate(exits):               # a passage down to a lit way out at the foot of the room
            x, y = m.middle[c]
            while any((x + d, y + 1) in self.cell for d in (0, 1)):
                y += 1
            x = next(v for v in (x, x + 1) if (v, y) in self.cell)
            self.fixed[x, y] = self.style["exit"] | LOW
            self.fixed[x, y + 1] = self.style["glow"] | SOLID
            self.spots["exit%d" % i] = (x, y)
            self.busy |= {(x + a, y - b) for a in (-1, 0, 1) for b in (0, 1, 2)}
        for i, c in enumerate(ups):                 # a ladder against the rock face
            x, y = next((x, y) for x, y in sorted(m.rooms[c], key=lambda p: (p[1], abs(p[0] - m.middle[c][0])))
                        if all((x + d, y) in self.cell and (x + d, y - 1) not in self.cell for d in (-1, 0, 1)) and (x, y + 1) in self.cell)
            top, foot = self.style["up"] or SETS["brown"]["up"]
            if self.style["up"]:
                self.fixed[x, y - 1] = top | SOLID
                self.fixed[x, y] = foot | LOW
            else:
                self.fixed[x, y] = 0x23D | LOW
            self.spots["up%d" % i] = (x, y)
            self.busy |= {(x + a, y + b) for a in (-1, 0, 1) for b in (0, 1, 2)}
        for i, c in enumerate(downs):
            x, y = r.choice([p for p in sorted(m.rooms[c]) if all((p[0] + a, p[1] + b) in self.cell and (p[0] + a, p[1] + b) not in self.busy for a in (-1, 0, 1) for b in (-1, 0, 1))])
            self.fixed[x, y] = self.style["down"] | LOW
            self.spots["down%d" % i] = (x, y)
            self.busy |= {(x + a, y + b) for a in (-1, 0, 1) for b in (-1, 0, 1)}
        rooms = [c for c in sorted(m.rooms) if c not in keep]
        for cls, n, sizes in ((POOL, pools, ((5, 3), (4, 3), (3, 3), (4, 2))), (ICE, ice, ((4, 3), (3, 3), (5, 2))), (SAND, sand, ((4, 3), (3, 3)))):
            for c in r.sample(rooms, len(rooms)):
                if not n:
                    break
                w, h = r.choice(sizes)
                body = h + (cls == POOL)            # lava ends in a rim of stone
                fit = [(x, y) for x, y in inside(m.rooms[c] | m.hall, w, body) if not {(x + i, y + j) for i in range(-1, w + 1) for j in range(-1, body + 1)} & self.busy
                       and (x, y) in m.rooms[c]]
                if not fit:
                    continue
                x, y = r.choice(fit)
                patch = {(x + i, y + j) for i in range(w) for j in range(h)}
                self.cell.update({p: cls for p in patch})
                if cls == POOL:
                    self.cell.update({(x + i, y + h): RIM for i in range(w)})
                self.busy |= {(x + i, y + j) for i in range(-1, w + 1) for j in range(-1, body + 1)}
                n -= 1
        for kinds, n in ((self.style["stones"], stones), *gems):
            free = [p for p in sorted(m.open) if p not in self.busy and self.cell[p] == FLOOR and p not in self.fixed and self.nook(p)]
            for p in r.sample(free, len(free)):
                if not n:
                    break
                if self.nook(p) and p not in self.busy:
                    self.fixed[p] = r.choice(kinds) | SOLID
                    n -= 1
        for i, c in enumerate(m.ends):              # dead ends are worth the walk
            free = [p for p in sorted(m.rooms[c]) if p not in self.busy and p not in self.fixed and self.cell[p] in (FLOOR, SAND) and self.nook(p)]
            if free:
                p = max(free, key=lambda p: abs(p[0] - m.middle[c][0]) + abs(p[1] - m.middle[c][1]))
                self.spots["item%d" % len([k for k in self.spots if k.startswith("item")])] = p
                self.busy.add(p)

    def walk(self, p):
        return self.cell.get(p) in (FLOOR, SAND, ICE) and not self.fixed.get(p, 0) & SOLID

    def nook(self, p):
        """Can this tile be blocked without closing a passage?"""
        ring = [(p[0] + a, p[1] + b) for a, b in ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0))]
        on = [self.walk(q) for q in ring]
        return sum(on) >= 5 and sum(1 for i in range(8) if on[i] and not on[i - 1]) == 1

    def blocks(self):
        s, out = self.style, []
        at = lambda x, y: self.cell.get((x, y), ROCK)
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) in self.fixed:
                    out.append(self.fixed[x, y])
                    continue
                c = at(x, y)
                near = lambda kind: [at(x + a, y + b) == kind for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))]
                if c == ROCK:
                    low = lambda a, b: at(x + a, y + b) != ROCK
                    n, d, w, e = low(0, -1), low(0, 1), low(-1, 0), low(1, 0)
                    assert not (n and d or w and e), "%s: rock too thin at %d,%d" % (self.name, x, y)
                    if n or d or w or e:
                        t = s["nine"][(0 if n else 6 if d else 3) + (0 if w else 2 if e else 1)]
                    else:
                        t = s["se"] if low(1, 1) else s["sw"] if low(-1, 1) else s["n"] if low(-1, -1) or low(1, -1) else s["nine"][4]
                    out.append(t | SOLID)
                elif c == FLOOR:
                    out.append(s["floor"] | LOW)
                elif c == RIM:
                    out.append(s["nine"][1] | SOLID)
                elif c == ICE:
                    out.append(0x38D | LOW)
                elif c == POOL:
                    n, d, w, e = near(POOL)
                    t = (0x365 if not w else 0x367 if not e else 0x366) if not n else 0x371 if not w else 0x370 if not e else 0x364 if (x * 7 + y * 5) % 3 else 0x35F
                    out.append(t | SOLID)
                else:
                    n, d, w, e = near(SAND)
                    out.append((0x298, 0x299, 0x29A, 0x2A0, 0x2A1, 0x2A2, 0x2A8, 0x2A9, 0x2AA)[(0 if not n else 6 if not d else 3) + (0 if not w else 2 if not e else 1)] | LOW)
        return out

    @property
    def border(self):
        return self.style["nine"][4] | SOLID


# --------------------------------------------------------------------------- forests
def wood(name, maze, south, north, path=None, ponds=0, tall=0, thin=0, stones=0, flowers=0):
    """A forest between two gaps in the trees: `south` and `north` are the rooms they open into."""
    from autotile import GRASS, TALL, TREE, WATER
    from terrain import THIN, land_class
    r = maze.r
    m = land_class()(name, maze.w, maze.h, TREE)
    m.maze = maze
    walk = set(maze.open)
    sx, sy = maze.middle[south]
    nx, ny = maze.middle[north]
    walk |= {(sx + i, y) for i in (0, 1) for y in range(sy, maze.h)} | {(nx + i, y) for i in (0, 1) for y in range(0, ny + 2)}
    for x, y in walk:
        m.grid[y][x] = GRASS
    busy = {(x + i, y) for x in (sx, nx) for i in (0, 1) for y in list(range(0, 6)) + list(range(maze.h - 6, maze.h)) if (x + i, y) in walk}
    road = {(sx + i, y) for i in (0, 1) for y in range(sy, maze.h)} | {(nx + i, y) for i in (0, 1) for y in range(0, ny + 2)}
    for a, b in zip(maze.route, maze.route[1:]):
        (ax, ay), (bx, by) = maze.middle[a], maze.middle[b]
        road |= {(i, j) for i in range(min(ax, bx), max(ax, bx) + 2) for j in range(min(ay, by), max(ay, by) + 2)}
    if path:
        for x, y in road:
            m.grid[y][x] = path
    m.spots["south"], m.spots["north"] = (sx, maze.h - 2), (nx, 1)
    shut = set()

    def nook(cells):
        """Closing these tiles must leave the ground around them in one piece."""
        rim = {(x + i, y + j) for x, y in cells for i in (-1, 0, 1) for j in (-1, 0, 1)} - set(cells)
        rim = {p for p in rim if p in walk and p not in shut}
        if not rim:
            return False
        seen, todo = {min(rim)}, [min(rim)]
        while todo:
            x, y = todo.pop()
            for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if p in rim and p not in seen:
                    seen.add(p)
                    todo.append(p)
        return seen == rim

    def put(w, h, n, gap, do, rooms=None):
        names = rooms or sorted(maze.rooms)
        for c in r.sample(names, len(names)) * 3:
            if n <= 0:
                return
            fit = [(x, y) for x, y in sorted(maze.rooms[c]) if all((x + i, y + j) in walk and (x + i, y + j) not in road | busy | shut for i in range(-gap, w + gap) for j in range(-gap, h + gap))]
            fit = [p for p in fit if nook([(p[0] + i, p[1] + j) for i in range(w) for j in range(h)])]
            if fit:
                x, y = r.choice(fit)
                do(x, y, w, h)
                shut.update((x + i, y + j) for i in range(-(gap > 0), w + (gap > 0)) for j in range(-(gap > 0), h + (gap > 0)))
                n -= 1
    items = 0
    for c in maze.ends:
        free = [p for p in sorted(maze.rooms[c]) if p not in road | busy and nook([p])]
        if free:
            p = max(free, key=lambda p: abs(p[0] - maze.middle[c][0]) + abs(p[1] - maze.middle[c][1]))
            m.spots["item%d" % items] = p
            items += 1
            busy.add(p)
    put(4, 3, ponds, 1, lambda *a: m.fill(*a, WATER))
    put(1, 3, thin, 0, lambda *a: m.fill(*a, THIN))
    put(1, 1, stones, 0, lambda x, y, w, h: m.stones((x, y)))
    for c in r.sample(sorted(maze.rooms), len(maze.rooms)) * 2:
        if tall <= 0:
            break
        x, y = min(maze.rooms[c])
        w, h = r.choice(((4, 3), (6, 3), (3, 5), (5, 4)))
        cells = [(i, j) for i in range(x, x + w) for j in range(y, y + h)] if tall % 2 else [(i, j) for i in range(x + 2, x + 2 + w) for j in range(y + 2, y + 2 + h)]
        cells = {p for p in cells if p in maze.rooms[c] and p not in road | busy | shut and m.grid[p[1]][p[0]] == GRASS}
        # only blocks at least two by two look like grass
        cells = {p for p in cells if any({(p[0] + i, p[1] + j), (p[0] + i, p[1]), (p[0], p[1] + j)} <= cells for i in (-1, 1) for j in (-1, 1))}
        if len(cells) >= 6:
            for i, j in cells:
                m.grid[j][i] = TALL
            tall -= 1
    put(2, 2, flowers, 0, lambda *a: m.flowers(a))
    full = m.blocks

    def blocks(tiler):
        """Trees and plain grass look the way they do in a wood without paths and ponds; next to those the
        tiler would mix in pieces of thin trees."""
        out, grid, fixed = full(tiler), m.grid, m.fixed
        m.grid, m.fixed = [[TREE if c == TREE else GRASS for c in row] for row in grid], {}
        clean = full(tiler)
        m.grid, m.fixed = grid, fixed
        thin = lambda x, y: any(0 <= x + i < m.width and 0 <= y + j < m.height and grid[y + j][x + i] == THIN for i, j in CROSS)
        return [clean[y * m.width + x] if (x, y) not in fixed and (grid[y][x] == TREE or grid[y][x] == GRASS and not thin(x, y)) else out[y * m.width + x]
                for y in range(m.height) for x in range(m.width)]
    m.blocks = blocks
    return m


# --------------------------------------------------------------------------- finding room for people
WALK_ON = {0x00, 0x08, 0x21, 0x2F}          # plain ground, cave floor, sand
OPEN_SEA = {0x10, 0x11, 0x12, 0x15}
FACING = {(0, 1): "MOVEMENT_TYPE_FACE_DOWN", (0, -1): "MOVEMENT_TYPE_FACE_UP", (-1, 0): "MOVEMENT_TYPE_FACE_LEFT", (1, 0): "MOVEMENT_TYPE_FACE_RIGHT"}


def people(words, w, h, behave, taken, avoid, count, starts, seed, swim=False, crowd=11, gap=3, ground=WALK_ON):
    """Finds `count` places for trainers, nearest to the entrance first: (x, y, facing, sight).

    taken: tiles with somebody or something on them; avoid: warps, triggers and signs, which stay clear.
    Nobody stands in a passage, and no screen gets more than `crowd` things to draw."""
    r = random.Random(seed)
    word = lambda p: words[p[1] * w + p[0]]
    here = lambda p: 0 <= p[0] < w and 0 <= p[1] < h
    wet = lambda p: behave(word(p) & 0x3FF) in OPEN_SEA
    solid = lambda p: not here(p) or word(p) >> 10 & 3
    taken = set(taken)

    def free(p):
        return not solid(p) and wet(p) == swim and p not in taken
    dist, todo = {p: 0 for p in starts}, deque(starts)
    while todo:
        p = todo.popleft()
        for a, b in CROSS:
            q = p[0] + a, p[1] + b
            if q in dist or solid(q) or q in taken:
                continue
            e, f = word(p) >> 12, word(q) >> 12
            if e != f and 0 not in (e, f) and 15 not in (e, f) and not (swim and wet(p) != wet(q)):
                continue
            if wet(q) and not swim:
                continue
            dist[q] = dist[p] + 1
            todo.append(q)

    def ring(p):
        on = [free((p[0] + a, p[1] + b)) and (p[0] + a, p[1] + b) in dist for a, b in ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0))]
        return sum(on) >= 5 and sum(1 for i in range(8) if on[i] and not on[i - 1]) <= 1

    def view(p):
        best = []
        for d in FACING:
            n, q = 0, (p[0] + d[0], p[1] + d[1])
            while n < 4 and free(q) and q in dist and (word(q) >> 12 == word(p) >> 12):
                n, q = n + 1, (q[0] + d[0], q[1] + d[1])
            best.append((min(n, 3), r.random(), d, n))
        return max(best)
    rim = 2 if w >= 24 else 0       # nobody stands at the very edge of a map
    pool = [p for p in sorted(dist) if rim <= p[0] < w - rim and rim <= p[1] < h - rim and free(p) and dist[p] > 4 and (swim or behave(word(p) & 0x3FF) in ground)
            and all(abs(p[0] - q[0]) + abs(p[1] - q[1]) > 2 for q in avoid) and ring(p)]
    got = []
    mass = lambda p: sum(1 for q in taken if abs(p[0] - q[0]) <= 9 and abs(p[1] - q[1]) <= 7)
    crowded = lambda p: any(mass(q) >= crowd for q in list(taken) if abs(p[0] - q[0]) <= 9 and abs(p[1] - q[1]) <= 7) or mass(p) >= crowd
    while len(got) < count:
        near = lambda p: min((abs(p[0] - q[0]) + abs(p[1] - q[1]) for q in taken), default=20)
        some = [p for p in r.sample(pool, min(len(pool), 260)) if near(p) >= gap and not crowded(p) and ring(p)]
        some = [(min(near(p), 9) - mass(p) * .6 + min(view(p)[0], 3), r.random(), p) for p in some]
        some = [s for s in some if view(s[2])[0] >= 2]
        if not some:
            break
        p = max(some)[2]
        got.append(p)
        taken.add(p)
    out = []
    for p in sorted(got, key=lambda p: dist[p]):
        _, _, d, n = view(p)
        out.append((p[0], p[1], FACING[d], max(2, min(n, 4))))
    return out
