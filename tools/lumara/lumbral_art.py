"""Draws Lumbral, Lumara's legendary: a lantern eel coiled around the light it swallowed.

Run by hand; the results in graphics/pokemon/lumbral are committed. Everything is drawn from curves,
so the battle, icon and map sprites share one design.
"""
import os
import wave

import numpy as np
from PIL import Image

from mapdata import ROOT

ICON_PAL = 3
ICON_MAP = [0, 15, 15, 4, 4, 5, 2, 3, 15, 7, 7, 8, 13, 11, 3, 8]
OUT = os.path.join(ROOT, "graphics/pokemon/lumbral")
K = (16, 16, 32)
NAMES = ["back", "ink", "b1", "b2", "b3", "b4", "cream1", "cream2", "fin1", "fin2", "fin3", "gold1", "gold2", "gold3", "white", "eye"]
NORMAL = [(152, 208, 160), K, (24, 40, 72), (32, 64, 104), (48, 96, 136), (96, 152, 176), (152, 168, 192), (216, 224, 232),
          (88, 40, 104), (152, 72, 152), (224, 136, 184), (200, 112, 32), (248, 184, 56), (255, 232, 136), (255, 255, 255), (232, 64, 88)]
# shiny: a pale dawn-coloured eel with a blue flame
SHINY = [(152, 208, 160), K, (96, 72, 104), (152, 112, 136), (208, 168, 176), (240, 216, 208), (184, 152, 120), (248, 232, 192),
         (24, 80, 112), (48, 144, 160), (136, 216, 200), (40, 88, 192), (72, 160, 240), (176, 232, 255), (255, 255, 255), (224, 152, 24)]
IDX = {n: i for i, n in enumerate(NAMES)}
BODY = [IDX[n] for n in ("b1", "b2", "b3", "b4")]
FIN = [IDX[n] for n in ("fin1", "fin2", "fin3")]


