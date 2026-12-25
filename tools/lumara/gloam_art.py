"""Draws Team Gloam's outfits. Run by hand; the results are committed.

Faces, hands and poses start from existing trainer sprites. Hats, coats, gowns and masks are drawn here.
"""
import os
from collections import Counter

from PIL import Image, ImageDraw

from mapdata import ROOT

PICS = os.path.join(ROOT, "graphics/trainers/front_pics")
BACK = (115, 197, 164)
K = (0, 0, 0)
INK, DUSK, HAZE, MIST = (24, 24, 49), (49, 41, 90), (82, 74, 139), (131, 123, 189)
GOLD, BRASS = (255, 230, 139), (189, 148, 74)
ASH, SMOKE = (74, 74, 82), (123, 123, 131)
WHITE = (255, 255, 255)


class Canvas:
    def __init__(self, base, swap=None):
        im = Image.open(os.path.join(PICS, base + ".png"))
        p = im.getpalette()
        self.px = {}
        for y in range(64):
            for x in range(64):
                i = im.getpixel((x, y))
                if i:
                    c = tuple(p[i * 3:i * 3 + 3])
                    self.px[x, y] = (swap or {}).get(c, c)

    def erase(self, *poly):
        for q in self.region(poly):
            self.px.pop(q, None)

    @staticmethod
    def region(poly):
        m = Image.new("1", (64, 64))
        ImageDraw.Draw(m).polygon(poly, fill=1, outline=1)
        return {(x, y) for y in range(64) for x in range(64) if m.getpixel((x, y))}

    def cloth(self, poly, dark, mid, light, lit=2, shade=3, folds=()):
        """A piece of cloth: outlined, lit from the left, with darker fold lines."""
        r = self.region(poly)
        edge = {(x, y) for x, y in r if not {(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)} <= r}
        for x, y in r:
            if (x, y) in edge:
                c = K
            elif any((x - d, y) in edge for d in range(1, lit + 1)):
                c = light
            elif any((x + d, y) in edge for d in range(1, shade + 1)):
                c = dark
            else:
                c = mid
            self.px[x, y] = c
        for f in folds:
            for q in self.path(f):
                if q in r - edge:
                    self.px[q] = dark
        return r

    @staticmethod
    def path(pts):
        m = Image.new("1", (64, 64))
        ImageDraw.Draw(m).line(pts, fill=1)
        return [(x, y) for y in range(64) for x in range(64) if m.getpixel((x, y))]

    def line(self, c, *pts):
        for q in self.path(pts):
            self.px[q] = c

    def dots(self, c, *pts):
        for q in pts:
            self.px[q] = c

    def art(self, x, y, rows, key):
        for dy, row in enumerate(rows):
            for dx, ch in enumerate(row):
                if ch != ".":
                    self.px[x + dx, y + dy] = key[ch]

    def moon(self, x, y):
        self.art(x, y, [".gg.", "gb..", "gb..", "gbb.", ".gg."], {"g": GOLD, "b": BRASS})

    def save(self, name):
        self.px = {q: c for q, c in self.px.items() if 0 <= q[0] < 64 and 0 <= q[1] < 64}
        while len(set(self.px.values()) - {K}) > 14:    # merge the rarest colour into its nearest neighbour
            n = Counter(self.px.values())
            rare = min(set(n) - {K}, key=lambda c: (n[c], c))
            near = min(set(n) - {rare}, key=lambda c: (sum((a - b) ** 2 for a, b in zip(c, rare)), c))
            self.px = {q: near if c == rare else c for q, c in self.px.items()}
        cols = [BACK] + sorted(set(self.px.values()) - {K}, reverse=True) + [K]
        cols[-1:] = [K] * (17 - len(cols))
        im = Image.new("P", (64, 64), 0)
        im.putpalette([v for c in cols for v in c])
        for q, c in self.px.items():
            if 0 <= q[0] < 64 and 0 <= q[1] < 64:
                im.putpixel(q, cols.index(c, 1))
        im.save(os.path.join(PICS, name + ".png"), bits=4)


# the recoloured hoods, gloves and boots of the base sprites
MAGMA = {(222, 82, 98): HAZE, (189, 57, 74): DUSK, (139, 49, 65): INK, (82, 98, 148): MIST, (65, 74, 115): HAZE,
         (57, 57, 65): INK, (90, 90, 90): ASH, (123, 123, 123): SMOKE, (189, 189, 180): SMOKE}


def grunt_m():
    c = Canvas("magma_grunt_m", MAGMA)
    face = {q: v for q, v in c.px.items() if 24 <= q[0] <= 35 and 17 <= q[1] <= 23}
    c.erase((18, 0), (41, 0), (41, 16), (18, 16))
    # long coat, open at the front
    c.cloth([(24, 25), (40, 23), (43, 33), (51, 53), (44, 55), (36, 54), (34, 38), (31, 54), (22, 56), (14, 53), (23, 34)],
            DUSK, HAZE, MIST, folds=[[(26, 36), (19, 53)], [(41, 34), (47, 53)], [(29, 38), (26, 54)], [(38, 38), (41, 54)]])
    c.line(GOLD, (15, 52), (22, 54), (31, 52)), c.line(GOLD, (36, 52), (44, 53), (50, 51))
    c.line(K, (24, 34), (42, 33)), c.line(BRASS, (24, 35), (42, 34)), c.line(K, (24, 36), (42, 35))
    # candle-snuffer hat
    c.cloth([(20, 19), (24, 12), (30, 2), (37, 0), (40, 3), (36, 5), (38, 12), (42, 18), (37, 24), (22, 25)],
            DUSK, HAZE, MIST, folds=[[(33, 3), (31, 14)], [(36, 6), (38, 16)]])
    c.cloth([(18, 17), (24, 14), (37, 13), (44, 16), (44, 18), (37, 17), (24, 18), (18, 20)], INK, DUSK, HAZE, 1, 2)
    c.line(GOLD, (25, 13), (37, 12))
    c.px.update(face)
    c.line(K, (23, 19), (23, 23), (25, 25), (34, 25), (36, 23), (36, 19)), c.line(INK, (24, 17), (35, 17))
    c.moon(30, 27)
    c.save("gloam_grunt_m")


def grunt_f():
    c = Canvas("magma_grunt_f", MAGMA)
    face = {q: v for q, v in c.px.items() if 29 <= q[0] <= 37 and 11 <= q[1] <= 19}
    c.erase((25, 0), (46, 0), (46, 11), (25, 11))
    c.cloth([(28, 21), (41, 20), (41, 30), (49, 52), (42, 54), (36, 53), (29, 54), (19, 52), (28, 30)],
            DUSK, HAZE, MIST, folds=[[(30, 33), (24, 52)], [(34, 33), (33, 53)], [(38, 33), (43, 53)]])
    c.line(GOLD, (20, 51), (29, 52), (36, 51), (42, 52), (48, 50))
    c.line(K, (28, 30), (41, 30)), c.line(BRASS, (28, 31), (41, 31)), c.line(K, (28, 32), (41, 32))
    c.cloth([(26, 14), (29, 8), (33, 1), (30, 0), (38, 0), (41, 4), (41, 9), (44, 14), (42, 19), (38, 20), (28, 20), (26, 18)],
            DUSK, HAZE, MIST, folds=[[(37, 2), (38, 10)]])
    c.cloth([(23, 13), (29, 10), (39, 9), (47, 12), (47, 14), (39, 12), (29, 13), (23, 16)], INK, DUSK, HAZE, 1, 2)
    c.line(GOLD, (30, 9), (40, 8))
    c.px.update(face)
    c.moon(33, 22)
    c.save("gloam_grunt_f")