def spline(points, n=700):
    """Catmull-Rom through (x, y, radius) points."""
    p = np.array(points, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    seg = len(p) - 3
    for i in range(seg):
        t = np.linspace(0, 1, n // seg, endpoint=False)[:, None]
        a, b, c, d = p[i:i + 4]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out)


class Art:
    def __init__(self, w, h, scale=1.0, dx=0.0, dy=0.0, ink=1.0):
        self.a = np.zeros((h, w), int)
        self.s, self.dx, self.dy, self.ink = scale, dx, dy, ink
        ys, xs = np.mgrid[0:h, 0:w]
        self.x, self.y = (xs + .5 - dx) / scale, (ys + .5 - dy) / scale

    def _outline(self, mask, fill):
        """Fills mask, with a one pixel ink rim just inside its edge."""
        m = np.pad(mask, 1)
        inner = m[1:-1, 1:-1] & m[:-2, 1:-1] & m[2:, 1:-1] & m[1:-1, :-2] & m[1:-1, 2:]
        self.a[mask] = np.where(inner, fill, IDX["ink"])[mask]

    def tube(self, pts, ramp=BODY, belly=None, lamps=()):
        c = spline(pts)
        tan = np.gradient(c[:, :2], axis=0)
        tan /= np.linalg.norm(tan, axis=1)[:, None] + 1e-9
        step = 60
        # draw in short overlapping pieces so that later parts pass in front of earlier ones
        d2 = (self.x[..., None] - c[:, 0]) ** 2 + (self.y[..., None] - c[:, 1]) ** 2
        r = c[:, 2] + .5 / self.s
        q = np.sqrt(d2) / r
        for lo in range(0, len(c), step):
            hi = min(len(c), lo + step + 25)
            k = q[..., lo:hi].argmin(-1) + lo
            near = np.take_along_axis(q, k[..., None], -1)[..., 0]
            mask = near <= 1
            ox, oy = (self.x - c[k, 0]) / r[k], (self.y - c[k, 1]) / r[k]
            side = ox * -tan[k, 1] + oy * tan[k, 0]
            lit = -.55 * ox - .75 * oy + .35 * np.sqrt(np.clip(1 - near ** 2, 0, 1))
            lv = np.digitize(lit, [-.35, .2, .72])
            fill = np.array(ramp)[np.minimum(lv, len(ramp) - 1)]
            if belly:
                on = side * belly > .38
                fill = np.where(on, np.where(lit > -.1, IDX["cream2"], IDX["cream1"]), fill)
            # the rim is ink only at the sides of the tube, not across it where two pieces meet
            rim = (near > 1 - 1.15 * self.ink / (r[k] * self.s)) & ((np.abs(side) > .5) | (k < 12) | (k > len(c) - 6))
            fill = np.where(rim, IDX["ink"], fill)
            self.a[mask] = fill[mask]
        for t, lit in lamps:
            i = int(t * (len(c) - 1))
            self.glow(c[i, 0] + tan[i, 1] * c[i, 2] * .25, c[i, 1] - tan[i, 0] * c[i, 2] * .25, 1.7 if lit else 1.3, lit)
        return c, tan

    def glow(self, x, y, r, lit=True):
        d = np.hypot(self.x - x, self.y - y)
        self.a[d <= r + .6 / self.s] = IDX["ink"] if not lit else IDX["gold1"]
        self.a[d <= r] = IDX["gold2"] if lit else IDX["b1"]
        self.a[d <= r * .5] = IDX["gold3"] if lit else IDX["b4"]

    def poly(self, pts, ramp, axis=None):
        """A flat shape. axis = (x0, y0, x1, y1) grades it from the first ramp colour to the last."""
        p = np.array(pts, float)
        inside = np.zeros_like(self.a, bool)
        j = len(p) - 1
        for i in range(len(p)):
            (xi, yi), (xj, yj) = p[i], p[j]
            cross = (yi > self.y) != (yj > self.y)
            inside ^= cross & (self.x < (xj - xi) * (self.y - yi) / (yj - yi + 1e-12) + xi)
            j = i
        if axis:
            x0, y0, x1, y1 = axis
            t = ((self.x - x0) * (x1 - x0) + (self.y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)
            fill = np.array(ramp)[np.clip((t * len(ramp)).astype(int), 0, len(ramp) - 1)]
        else:
            fill = np.full_like(self.a, ramp[0])
        self._outline(inside, fill)

    def sun(self, x, y, r, bright):
        """The swallowed light: an eclipsed disc with a flaming corona."""
        d, th = np.hypot(self.x - x, self.y - y), np.arctan2(self.y - y, self.x - x)
        flame = r * (1.28 + .2 * np.cos(8 * th + bright * .8) + .07 * np.cos(16 * th))
        self.a[d <= flame] = IDX["gold1"]
        self.a[d <= flame * .86] = IDX["gold2"]
        self.a[d <= r * .98] = IDX["gold3"]
        self.a[d <= r * .8] = IDX["white"]
        m = np.hypot(self.x - x - r * (.24 + .1 * bright), self.y - y - r * .16) <= r * .68
        self.a[m] = IDX["b1"]
        self.a[m & (np.hypot(self.x - x - r * .42, self.y - y - r * .3) <= r * .42)] = IDX["ink"]


def fins(art, c, tan, spans, side=-1, length=7.0):
    """Ragged veil fins along the outside of the coil."""
    for t0, t1, size in spans:
        i0, i1 = int(t0 * (len(c) - 1)), int(t1 * (len(c) - 1))
        n = lambda i: np.array([-tan[i, 1], tan[i, 0]]) * side
        mid = int(i0 + (i1 - i0) * .35)
        tip = c[mid, :2] + n(mid) * (c[mid, 2] + length * size) - tan[mid] * length * size * .9
        a, b = c[i0, :2] + n(i0) * c[i0, 2] * .4, c[i1, :2] + n(i1) * c[i1, 2] * .4
        q = c[i1, :2] + n(i1) * (c[i1, 2] + 1.0)
        art.poly([a, tip, (tip + q) / 2 - n(mid) * 1.2, q, b], FIN, (*c[mid, :2], *tip))


COIL = [(3, 13, .8), (4, 21, 1.8), (8, 32, 3.0), (11, 43, 4.2), (20, 53, 5.2), (33, 56.5, 5.8), (46, 52.5, 6.0), (54, 41, 6.0),
        (53, 27, 5.8), (44, 17, 5.6), (33, 14, 5.6), (24, 15, 5.4)]


def antenna(art, pts, lit=True):
    p = np.array([(x, y, .55 / art.s + .2) for x, y in pts])
    art.tube(p, [IDX["b3"]])
    art.glow(*pts[-1], 2.2, lit)


def head(art, open_=0.0):
    """Facing left, joined to the coil at about (24, 15)."""
    # crescent crest behind the skull
    art.poly([(25, 13), (28, 7), (28, 1), (34, 4.5), (36.5, 11), (34, 18), (29, 20)], FIN, (26, 13, 34, 4))
    art.poly([(21, 11), (22, 5), (19.5, .5), (26, 3), (28.5, 9), (27, 13)], FIN, (22, 11, 23, 1))
    # lower jaw
    j = 3.2 * open_
    art.poly([(24, 17), (14, 18 + j * .3), (6.5, 18.2 + j), (8.5, 21 + j), (16, 23 + j * .7), (25, 23)], [IDX["cream1"], IDX["cream2"]], (15, 25, 13, 17))
    if open_:
        art.poly([(8, 17.5), (20, 17), (18, 20 + j * .4), (9, 18.5 + j)], [IDX["fin1"]])
        art.poly([(9, 17), (10.5, 20.3), (12, 17)], [IDX["white"]])
    # skull and snout
    art.poly([(28, 10), (24, 7.2), (18, 7.2), (12.5, 10), (6, 13), (3.2, 16), (4.5, 18.6), (12, 18.8), (19, 20), (26, 22), (30, 18)], BODY, (18, 23, 14, 7.5))
    # cheek light, brow and eye
    d = np.hypot(art.x - 23.6, art.y - 16.2)
    art.a[d < 2.5], art.a[d < 1.8], art.a[d < .9] = IDX["ink"], IDX["gold2"], IDX["gold3"]
    e = (np.abs(art.x - 16) < 2.8) & (np.abs(art.y - 13 + (art.x - 16) * -.25) < 1.5)
    art.a[e] = IDX["ink"]
    e = (np.abs(art.x - 15.7) < 1.9) & (np.abs(art.y - 13.1 + (art.x - 16) * -.25) < .95)
    art.a[e] = IDX["gold3"]
    art.a[(np.abs(art.x - 15.5) < .55) & e] = IDX["eye"]
    art.a[(np.hypot(art.x - 6, art.y - 14.9) < .6)] = IDX["ink"]


def front(frame, w=64, h=64, **kw):
    art = Art(w, h, **kw)
    art.sun(32, 36, 9.5 + frame * .8, frame)
    c = spline(COIL)
    tan = np.gradient(c[:, :2], axis=0)
    tan /= np.linalg.norm(tan, axis=1)[:, None]
    fins(art, c, tan, [(.17, .30, .7), (.30, .43, .85), (.44, .56, .9), (.57, .69, 1), (.69, .81, 1.05), (.81, .91, .8)], side=1)
    art.poly([(4, 16), (0.5, 12), (.8, 3), (4, 8), (9, 4.5), (8, 12), (5, 17)], FIN, (4, 16, 5, 4))
    art.tube(COIL, belly=-1, lamps=[(t, l) for t, l in ((.33, 0), (.42, 1), (.51, 0), (.60, 1), (.69, 1), (.78, 0), (.87, 1))])
    antenna(art, [(20, 9), (15, 4.5), (9, 4), (6.5, 7.5 + frame)])
    head(art, frame)
    return art


def back(w=64, h=64, **kw):
    """From behind: the coil fills the foreground, the head looks away to the upper right."""
    art = Art(w, h, **kw)
    m = lambda pts: [(64 - x, y, *r) for x, y, *r in pts]
    coil = m(COIL)
    art.sun(32, 36, 9.5, 0)
    c = spline(coil)
    tan = np.gradient(c[:, :2], axis=0)
    tan /= np.linalg.norm(tan, axis=1)[:, None]
    antenna(art, m([(20, 9), (17.5, 3.5), (14, 3), (12.5, 6)]))
    # the far side of the head: snout, then skull and crest in front of it
    art.poly(m([(26, 9), (19, 7.5), (12, 10.5), (7, 14), (6, 17), (12, 18.5), (20, 20), (28, 20)]), BODY, (46, 22, 48, 8))
    fins(art, c, tan, [(.17, .30, .8), (.30, .43, .95), (.44, .56, 1), (.57, .69, 1.05), (.69, .81, 1.05), (.81, .91, .8)], side=-1)
    art.poly(m([(4, 16), (.5, 12), (.8, 3), (4, 8), (9, 4.5), (8, 12), (5, 17)]), FIN, (60, 16, 59, 4))
    art.tube(coil, lamps=[(t, l) for t, l in ((.33, 0), (.42, 1), (.51, 0), (.60, 1), (.69, 1), (.78, 0), (.87, 1))])
    art.poly(m([(29, 9), (24, 6.6), (18.5, 8), (17.5, 14), (20, 20), (27, 21), (32, 17)]), BODY, (38, 22, 42, 7))
    art.poly(m([(25, 14), (27, 7), (27, 0.5), (34, 4), (37, 11), (34, 18), (29, 20)]), FIN, (38, 14, 30, 3))
    art.poly(m([(20, 13), (21, 6), (18.5, .5), (25, 3), (28, 9), (26, 15)]), FIN, (42, 13, 41, 1))
    return art


def png(name, rows, pal, bits=4):
    a = np.vstack(rows)
    im = Image.fromarray(a.astype(np.uint8), "P")
    im.putpalette([v for c in pal for v in c])
    im.save(os.path.join(OUT, name), bits=bits)


def jasc(name, pal):
    open(os.path.join(OUT, name), "w", newline="").write("\r\n".join(["JASC-PAL", "0100", "16"] + ["%d %d %d" % c for c in pal]) + "\r\n")


def small(draw, up=0):
    """The 32x32 versions, moved up a pixel for the second step of the walk."""
    return draw(w=32, h=32, scale=.475, dx=.8, dy=1.6 - up)


def front_small(**kw):
    return front(0, **kw)


def icon_palette():
    lines = open(os.path.join(ROOT, "graphics/pokemon/icon_palettes/pal%d.pal" % ICON_PAL)).read().split("\n")[3:19]
    return [tuple(map(int, l.split())) for l in lines]


def icons():
    """Icons must use one of the game's shared palettes; ICON_MAP gives the entry for each colour."""
    return [np.array(ICON_MAP)[small(front_small, up).a] for up in (0, 1)], icon_palette()


def overworld():
    # facing down, up and left, two steps each
    return np.hstack([small(draw, up).a for draw in (front_small, back, front_small) for up in (0, 1)])


def footprint():
    """The wavy trail of a finless belly."""
    ys, xs = np.mgrid[0:16, 0:16]
    return (np.abs(xs - 7.5 - 4 * np.sin((ys - 1) * .8)) < 2.1).astype(int)


def cry():
    """A deep groan that slides upward, with a bell on top: a foghorn and a buoy."""
    rate, n = 13379, 17000
    t = np.arange(n) / rate
    rng = np.random.default_rng(7)
    f = 120 + 250 * np.exp(-((t - .28) / .16) ** 2) + 60 * np.exp(-((t - .85) / .25) ** 2)
    ph = 2 * np.pi * np.cumsum(f * (1 + .02 * np.sin(2 * np.pi * 23 * t))) / rate
    horn = sum(np.sin(k * ph + .3 * k) / k ** .8 for k in range(1, 11)) * (1 + .35 * np.sin(2 * np.pi * 41 * t))
    env = np.minimum(t / .03, 1) * np.exp(-np.maximum(t - .45, 0) * 2.6)
    bell = np.zeros(n)
    for at, base in ((.06, 1180), (.52, 1575)):
        u = np.maximum(t - at, 0)
        bell += (t >= at) * sum(a * np.sin(2 * np.pi * base * r * u) * np.exp(-u * d) for r, a, d in ((1, 1, 5), (1.51, .6, 7), (2.42, .5, 10)))
    breath = np.convolve(rng.normal(size=n), np.ones(5) / 5, "same") * np.exp(-((t - .2) / .2) ** 2)
    w = np.tanh(.55 * horn * env + .5 * bell + .5 * breath) * np.minimum((n / rate - t) / .08, 1)
    pcm = np.clip(128 + 118 * w / np.abs(w).max(), 0, 255).astype(np.uint8)
    with wave.open(os.path.join(ROOT, "sound/direct_sound_samples/cries/lumbral.wav"), "wb") as o:
        o.setnchannels(1), o.setsampwidth(1), o.setframerate(rate), o.writeframes(pcm.tobytes())


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    png("anim_front.png", [front(0).a, front(1).a], NORMAL)
    png("back.png", [back().a], NORMAL)
    rows, pal = icons()
    png("icon.png", rows, pal)
    png("overworld.png", [overworld()], NORMAL)
    png("footprint.png", [footprint()], [(255, 255, 255), (0, 0, 0)], 1)
    for name, pal in (("normal", NORMAL), ("shiny", SHINY), ("overworld_normal", NORMAL), ("overworld_shiny", SHINY)):
        jasc(name + ".pal", pal)
    cry()