def corvin():
    c = Canvas("magma_admin", {**MAGMA, (222, 82, 98): ASH, (189, 57, 74): INK, (82, 98, 148): HAZE, (65, 74, 115): DUSK})
    c.erase((18, 0), (40, 0), (40, 9), (34, 7), (24, 10), (18, 13))
    # tail coat
    c.cloth([(29, 27), (39, 27), (41, 36), (49, 56), (43, 57), (38, 50), (35, 38), (31, 50), (25, 57), (20, 55), (28, 36)],
            INK, DUSK, HAZE, folds=[[(38, 36), (44, 54)], [(30, 38), (24, 55)]])
    c.line(BRASS, (35, 28), (35, 36)), c.dots(GOLD, (33, 30), (37, 30), (33, 33), (37, 33))
    # feather mantle: rows of overlapping feathers
    for y, xs, n in ((26, range(18, 48, 5), 9), (22, range(20, 46, 5), 8), (18, range(22, 44, 5), 7)):
        for x in xs:
            c.cloth([(x, y), (x + 5, y), (x + 5, y + n - 4), (x + 2, y + n), (x, y + n - 4)], INK, DUSK, HAZE, 1, 1)
    # swept hair and a beaked half mask
    c.cloth([(25, 12), (22, 7), (26, 7), (25, 2), (30, 4), (35, 0), (35, 3), (41, 3), (39, 7), (43, 11), (39, 13), (39, 17), (36, 16), (35, 9), (28, 9)],
            INK, ASH, SMOKE, 1, 2, folds=[[(30, 5), (33, 9)], [(35, 4), (37, 12)]])
    c.cloth([(26, 9), (36, 9), (36, 13), (31, 14), (27, 16), (21, 20), (23, 14)], (189, 189, 205), WHITE, WHITE, 1, 2)
    c.line(K, (28, 11), (30, 11)), c.line(K, (33, 11), (34, 11)), c.dots(GOLD, (29, 12), (33, 12)), c.dots(K, (28, 12), (30, 12), (34, 12))
    c.line(SMOKE, (24, 17), (27, 14))
    c.moon(33, 21)
    c.save("gloam_admin_m")


def vesper():
    c = Canvas("aqua_admin_f", {(139, 172, 213): MIST, (90, 131, 189): HAZE, (65, 90, 139): DUSK, (57, 57, 57): INK,
                                (213, 222, 230): WHITE, (255, 131, 41): (205, 213, 238), (189, 156, 90): SMOKE,
                                (238, 98, 41): (156, 164, 205), (180, 65, 41): (98, 98, 148)})
    keep = {q: v for q, v in c.px.items() if 31 <= q[0] <= 39 and 6 <= q[1] <= 14}
    arm = {q: v for q, v in c.px.items() if (22 if q[1] < 33 else 14) <= q[0] <= 30 and 17 <= q[1] <= 41 and q[0] < 31 - (q[1] - 17) * 0.35 and v in
           ((255, 222, 205), (238, 180, 148), (197, 139, 106), (106, 74, 74), K, DUSK, HAZE, WHITE, INK)}
    c.px = {}
    # cape lined with stars, standing collar
    c.cloth([(24, 13), (29, 17), (40, 17), (45, 11), (47, 20), (53, 40), (58, 58), (50, 60), (40, 58), (26, 58), (14, 59), (8, 56), (17, 36), (23, 20)],
            INK, INK, DUSK, 1, 2)
    for x, y in ((14, 50), (18, 43), (20, 54), (12, 55), (49, 36), (52, 47), (47, 53), (54, 55), (48, 44), (21, 33), (47, 26)):
        c.dots(GOLD, (x, y))
    for x, y in ((17, 49), (50, 41)):
        c.dots(GOLD, (x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
    # gown
    c.cloth([(30, 17), (39, 17), (39, 24), (37, 30), (41, 40), (47, 60), (40, 62), (30, 62), (21, 60), (29, 40), (32, 30), (29, 24)],
            DUSK, HAZE, MIST, folds=[[(33, 34), (28, 61)], [(36, 32), (36, 61)], [(38, 36), (42, 60)]])
    c.line(GOLD, (22, 59), (30, 61), (40, 61), (46, 59)), c.line(GOLD, (32, 30), (37, 30))
    c.line(K, (32, 31), (37, 31))
    c.px.update({q: v for q, v in arm.items() if not (q[0] > 27 and q[1] < 19)})
    # neck, with a gold choker
    skin = (255, 222, 205), (238, 180, 148), (197, 139, 106)
    for y in range(14, 19):
        c.line(skin[1], (33, y), (36, y)), c.dots(skin[0], (33, y)), c.dots(skin[2], (36, y)), c.dots(K, (32, y), (37, y))
    c.line(skin[1], (32, 18), (37, 18)), c.line(GOLD, (33, 16), (36, 16))
    # other arm, hand on hip, long glove
    c.cloth([(39, 18), (43, 20), (48, 27), (46, 30), (38, 32), (37, 29), (43, 27), (39, 23)], DUSK, HAZE, MIST, 1, 1)
    # hair up in a crescent-shaped bun, with a moon tiara
    P, Q, R = (205, 213, 238), (156, 164, 205), (98, 98, 148)
    c.cloth([(27, 13), (26, 6), (30, 1), (37, 0), (41, 3), (42, 9), (40, 14), (31, 15)], R, Q, P, 2, 1)
    c.cloth([(24, 7), (20, 4), (20, 0), (25, 0), (30, 2), (28, 5)], R, Q, P, 2, 1)
    c.px.update(keep)
    c.line(K, (30, 7), (30, 12)), c.line(P, (31, 6), (36, 4), (39, 6)), c.line(Q, (31, 7), (34, 6))
    c.moon(35, 1)
    c.save("gloam_admin_f")


def selwyn():
    c = Canvas("elite_four_drake", {(139, 131, 164): SMOKE, (106, 98, 123): ASH, (41, 49, 57): INK, (57, 65, 82): DUSK,
                                    (197, 197, 213): (205, 205, 222), (255, 222, 106): GOLD, (189, 156, 90): BRASS,
                                    (106, 131, 238): HAZE, (65, 106, 172): DUSK})
    head = {q: v for q, v in c.px.items() if q[1] <= 18 and 16 <= q[0] <= 33 and v not in (HAZE,)}
    boots = {q: v for q, v in c.px.items() if q[1] >= 54}
    c.px = dict(boots)
    # double-breasted greatcoat to the shins
    c.cloth([(17, 18), (33, 18), (37, 24), (36, 38), (42, 57), (33, 58), (26, 57), (18, 59), (9, 57), (14, 38), (13, 24)],
            INK, DUSK, HAZE, folds=[[(20, 38), (15, 57)], [(26, 34), (26, 56)], [(31, 38), (36, 57)]])
    c.line(GOLD, (10, 55), (18, 57), (26, 55), (33, 56), (41, 55))
    c.line(K, (14, 35), (36, 35)), c.line(BRASS, (14, 36), (36, 36)), c.line(K, (14, 37), (36, 37))
    for y in (23, 27, 31):
        c.dots(GOLD, (22, y), (28, y))
    c.dots(GOLD, (25, 36), (26, 36), (25, 35), (26, 35), (25, 37), (26, 37))
    # shoulder cape and high collar
    c.cloth([(16, 17), (34, 17), (40, 27), (31, 24), (25, 26), (19, 24), (10, 27)], DUSK, HAZE, MIST, 2, 2)
    c.line(GOLD, (11, 26), (19, 23), (25, 25), (31, 23), (39, 26))
    # left sleeve; right arm holds out an unlit lantern
    c.cloth([(10, 26), (15, 25), (15, 38), (10, 41), (7, 38)], INK, DUSK, HAZE, 1, 1)
    c.cloth([(8, 38), (13, 38), (13, 42), (9, 43)], ASH, WHITE, WHITE, 1, 1)
    c.cloth([(35, 24), (40, 25), (51, 28), (52, 33), (47, 34), (36, 31)], INK, DUSK, HAZE, 1, 2)
    c.cloth([(50, 28), (55, 28), (56, 32), (52, 34)], ASH, WHITE, WHITE, 1, 1)
    c.line(K, (53, 33), (49, 38)), c.line(K, (53, 33), (57, 38))
    c.cloth([(49, 38), (57, 38), (59, 42), (47, 42)], BRASS, BRASS, GOLD, 1, 2)
    c.cloth([(48, 42), (58, 42), (58, 53), (48, 53)], INK, INK, ASH, 1, 0)
    c.line(BRASS, (53, 43), (53, 52)), c.line(SMOKE, (50, 45), (50, 49))
    c.cloth([(46, 53), (60, 53), (59, 57), (47, 57)], BRASS, BRASS, GOLD, 1, 2)
    c.px.update(head)
    c.save("gloam_leader")


for f in (grunt_m, grunt_f, corvin, vesper, selwyn):
    f()


# --------------------------------------------------------------------------- walking sprites, 16x32, one shared palette
PEOPLE = os.path.join(ROOT, "graphics/object_events/pics/people/team_gloam")
KEY = {"s": (255, 213, 180), "n": (255, 197, 148), "t": (222, 148, 115), "b": (123, 65, 65), "I": INK, "D": DUSK, "H": HAZE,
       "M": MIST, "G": GOLD, "B": BRASS, "A": ASH, "S": (156, 164, 205), "P": (205, 213, 238), "W": WHITE, "K": K}

# Rows are 16 wide. The last row of a view stands on the ground line; feet are added per frame.
HAT_DOWN = """
.......KK.......
......KMDK......
......KHDK......
.....KMHDK......
.....KMHHDK.....
....KMHHHDK.....
....KMHHHHDK....
...KGGGGGGGGK...
..KDHHHHHHHHDK..
.KDDHHHHHHHHDDK.
.KKKIIIIIIIIKKK.
"""
HAT_LEFT = """
........KKK.....
.......KMDDK....
.......KHDKK....
......KMHDK.....
......KMHHDK....
.....KMHHHDK....
.....KMHHHHDK...
....KGGGGGGGK...
...KDHHHHHHHDK..
.KDDHHHHHHHHDDK.
.KKKIIIIIIIIKK..
"""
COAT_DOWN = """
..KMHHGBHHHHDK..
.KMHHHGHHHHHDDK.
.KtKHHGBHHHDKtK.
.KKKBBBBBBBBKKK.
..KMHHHDHHHDDK..
..KMHHHDHHHDDK..
.KMHHHHDHHHHDDK.
.KGGGGGGGGGGGGK.
"""
COAT_UP = """
..KMHHHHHHHHDK..
.KMHHHHHHHHHDDK.
.KtKHHHHHHHDKtK.
.KKKBBBBBBBBKKK.
..KMHDHHHDHDDK..
..KMHDHHHDHDDK..
.KMHHDHHHHDHDDK.
.KGGGGGGGGGGGGK.
"""
COAT_LEFT = """
....KMHHHHDK....
....KMMDHHDK....
....KMMDHHDK....
....KBttKBBK....
....KMKKHHDDK...
...KMHHDHHDDK...
...KMHHDHHHDDK..
...KGGGGGGGGGK..
"""
VIEWS = {
    "gloam_member_m": (HAT_DOWN + """
..KIsKssssKsIK..
..KInKssssKnIK..
..KDttnnnnttDK..
...KDKttttKDK...
""" + COAT_DOWN, HAT_DOWN + """
..KDHHHHHHHHDK..
..KDHHHHHHHHDK..
..KIDHHHHHHDIK..
...KIDDDDDDIK...
""" + COAT_UP, HAT_LEFT + """
...KsKssIHHDK...
...KsKsnIHHDK...
...KtnntIHDDK...
....KKttKDDK....
""" + COAT_LEFT),
    "gloam_member_f": (HAT_DOWN + """
.KMSsKssssKsMDK.
.KMSsKssssKsMDK.
.KMKtnnnnnntKDK.
.KMDKKttttKKMDK.
""" + COAT_DOWN.replace("..KMHHHDHHHDDK..", "..KMHHDHHDHDDK..").replace("KtKHHGBHHHDKtK", "KDtKHGBHHDKtDK"), HAT_DOWN + """
.KMMHMMMMHMMDK..
.KMHHMHHMHHMDK..
.KMHHMHHMHHMDK..
.KDMHHMHHMHDDK..
""" + COAT_UP.replace("..KMHHHHHHHHDK..", "..KMDHMHHMHDDK..", 1), HAT_LEFT + """
...KsKssMMMDK...
...KsKsnMHMMDK..
...KtnntMHHMDK..
....KKttKMHMDK..
""" + COAT_LEFT),
    "gloam_admin_m": ("""
......K..K......
...K.KAKKAK.K...
..KAKAAAAAAKAK..
..KSAAAAAAAAAK..
.KSAAAAAAAAAAIK.
..KAAAAAAAAAAK..
.KKAKKKKKKKKAKK.
..KIWWWWWWWWIK..
..KWKGWWWWGKWK..
..KIWKWWWWKWIK..
...KtKWWWKntK...
...KKttKKttKK...
..KHDIKGGKHDIK..
.KHDIHDGBDIHDIK.
KHDIHDIGGHDIHDIK
KDIHDIHDIHDIHDIK
.KKDIHDIHDIHDKK.
.KtKKIKKIKKIKtK.
.KKKDHDKKHDIKKK.
..KDHDIKKDHDIK..
..KDHDIKKDHDIK..
""", """
......K..K......
...K.KAKKAK.K...
..KAKAAAAAAKAK..
..KSAAAAAAAAAK..
.KSAAASAASAAAIK.
..KAASAASAAAIK..
.KKAAAAAAAAAIKK.
..KAAIAAAIAAIK..
..KAIAAIAAIAIK..
..KIAIAIAIAIIK..
...KIIAIIAIIK...
...KKIIKKIIKK...
..KHDIHDIHDIDK..
.KHDIHDIHDIHDIK.
KHDIHDIHDIHDIHDK
KDIHDIHDIHDIHDIK
.KKDIHDIHDIHDKK.
.KtKKIKKIKKIKtK.
.KKKDHDKKHDIKKK.
..KDHDIKKDHDIK..
..KDHDIKKDHDIK..
""", """
.......K..K.....
....KKKAKKAKK...
...KAAAAAAAAAK..
...KAAAAAAAAAAK.
..KSAAAAAAAAAK..
..KAAAAAAAAAAIK.
..KKKKKKAAAAAK..
..KWWWWKAAAAIKK.
..KKGWWKAAAIK...
.KWWKWWKAAAIK...
KWWKtnttKIIK....
.KK.KttKKKK.....
...KHDIHDIHDK...
..KHDIHDIHDIDK..
..KDIHDIHDIHDIK.
..KIHDIHDIHDIIK.
...KKIHDIHDIKK..
....KKtKKIKK....
....KDttDHIK....
....KDHDDHIK....
....KDHDDHIK....
"""),
    "gloam_admin_f": ("""
.....KKKKKK.....
....KPSSSSSK....
....KPSSSSSK....
...KKKGGGGKKK...
..KPSSGBGGSSSK..
.KPSSSSGBSSSSSK.
.KPSnnnGGnnnSSK.
.KPnsKssssKsnSK.
.KPnsKssssKsnSK.
.KSKnnssssnnKSK.
..KKKttnnttKKK..
.KDIKKGGGGKKIDK.
.KIIKHtnntDKIIK.
.KIKMHHHHHHDKIK.
KIIKtKMHHDKtKIIK
KIGKtKBBBBKtKIIK
KIIIKMHDHHDKIGIK
KIIKMHHDHHHDKIIK
KIGKMHHDHHHDKIIK
KIIKMHHDHHHDKGIK
.KKKGGGGGGGGKKK.
""", """
.....KKKKKK.....
....KPSSSSSK....
....KPSSSSSK....
...KKSSSSSSKK...
..KPSSSSSSSSSK..
.KPSSSSSSSSSSSK.
.KPSSPSSSPSSSSK.
.KPSSPSSSPSSSSK.
.KPSPSSSPSSSSSK.
.KSSPSSSPSSSSSK.
..KKSSSSSSSSKK..
.KDIKKKKKKKKIDK.
.KIIIIIIIIIIIIK.
.KIIIGIIIIIIIIK.
KDIIIIIIIIIGIIIK
KDIIIIIGIIIIIIIK
KDIGIIGGGIIIIIIK
KDIIIIIGIIIIGIIK
KDIIIIIIIIIIIIIK
KDIIGIIIIGIIIIIK
.KKKKKKKKKKKKKK.
""", """
.........KKKK...
........KPSSSK..
........KPSSSK..
....KKKKKKSSK...
...KGSSSSSSKKK..
..KGBPSSSSSSSK..
..KnnGPSSSSSSSK.
..KsKsnSSSSSSSK.
..KsKsnSSSSSSSK.
..KnsnnKSSSSSK..
...KKttKKSSKK...
.....KGGKIDK....
....KMHtKIIDK...
....KMttKIIIK...
....KMttKIGIK...
....KBttIIIIIK..
...KMHKKIIIIIK..
...KMHHDIIGIIK..
...KMHHDIIIIIIK.
..KMHHHDIIIIGIK.
..KGGGGGKKKKKK..
"""),
    "gloam_leader": ("""
.....KKKKKK.....
...KKWWWWWWKK...
..KWWWWGGWWWPK..
..KWWWGBBGWWPK..
..KPWWWGGWWPPK..
...KKGGGGGGKK...
..KIIIIIIIIIIK..
.KtKKKKKKKKKKtK.
.KtsKsnnnnsKstK.
.KKtnnWWWWnntKK.
...KnWWPPWWnK...
..KKWWWKKWWWKK..
.KMHHPWWWWPHHDK.
.KMHHHPWWPHHHDK.
KMHHHHHKKHHHHHDK
KGGGGGGKKGGGGGGK
.KDDKIGDDGIKDDK.
.KWKBBBGGBBBKWK.
.KKKIDDIIDDIKKK.
..KDDDDIIDDDIK..
.KDDDDDIIDDDDIK.
.KBBBBBBBBBBBBK.
""", """
.....KKKKKK.....
...KKWWWWWWKK...
..KWWWWWWWWWPK..
..KWWWWWWWWWPK..
..KPWWWWWWWPPK..
...KKGGGGGGKK...
..KIIIIIIIIIIK..
.KtKPPPPPPPPKtK.
.KtSPWPPWPPPStK.
.KKSPPWPPWPPSKK.
...KSPPPPPPSK...
..KKKSSSSSSKKK..
.KMHHKKKKKKHHDK.
.KMHHHHHHHHHHDK.
KMHHHHHHHHHHHHDK
KGGGGGGGGGGGGGGK
.KDDDIDDDDIDDDK.
.KWKBBBBBBBBKWK.
.KKKDIDDDDIDKKK.
..KDDIDDDDIDIK..
.KDDDIDDDDIDDIK.
.KBBBBBBBBBBBBK.
""", """
.....KKKKKK.....
...KKWWWWWWKK...
..KWWWWWWWWWPK..
..KGBWWWWWWWPK..
..KGGWWWWWWPPK..
...KGGGGGGGKK...
.KIIIIIKSPPK....
.KKKKKKtKPPPK...
...KsKsntKPPK...
...KnsnnttPSK...
..KWWWWtKKSK....
..KKWWWKKKKK....
....KMHHHHDK....
...KMHHHHHDDK...
...KMHHHHHHDK...
..KGGGGGGGGGGK..
....KDIDDDIK....
....KBIDKBBK....
....KDWWKDIK....
...KDDKKDDDIK...
...KDDDIDDDDIK..
...KBBBBBBBBBK..
"""),
}
# (both feet, left foot forward, right foot forward), two rows each
FRONT_FEET = [["...KIIKKKKIIK...", "...KKKK..KKKK..."], ["...KIIKKKKKKK...", "...KKKK........."], ["...KKKKKKKIIK...", ".........KKKK..."]]
SIDE_FEET = [["....KIIIIKK.....", "....KKKKKK......"], ["...KIIKKKIIK....", "...KKKK.KKKK...."], ["....KKIIIKK.....", "....KKKKKK......"]]


def rows(view):
    r = [l for l in view.split("\n") if l]
    assert all(len(l) == 16 for l in r), [l for l in r if len(l) != 16]
    return r


def walker(name, views):
    down, up, left = map(rows, views)
    # stand down, up, left; then two steps for each
    frames = [(down, FRONT_FEET, 0), (up, FRONT_FEET, 0), (left, SIDE_FEET, 0), (down, FRONT_FEET, 1), (down, FRONT_FEET, 2),
              (up, FRONT_FEET, 1), (up, FRONT_FEET, 2), (left, SIDE_FEET, 1), (left, SIDE_FEET, 2)]
    cols = [BACK] + list(KEY.values())
    im = Image.new("P", (144, 32), 0)
    im.putpalette([v for c in cols for v in c])
    for f, (body, feet, step) in enumerate(frames):
        body = body + feet[step]
        top = 30 - len(body) + (1 if step else 0)
        for y, row in enumerate(body):
            for x, ch in enumerate(row):
                if ch != ".":
                    im.putpixel((f * 16 + x, top + y), 1 + list(KEY).index(ch))
    im.save(os.path.join(PEOPLE, name + ".png"), bits=4)


os.makedirs(PEOPLE, exist_ok=True)
for name, views in VIEWS.items():
    walker(name, views)
pal = ["JASC-PAL", "0100", "16"] + ["%d %d %d" % c for c in [BACK] + list(KEY.values())]
open(os.path.join(ROOT, "graphics/object_events/palettes/npc_gloam.pal"), "w", newline="").write("\r\n".join(pal) + "\r\n")
