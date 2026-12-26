"""The outer isles: five islands south of the ferry routes that only SURF can reach. Used by lumara_gen.py.

  Blossom Isle   south of Route 203: a gardener's cottage and a hidden glade with a pond
  Tidepool Cay   south of Route 205: tide pools and a grotto with a pool inside
  Hollow Rock    south of Route 206: a miner's cave
  Wreck Reef     south of Route 207: a ship that ran aground on the night the lighthouse stayed dark
  Starfall Isle  south of Route 209: the crater of the star LUMBRAL swallowed

Blossom Isle and Hollow Rock touch, and so do Tidepool Cay and Wreck Reef. They open with the fifth badge
(SURF), Starfall Isle with the seventh (the ferry to Skyreach). Nothing in the story needs them.
A tide stone stands on each one; whoever has read all five gets a gift in Stonehaven's Pokémon Center.

Maps are painted with SHOAL as one more terrain class: shallow water you can walk in.
Little sandbanks on older maps (LANDINGS) hold an item each.
"""
from autotile import GRASS, SAND, TALL, TREE, WATER

SHOAL = "L"
W, H = 30, 38
D, U, L, R = ("MOVEMENT_TYPE_FACE_" + d for d in ("DOWN", "UP", "LEFT", "RIGHT"))
LOOK = "MOVEMENT_TYPE_LOOK_AROUND"
SWIM_M, SWIM_F = "OBJ_EVENT_GFX_SWIMMER_M", "OBJ_EVENT_GFX_SWIMMER_F"

# (key, class, pic, gender, music, team)
TRAINERS = [
    # Blossom Isle
    ("PETRA", "Swimmer F", "Swimmer F", "Female", "Swimmer", [("Goldeen", 32), ("Clauncher", 32), ("Mantyke", 33)]),
    ("CALLUM", "Swimmer M", "Swimmer M", "Male", "Swimmer", [("Psyduck", 32), ("Prinplup", 33)]),
    ("LINNEA", "Aroma Lady", "Aroma Lady", "Female", "Female", [("Pansage", 33), ("Spritzee", 33), ("Skiddo", 33), ("Slurpuff", 34)]),
    ("BRIAR", "Bug Catcher", "Bug Catcher", "Male", "Male", [("Shelmet", 32), ("Whirlipede", 32), ("Ledian", 32), ("Volbeat", 33)]),
    # Tidepool Cay
    ("ISLET", "Tuber F", "Tuber F", "Female", "Girl", [("Wishiwashi", 32), ("Lumineon", 33)]),
    ("RIPLEY", "Swimmer M", "Swimmer M", "Male", "Swimmer", [("Octillery", 33), ("Barraskewda", 34)]),
    ("SANDRA", "Swimmer F", "Swimmer F", "Female", "Swimmer", [("Omanyte", 33), ("Pelipper", 33), ("Kingler", 34)]),
    ("BRINE", "Fisherman", "Fisherman", "Male", "Hiker", [("Finneon", 33), ("Tirtouga", 33), ("Ludicolo", 34)]),
    # Hollow Rock
    ("SLATE", "Swimmer M", "Swimmer M", "Male", "Swimmer", [("Luvdisc", 34), ("Swanna", 35)]),
    ("FLINT", "Hiker", "Hiker", "Male", "Hiker", [("Hippopotas", 34), ("Dugtrio", 34), ("Gligar", 34), ("Crustle", 35)]),
    ("DELVE", "Ruin Maniac", "Ruin Maniac", "Male", "Hiker", [("Cufant", 35), ("Forretress", 35), ("Orthworm", 36)]),
    ("CRAG", "Hiker", "Hiker", "Male", "Hiker", [("Glimmet", 35), ("Marowak", 35), ("Camerupt", 36)]),
    # Wreck Reef
    ("NEREID", "Swimmer F", "Swimmer F", "Female", "Swimmer", [("Whiscash", 35), ("Mantine", 36)]),
    ("BOSUN", "Sailor", "Sailor", "Male", "Male", [("Primeape", 36), ("Breloom", 36), ("Crabominable", 37)]),
    ("KEEL", "Sailor", "Sailor", "Male", "Male", [("Crabrawler", 36), ("Pawmo", 36), ("Hitmontop", 37)]),
    ("HAUNT", "Hex Maniac", "Hex Maniac", "Female", "Suspicious", [("Phantump", 37), ("Sandygast", 37), ("Rotom", 38)]),
    # Starfall Isle
    ("SKYE", "Swimmer F", "Swimmer F", "Female", "Swimmer", [("Seel", 35), ("Seaking", 36)]),
    ("TORRENT", "Swimmer M", "Swimmer M", "Male", "Swimmer", [("Pyukumuku", 36), ("Corsola", 36), ("Cramorant", 37)]),
    ("ASTRA", "Psychic", "Psychic F", "Female", "Intense", [("Rabsca", 36), ("Bruxish", 36), ("Oranguru", 37)]),
    ("COMET", "Pokemaniac", "Pokemaniac", "Male", "Suspicious", [("Graveler", 37), ("Magcargo", 37), ("Piloswine", 38)]),
]

ISLES = ["BLOSSOM_ISLE", "TIDEPOOL_CAY", "HOLLOW_ROCK", "WRECK_REEF", "STARFALL_ISLE"]
SOUTH_OF = {203: "BLOSSOM_ISLE", 205: "TIDEPOOL_CAY", 206: "HOLLOW_ROCK", 207: "WRECK_REEF", 209: "STARFALL_ISLE"}
ITEMS = {   # every item ball of the outer isles: map constant -> [(item, x, y)]
    "BLOSSOM_ISLE": [("TM_GIGA_DRAIN", 25, 33)], "BLOSSOM_GLADE": [("BIG_ROOT", 16, 7)],
    "TIDEPOOL_CAY": [("BIG_PEARL", 5, 33)], "TIDEPOOL_GROTTO": [("RARE_CANDY", 7, 3)],
    "HOLLOW_ROCK": [("MAX_REVIVE", 23, 9)], "HOLLOW_ROCK_CAVE": [("STAR_PIECE", 6, 3), ("ULTRA_BALL", 2, 12)],
    "WRECK_REEF": [("HEART_SCALE", 22, 27)], "WRECK_REEF_CABINS": [("ETHER", 4, 12), ("MAX_POTION", 13, 5)],
    "STARFALL_ISLE": [("RARE_CANDY", 25, 29)], "STARFALL_CRATER": [("COMET_SHARD", 24, 8), ("MAX_ELIXIR", 3, 18)],
}
LANDINGS = {    # sandbanks on older maps: sand rectangle, item, where it lies
    "ROUTE201": ((5, 11, 2, 2), "HEART_SCALE", (5, 11)), "ROUTE202": ((33, 16, 3, 2), "PEARL", (34, 16)),
    "CORALPORT_CITY": ((13, 24, 4, 3), "BIG_PEARL", (14, 25)), "ROUTE205": ((13, 24, 4, 4), "RARE_CANDY", (14, 25)),
}


def item_flag(const, item):
    return "FLAG_ITEM_%s_%s" % (const, item)


FLAGS = (["FLAG_READ_TIDE_STONE_%d" % i for i in range(1, 6)] + ["FLAG_RECEIVED_TIDE_STONE_GIFT"]
         + ["FLAG_RECEIVED_TIDEPOOL_GIFT", "FLAG_RECEIVED_HOLLOW_ROCK_GIFT", "FLAG_RECEIVED_STARFALL_GIFT", "FLAG_RECEIVED_WRECK_GIFT"]
         + [item_flag(c, i[0]) for c, items in ITEMS.items() for i in items] + [item_flag(c, i[1]) for c, i in LANDINGS.items()])

SEA_MONS = ["LUVDISC", "SHELLDER", "STARYU", "CLAMPERL", "WISHIWASHI"]
FISH = ["LUVDISC", "SHELLDER", "LUVDISC", "STARYU", "SHELLDER", "WISHIWASHI", "CLAMPERL", "LUVDISC", "CLAMPERL", "STARYU"]
LAND = {    # map constant -> (lowest level, highest level, twelve land slots or None, water?)
    "BLOSSOM_ISLE": (28, 31, "PETILIL COTTONEE SKITTY PETILIL EXEGGCUTE SPRITZEE COTTONEE SUNKERN SKITTY SPRITZEE CLEFAIRY CLEFAIRY", True),
    "TIDEPOOL_CAY": (28, 31, None, True),
    "TIDEPOOL_GROTTO": (29, 32, "SHELMET CLEFAIRY SMEARGLE SHELMET CLEFAIRY SWIRLIX UNOWN SWIRLIX SMEARGLE MINCCINO DITTO DITTO", True),
    "HOLLOW_ROCK": (29, 32, None, True),
    "HOLLOW_ROCK_CAVE": (30, 33, "HELIOPTILE SHELMET UNOWN CLEFAIRY TADBULB HELIOPTILE SMEARGLE VULPIX TADBULB VULPIX DITTO PIKACHU", False),
    "WRECK_REEF": (31, 34, None, True),
    "WRECK_REEF_CABINS": (31, 34, "PHANTUMP SINISTEA POLTCHAGEIST PHANTUMP SINISTEA POLTCHAGEIST PUMPKABOO PUMPKABOO MINCCINO DITTO TADBULB UNOWN", False),
    "STARFALL_ISLE": (35, 38, "CLEFAIRY MUNNA MILCERY CLEFAIRY DELIBIRD MUNNA MILCERY APPLIN PIKACHU DELIBIRD CETODDLE CETODDLE", True),
    "STARFALL_CRATER": (36, 39, "CLEFAIRY UNOWN MUNNA CLEFAIRY UNOWN CLEFFA CETODDLE MUNNA CETODDLE DITTO SMEARGLE MILCERY", False),
}

# After the Lumara League every trainer out here wants one rematch a day. They fill the gap up to the leaders' rematches (Lv. 58+).
# isle -> level of the strongest, today's prize, {trainer: (team, weakest first; what they ask)}
REMATCHES = {
    "BLOSSOM_ISLE": (46, "PP_UP", {
        "PETRA": ("Luvdisc Lombre Lumineon Starmie", "You again! I've been practicing my kick. Battle me?"),
        "CALLUM": ("Shellder Staryu Pelipper Lanturn", "Lap forty! Want to race? No? Then how about a battle?"),
        "LINNEA": ("Cottonee Sunflora Bellossom Lilligant", "My garden's in full bloom now! Would you like to see?"),
        "BRIAR": ("Shelmet Karrablast Exeggutor Accelgor", "They grew up! All of them! Want to meet them?")}),
    "TIDEPOOL_CAY": (48, "PEARL_STRING", {
        "ISLET": ("Clamperl Corsola Lombre Wishiwashi", "WISHIWASHI came back, and it brought friends! Wanna play?"),
        "RIPLEY": ("Lombre Staryu Golduck Ludicolo", "The current's twice as strong today! Ready to go under?"),
        "SANDRA": ("Luvdisc Pelipper Shellder Milotic", "Mmm? Oh, it's you. One battle, and then back to floating?"),
        "BRINE": ("Shellder Whiscash Clamperl Cloyster", "I finally caught the big one! Care to see how big?")}),
    "HOLLOW_ROCK": (50, "NUGGET", {
        "SLATE": ("Lombre Staryu Lanturn Starmie", "The rock's humming again! It wants a battle! So do I!"),
        "FLINT": ("Slugma Graveler Magcargo Camerupt", "I dug a deeper hole and found a better team! Want a go?"),
        "DELVE": ("Unown Smeargle Baltoy Claydol", "The marks told me you'd come back! Shall we?"),
        "CRAG": ("Roggenrola Magcargo Boldore Gigalith", "Hmph. It got too quiet. Battle?")}),
    "WRECK_REEF": (52, "RARE_CANDY", {
        "NEREID": ("Luvdisc Clamperl Gorebyss Milotic", "The reef's still hungry! Are you brave enough to go again?"),
        "BOSUN": ("Lombre Staryu Pelipper Ludicolo", "This wreck's still taken! Want to fight me for it?"),
        "KEEL": ("Shellder Pelipper Wishiwashi Walrein", "Halt! Again! I still guard this deck! Have at you?"),
        "HAUNT": ("Phantump Sinistea Pumpkaboo Dusclops", "Knock, knock. It's a rematch. Will you let it in?")}),
    "STARFALL_ISLE": (56, "COMET_SHARD", {
        "SKYE": ("Luvdisc Staryu Lanturn Starmie", "The stars are out in the water again! One more battle under them?"),
        "TORRENT": ("Lombre Wishiwashi Golduck Gyarados", "I swam against the current all year! Want to test me?"),
        "ASTRA": ("Unown Clefairy Musharna Gardevoir", "I hear a new note in the crater. Shall we play it together?"),
        "COMET": ("Minccino Ditto Clefable Metang", "Something new fell from the sky! Want to battle it?")}),
}


def trainers():
    new = []
    for ace, _, foes in REMATCHES.values():
        for key, (team, _) in foes.items():
            t = next(t for t in TRAINERS if t[0] == key)
            new.append(("LUMARA_%s_2" % key, key) + t[1:5] + ([(m, ace - i) for m, i in zip(team.split(), (3, 2, 1, 0))], True, dict(iv=12, rematch=True)))
    return [("LUMARA_" + t[0], t[0]) + t[1:] + (False, dict(iv=6)) for t in TRAINERS] + new


def daily_flags():
    return ["FLAG_DAILY_REMATCH_" + k for _, _, foes in REMATCHES.values() for k in foes] + ["FLAG_DAILY_PRIZE_" + c for c in REMATCHES]


def prize(s, isle, name):
    """What an isle's host says and gives a champion each day, before their usual business."""
    _, item, foes = REMATCHES[isle]
    E = s.name + "_EventScript_Prize"
    who = name + ": " if name else ""
    ask = s.say("PrizeAsk", [who + "Everyone out here wants a rematch with the CHAMPION!", "Beat all four of them today, and I'll have something for you."])
    won = s.say("PrizeWon", [who + "All four in one day? That's a CHAMPION for you!", "Here, this is yours. Come back tomorrow, won't you?"])
    s.code("EventScript_Prize", "goto_if_set FLAG_DAILY_PRIZE_%s, %sDone" % (isle, E),
           *["goto_if_unset FLAG_DAILY_REMATCH_%s, %sWaits" % (k, E) for k in foes], box(won), "giveitem ITEM_" + item,
           "goto_if_eq VAR_RESULT, FALSE, %sFull" % E, "setflag FLAG_DAILY_PRIZE_" + isle, "return")
    s.code("EventScript_PrizeWaits", box(ask), "return")
    s.code("EventScript_PrizeFull", "msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT", "return")
    s.code("EventScript_PrizeDone", "return")
    return "call_if_set FLAG_LUMARA_CHAMPION, " + E


def camel(const):
    return "".join(w.capitalize() for w in const.split("_"))


def mapsecs():
    return [("MAPSEC_" + c, c.replace("_", " ")) for c in ISLES]


def encounters(mon):
    out = []
    for c, (lo, hi, land, water) in LAND.items():
        e = {"map": "MAP_" + c, "base_label": "g" + camel(c)}
        if land:
            names = land.split()
            assert len(names) == 12, c
            e["land_mons"] = {"encounter_rate": 20 if c in ISLES else 8,
                              "mons": [mon(s, lo + i // 6, hi - (11 - i) // 6) for i, s in enumerate(names)]}
        if water:
            e["water_mons"] = {"encounter_rate": 4, "mons": [mon(s, lo, hi) for s in SEA_MONS]}
            e["fishing_mons"] = {"encounter_rate": 30, "mons": [mon(s, lo, hi) for s in FISH]}
        out.append(e)
    return out


# --------------------------------------------------------------------------- painting
STACK, BREAKER = [[0x15E, 0x15F], [0x16E, 0x16F]], [[0x150, 0x151], [0x158, 0x159]]
SOLID = 1 << 10


def isle_map(const):
    from lumara_gen import IslandMap

    class SeaMap(IslandMap):
        def blocks(self, tiler):
            real = self.grid
            wet = lambda x, y: 0 <= x < self.width and 0 <= y < self.height and real[y][x] == WATER or not (0 <= x < self.width and 0 <= y < self.height)
            self.grid = [[SAND if c == SHOAL else c for c in row] for row in real]
            for y in range(self.height):
                for x in range(self.width):
                    if real[y][x] == WATER and (x, y) not in self.fixed:
                        self.fixed[x, y] = 0x1170
                    if real[y][x] == SHOAL and (x, y) not in self.fixed:
                        self.fixed[x, y] = self.shoal(real, wet, x, y)
            out = super().blocks(tiler)
            self.grid = [[WATER if c == SHOAL else c for c in row] for row in real]
            return out

        def shoal(self, g, wet, x, y):
            n, s, w, e = wet(x, y - 1), wet(x, y + 1), wet(x - 1, y), wet(x + 1, y)
            sand = lambda dx, dy: 0 <= x + dx < self.width and 0 <= y + dy < self.height and g[y + dy][x + dx] not in (WATER, SHOAL)
            t = {(1, 0, 1, 0): 0x1AD, (1, 0, 0, 0): 0x1AE, (1, 0, 0, 1): 0x1AF, (0, 0, 1, 0): 0x1B5, (0, 0, 0, 1): 0x1B7,
                 (0, 1, 1, 0): 0x1BD, (0, 1, 0, 0): 0x1BE, (0, 1, 0, 1): 0x1BF}.get((n, s, w, e))
            if t is None:
                assert not (n or s or w or e), "%s: shoal too thin at %d,%d" % (self.name, x, y)
                corner = [m for m, dx, dy in ((0x19B, -1, -1), (0x19C, 1, -1), (0x1A3, -1, 1), (0x1A4, 1, 1)) if wet(x + dx, y + dy)]
                a, b, c, d = sand(0, -1), sand(0, 1), sand(-1, 0), sand(1, 0)
                t = {(0, 1, 0, 1): 0x185, (0, 1, 1, 0): 0x186, (1, 0, 0, 1): 0x18D, (1, 0, 1, 0): 0x18E, (0, 1, 0, 0): 0x196,
                     (1, 0, 0, 0): 0x1A6, (0, 0, 0, 1): 0x19D, (0, 0, 1, 0): 0x19F}.get((a, b, c, d))
                diag = [m for m, dx, dy in ((0x195, 1, 1), (0x197, -1, 1), (0x1A5, 1, -1), (0x1A7, -1, -1)) if sand(dx, dy)]
                assert t or not (a or b or c or d), "%s: sand on both sides at %d,%d" % (self.name, x, y)
                assert not (corner and (t or diag)), "%s: sand too close to deep water at %d,%d" % (self.name, x, y)
                t = t or (diag or corner or [0x19E])[0]
            else:
                assert not any(sand(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)), "%s: sand by deep water at %d,%d" % (self.name, x, y)
            return t | (0x3000 if t in (0x1AE, 0x19B, 0x19C) or 0x185 <= t <= 0x19F or 0x1A5 <= t <= 0x1A7 else 0x1000)

        def put(self, words, x, y, elev=0):
            for dy, row in enumerate(words):
                for dx, t in enumerate(row):
                    self.fixed[x + dx, y + dy] = t | elev | (0 if t == 0x0A7 else SOLID)

        def land(self, *rects):
            """Sand islands with two tiles of shoal around them."""
            for x, y, w, h in rects:
                for yy in range(y - 2, y + h + 2):
                    for xx in range(x - 2, x + w + 2):
                        if self.grid[yy][xx] == WATER:
                            self.grid[yy][xx] = SHOAL
            for r in rects:
                self.fill(*r, SAND)

    m = SeaMap(camel(const), H, base=WATER)
    globals()["paint_" + const.lower()](m)
    return m


def scatter(m, stacks=(), breakers=()):
    """Rocks: a stack stands on its own little shoal, a breaker in deep water."""
    for x, y in stacks:
        for yy in range(y - 1, y + 3):
            for xx in range(x - 1, x + 3):
                assert m.grid[yy][xx] in (WATER, SHOAL), (m.name, x, y)
                m.grid[yy][xx] = SHOAL
        m.put(STACK, x, y, 0x3000)
    for x, y in breakers:
        assert all(m.grid[y + j][x + i] == WATER for i in (0, 1) for j in (0, 1)), (m.name, x, y)
        m.put(BREAKER, x, y)


def boulder(m, x, y, w=3, door=None):
    """A block of rock on dry land, w wide and three high; `door` is the column of its cave mouth."""
    bottom = [0x090] + [0x079] * (w - 2) + [0x092]
    if door is not None:
        bottom[door] = 0x0A7
    m.put([[0x080] + [0x081] * (w - 2) + [0x082], [0x088] + [0x071] * (w - 2) + [0x08A], bottom], x, y)
    return door is not None and (x + door, y + 2)


def paint_blossom_isle(m):
    m.land((7, 13, 16, 14), (10, 11, 11, 18), (5, 16, 20, 8), (23, 30, 4, 5))
    m.fill(9, 14, 12, 12, GRASS).fill(7, 17, 16, 6, GRASS).fill(12, 13, 7, 14, GRASS)
    m.fill(12, 12, 8, 4, TREE).fill(15, 14, 2, 3, GRASS)     # the way into the glade
    m.fill(8, 18, 4, 4, TALL).fill(17, 21, 5, 3, TALL)
    m.fill(14, 17, 2, 12, SAND)
    m.spots["house"] = m.stamp("small_house", 17, 16)
    m.fill(14, 20, 6, 1, SAND)
    for x, y in ((10, 15), (11, 16), (10, 17), (12, 18), (13, 21), (12, 23), (13, 24), (11, 24), (16, 22), (16, 24), (17, 25), (21, 18), (16, 17)):
        m.stamp("flowers", x, y)
    m.fill(24, 31, 2, 3, GRASS)
    m.spots["glade"] = (15, 14)
    scatter(m, [(26, 11), (4, 28)], [(2, 4), (25, 6), (1, 23), (8, 33), (16, 33)])


def paint_tidepool_cay(m):
    m.land((6, 12, 18, 12), (9, 10, 12, 17), (4, 31, 4, 4), (24, 29, 3, 3))
    for pool in ((8, 14, 3, 3), (18, 20, 4, 3), (10, 21, 3, 3), (8, 18, 2, 2), (15, 24, 2, 2)):
        m.fill(*pool, SHOAL)
    m.spots["cave"] = boulder(m, 13, 11, 5, 2)
    m.fill(20, 13, 3, 3, GRASS)
    scatter(m, [(1, 19), (27, 14)], [(3, 5), (24, 4), (13, 32), (27, 24), (1, 26)])


def paint_hollow_rock(m):
    m.land((9, 14, 13, 11), (12, 12, 8, 15), (22, 8, 3, 3), (4, 28, 3, 3))
    m.put([[0x080] + [0x081] * 6 + [0x082]] + [[0x088] + [0x071] * 6 + [0x08A]], 12, 12)
    m.spots["cave"] = boulder(m, 12, 14, 8, 3)
    m.put([[0x088] + [0x071] * 6 + [0x08A]], 12, 14)
    boulder(m, 9, 21), boulder(m, 18, 20, 4), boulder(m, 13, 23)
    m.fill(10, 18, 2, 2, GRASS)
    scatter(m, [(25, 14), (4, 13), (10, 30), (22, 28)], [(3, 6), (12, 4), (2, 18), (26, 32), (15, 34), (17, 6)])


def paint_wreck_reef(m):
    from mapdata import load_layout
    m.fill(8, 9, 16, 12, SHOAL)
    l, b = load_layout("LAYOUT_ROUTE108")
    for y in range(4):
        for x in range(6):
            t = b[(3 + y) * l["width"] + 27 + x]
            m.fixed[13 + x, 12 + y] = 0x319E if t & 0x3FF in (0x194, 0x1A3, 0x1A4, 0x1BE) else t
    m.spots["ship"] = (15, 15)
    m.land((18, 25, 6, 4), (4, 28, 3, 3))
    m.fill(20, 26, 3, 2, GRASS)
    scatter(m, [(10, 10), (20, 11), (10, 17), (20, 17)], [(5, 8), (6, 13), (25, 9), (26, 15), (4, 20), (13, 31), (26, 33), (12, 4)])


def paint_starfall_isle(m):
    m.land((6, 12, 18, 13), (9, 10, 12, 18), (24, 28, 3, 3))
    m.fill(8, 13, 14, 11, GRASS).fill(11, 12, 8, 14, GRASS)
    m.fill(10, 15, 10, 7, SAND)                             # scorched ground around the crater
    m.spots["cave"] = boulder(m, 12, 15, 6, 2)
    m.fill(8, 14, 2, 8, TALL).fill(20, 14, 2, 8, TALL)
    m.fill(14, 18, 2, 10, SAND)
    for x, y in ((11, 13), (18, 13), (12, 24), (17, 24)):
        m.stamp("flowers", x, y)
    scatter(m, [(26, 20), (2, 29)], [(3, 4), (24, 5), (2, 20), (6, 34), (18, 33)])


def landing(const, m):
    """Paints an old map's sandbank."""
    (x, y, w, h), _, _ = LANDINGS[const]
    m.fill(x, y, w, h, SAND)


# --------------------------------------------------------------------------- people, scenes and maps
STONES = {1: "First there was the sea, and the sea was dark.", 2: "Then a star fell, and the sea shone.",
          3: "The great eel was hungry. It swallowed the star, and it was still hungry.",
          4: "So the people lit small fires, and carried them down to the water.",
          5: "A light that is shared is never used up."}
TALK = {    # trainer -> before, beaten, after
    "PETRA": (["You came all this way by SURF? Then you're not getting past without a battle!"], ["Swept away!"],
              ["There's a cottage on the island. The lady there never turns anyone away."]),
    "CALLUM": (["I'm swimming all the way around LUMARA. You're lap three!"], ["Cramp! Cramp!"],
               ["HOLLOW ROCK is east of here. You can swim right over."]),
    "LINNEA": (["Take a deep breath. Doesn't it smell wonderful?"], ["My petals…"], ["The trees behind the cottage hide something. I can smell it."]),
    "BRIAR": (["Rare bugs, rare battles! I knew I'd find both here!"], ["Squashed!"], ["It's so quiet here, you can hear a SHELMET think."]),
    "ISLET": (["I found a pool with a whole school of WISHIWASHI in it! Well, one."], ["It went home…"],
              ["Every pool is a tiny sea. I check on them all."]),
    "RIPLEY": (["The current brought you here. Now let's see it carry you off!"], ["Pulled under!"],
               ["Straight east there's a ship stuck on a reef. Spooky."]),
    "SANDRA": (["I've been floating here since breakfast. Wake me up with a battle!"], ["I'm awake! I'm awake!"], ["Ahh. Back to floating."]),
    "BRINE": (["Shh! You'll scare the fish! …Too late. Battle, then."], ["You scared them AND beat me."],
              ["The grotto has a pool inside. The best spot's on the far side, wouldn't you know it."]),
    "SLATE": (["That rock over there is hollow. You can hear it hum when the tide turns!"], ["Hummm…"], ["Bring a light heart. The cave's plenty dark."]),
    "FLINT": (["Three days of digging and all I found was more hole!"], ["Dug too deep…"], ["The miner outside swears there's treasure in here."]),
    "DELVE": (["Those marks on the wall? They're looking at us!"], ["They looked away!"], ["The old stone is up the steps. I can't read a word of it."]),
    "CRAG": (["I came for the peace and quiet. Then YOU came."], ["Hmph. Quietly done."], ["Echo! …echo… See? Best company there is."]),
    "NEREID": (["Careful! The reef eats ships. It might eat you, too!"], ["It got me first!"], ["At low tide you can walk right up to the wreck."]),
    "BOSUN": (["This wreck's taken! Finders keepers!"], ["Abandon ship!"], ["Fine, look around. The good stuff's in the captain's office anyway."]),
    "KEEL": (["Halt! I guard this deck! Nobody asked me to, but I do!"], ["All hands… down."], ["The captain's office is up front. I only go in to dust."]),
    "HAUNT": (["The passengers all got off. So who keeps knocking?"], ["Knock… knock…"], ["It was a PHANTUMP. It's always a PHANTUMP."]),
    "SKYE": (["At night the water here is full of stars. Real ones, almost!"], ["Out like a light!"], ["They say something very big fell on that island."]),
    "TORRENT": (["Strong currents make strong swimmers!"], ["And you're a stronger one!"], ["Next stop, SUMMIT ISLE. The long way around!"]),
    "ASTRA": (["The crater hums. I tuned my team to it."], ["Out of tune!"], ["It's a sad note. It got a little happier lately."]),
    "COMET": (["I collect things that fall from the sky! Have you fallen from the sky?"], ["I have now!"], ["No, I'm not selling. A star's a star."]),
}
GFX = {"PETRA": SWIM_F, "CALLUM": SWIM_M, "LINNEA": "OBJ_EVENT_GFX_WOMAN_3", "BRIAR": "OBJ_EVENT_GFX_BUG_CATCHER",
       "ISLET": "OBJ_EVENT_GFX_TUBER_F", "RIPLEY": SWIM_M, "SANDRA": SWIM_F, "BRINE": "OBJ_EVENT_GFX_FISHERMAN",
       "SLATE": SWIM_M, "FLINT": "OBJ_EVENT_GFX_HIKER", "DELVE": "OBJ_EVENT_GFX_MANIAC", "CRAG": "OBJ_EVENT_GFX_HIKER",
       "NEREID": SWIM_F, "BOSUN": "OBJ_EVENT_GFX_SAILOR", "KEEL": "OBJ_EVENT_GFX_SAILOR", "HAUNT": "OBJ_EVENT_GFX_HEX_MANIAC",
       "SKYE": SWIM_F, "TORRENT": SWIM_M, "ASTRA": "OBJ_EVENT_GFX_PSYCHIC_M", "COMET": "OBJ_EVENT_GFX_MANIAC"}
MARKER = "OBJ_EVENT_GFX_TIDE_STONE"
CAVE_KW = dict(show_name=False, cycling=False, weather="WEATHER_NONE", escaping=True)


def box(text):
    return "msgbox %s, MSGBOX_DEFAULT" % text


def rest(s, label, before, after, first=()):
    """Somebody who lets the player's team rest."""
    s.code("EventScript_" + label, "lock", "faceplayer", *first, box(s.say(label, before)), "closemessage", "fadescreen FADE_TO_BLACK",
           "special HealPlayerParty", "playfanfare MUS_HEAL", "waitfanfare", "fadescreen FADE_FROM_BLACK",
           box(s.say(label + "Rested", after)), "release", "end")
    return "%s_EventScript_%s" % (s.name, label)


def giver(s, label, flag, item, before, after, first=()):
    """Somebody with one gift; a full bag leaves it for later."""
    E = "%s_EventScript_%s" % (s.name, label)
    s.code("EventScript_" + label, "lock", "faceplayer", *first, "goto_if_set %s, %sAfter" % (flag, E), box(s.say(label, before)),
           "giveitem ITEM_" + item, "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "setflag " + flag, "goto %sAfter" % E)
    s.code("EventScript_%sAfter" % label, box(s.say(label + "After", after)), "release", "end")
    return E


def visitor(s):
    """Stonehaven's Pokémon Center: the man who wants to know what the five tide stones say."""
    E = s.name + "_EventScript_"
    a = s.say("Visitor", ["With SURF in LUMARA you can go where the ferry doesn't.",
                          "South of ROUTES 203, 205, 206, 207 and 209 lie five little islands. Each one has an old stone with writing on it.",
                          "I'm too old to swim. If you read all five, would you tell me what they say?"])
    b = s.say("VisitorThanks", ["You read all five? Go on, go on!", "…A light that is shared is never used up.",
                                "My grandmother used to say that. I never knew where it came from.", "Please, take this. You've earned it."])
    c = s.say("VisitorAfter", ["A light that is shared is never used up. I've written it above my door."])
    s.code("EventScript_Visitor", "lock", "faceplayer", "goto_if_set FLAG_RECEIVED_TIDE_STONE_GIFT, %sVisitorAfter" % E,
           *["goto_if_unset FLAG_READ_TIDE_STONE_%d, %sVisitorWaits" % (i, E) for i in STONES], box(b), "giveitem ITEM_EXP_CHARM",
           "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "setflag FLAG_RECEIVED_TIDE_STONE_GIFT", "release", "end")
    s.code("EventScript_VisitorWaits", box(a), "release", "end")
    s.code("EventScript_VisitorAfter", box(c), "release", "end")


def items(const, name, s, objects):
    from build_maps import obj
    for item, x, y in ITEMS.get(const, []):
        label = "Item" + camel(item)
        s.code("EventScript_" + label, "finditem ITEM_" + item, "end")
        objects.append(obj("OBJ_EVENT_GFX_ITEM_BALL", x, y, "%s_EventScript_%s" % (name, label), flag=item_flag(const, item)))


def landing_item(const, name, s, objects):
    from build_maps import obj
    _, item, (x, y) = LANDINGS[const]
    if s:       # the first four maps keep hand-written scripts, which already hold theirs
        s.code("EventScript_ItemSandbank", "finditem ITEM_" + item, "end")
    objects.append(obj("OBJ_EVENT_GFX_ITEM_BALL", x, y, name + "_EventScript_ItemSandbank", flag=item_flag(const, item)))


def maps(built, Script, fix_elevation):
    import wilds
    from build_maps import conn, map_json, obj, sign, trigger, warp
    out = []

    def start(const):
        return Script(camel(const)), []

    def foe(s, objects, key, x, y, facing, sight=3):
        objects.append(obj(GFX[key], x, y, s.trainer(key, *TALK[key], again=next(f[key][1] for _, _, f in REMATCHES.values() if key in f)), facing, trainer_type="TRAINER_TYPE_NORMAL", sight=str(sight)))

    def stone(s, objects, n, x, y):
        t = s.say("TideStone", ["An old stone, smoothed by the tide. There's writing on it.", "“%s”" % STONES[n]])
        s.code("EventScript_TideStone", "lockall", box(t), "setflag FLAG_READ_TIDE_STONE_%d" % n, "releaseall", "end")
        objects.append(obj(MARKER, x, y, s.name + "_EventScript_TideStone", D))

    def finish(const, s, objects, layout, music, kind, warps, coords=(), bgs=(), conns=(), sec=None, **kw):
        items(const, s.name, s, objects)
        doors = [(w["x"], w["y"]) for w in warps]
        wilds.folk(s, const, layout, objects, [(14, 0), (doors[0][0], doors[0][1] + 1)] if const in ISLES else doors[:1], doors[1:], seed=len(out) + 2)
        s.write()
        out.append((s.name, map_json("MAP_" + const, s.name, layout, "MAPSEC_" + (sec or const), music, kind, conns,
                                     fix_elevation(layout, objects), warps, coords, bgs, **kw)))

    def isle(const, s, objects, route, warps, music, side=None, coords=()):
        conns = [conn("MAP_ROUTE%d" % route, "up")] + ([conn("MAP_" + side[0], side[1])] if side else [])
        finish(const, s, objects, "LAYOUT_" + const, music, "MAP_TYPE_OCEAN_ROUTE", warps, coords, conns=conns)

    # ---- Blossom Isle
    m = built["BlossomIsle"]
    s, o = start("BLOSSOM_ISLE")
    foe(s, o, "PETRA", 12, 6, R), foe(s, o, "CALLUM", 27, 25, L), foe(s, o, "LINNEA", 13, 22, R, 2), foe(s, o, "BRIAR", 7, 19, R, 4)
    gx, gy = m.spots["glade"]
    s.code("EventScript_Glade", "lockall", "playse SE_EXIT", "warp MAP_BLOSSOM_GLADE, 13, 17", "waitstate", "releaseall", "end")
    isle("BLOSSOM_ISLE", s, o, 203, [warp(*m.spots["house"], "MAP_BLOSSOM_COTTAGE", 0), warp(gx, gy, "MAP_BLOSSOM_GLADE", 0), warp(gx + 1, gy, "MAP_BLOSSOM_GLADE", 1)],
         "MUS_ROUTE119", ("HOLLOW_ROCK", "right"), [trigger(x, gy, "VAR_TEMP_1", 0, "BlossomIsle_EventScript_Glade") for x in (gx, gx + 1)])
    s, o = start("BLOSSOM_COTTAGE")
    o.append(obj("OBJ_EVENT_GFX_OLD_WOMAN", 7, 3, rest(s, "Thistle", [
        "THISTLE: Goodness, a visitor! Did you swim? You did, didn't you.", "Sit down, all of you. I'll put the kettle on."],
        ["THISTLE: There. Nobody leaves my cottage tired.", "If you like flowers, go and look behind the trees. That's the oldest part of my garden."],
        [prize(s, "BLOSSOM_ISLE", "THISTLE")]), D))
    finish("BLOSSOM_COTTAGE", s, o, "LAYOUT_HOUSE3", "MUS_ROUTE119", "MAP_TYPE_INDOOR",
           [warp(3, 7, "MAP_BLOSSOM_ISLE", 0), warp(4, 7, "MAP_BLOSSOM_ISLE", 0)], sec="BLOSSOM_ISLE", show_name=False, cycling=False)
    s, o = start("BLOSSOM_GLADE")
    stone(s, o, 1, 13, 11)
    for i, (mon, x, y, t) in enumerate((("CLEFAIRY", 10, 8, "CLEFAIRY is dancing in a circle. You're not supposed to see this."),
                                        ("SUNFLORA", 17, 13, "SUNFLORA turned toward the light. It hasn't moved since."))):
        s.code("EventScript_" + camel(mon), "lock", "faceplayer", "playmoncry SPECIES_%s, CRY_MODE_NORMAL" % mon, box(s.say(camel(mon), [t])),
               "waitmoncry", "release", "end")
        o.append(obj("OBJ_EVENT_GFX_SPECIES(%s)" % mon, x, y, "BlossomGlade_EventScript_" + camel(mon), LOOK))
    finish("BLOSSOM_GLADE", s, o, "LAYOUT_SOUTHERN_ISLAND_INTERIOR", "MUS_PETALBURG_WOODS", "MAP_TYPE_ROUTE",
           [warp(13, 18, "MAP_BLOSSOM_ISLE", 1), warp(14, 18, "MAP_BLOSSOM_ISLE", 2)], sec="BLOSSOM_ISLE", show_name=False, cycling=False)

    # ---- Tidepool Cay
    m = built["TidepoolCay"]
    s, o = start("TIDEPOOL_CAY")
    foe(s, o, "ISLET", 11, 19, D, 2), foe(s, o, "RIPLEY", 11, 5, R), foe(s, o, "SANDRA", 18, 33, U), foe(s, o, "BRINE", 21, 25, L, 4)
    o.append(obj("OBJ_EVENT_GFX_GIRL_3", 25, 30, giver(s, "Collector", "FLAG_RECEIVED_TIDEPOOL_GIFT", "EXPERT_BELT", [
        "Everything the sea loses ends up on this beach.", "Shoes, hats, a whole piano once. And this belt! It's far too big for me."],
        ["I put the piano back. The SHELLDER liked it."], [prize(s, "TIDEPOOL_CAY", None)]), LOOK))
    isle("TIDEPOOL_CAY", s, o, 205, [warp(*m.spots["cave"], "MAP_TIDEPOOL_GROTTO", 0)], "MUS_ROUTE118", ("WRECK_REEF", "right"))
    s, o = start("TIDEPOOL_GROTTO")
    stone(s, o, 2, 4, 3)
    finish("TIDEPOOL_GROTTO", s, o, "LAYOUT_METEOR_FALLS_B1F_2R", "MUS_CAVE_OF_ORIGIN", "MAP_TYPE_UNDERGROUND",
           [warp(5, 15, "MAP_TIDEPOOL_CAY", 0)], sec="TIDEPOOL_CAY", **CAVE_KW)

    # ---- Hollow Rock
    m = built["HollowRock"]
    s, o = start("HOLLOW_ROCK")
    foe(s, o, "SLATE", 13, 7, L)
    o.append(obj("OBJ_EVENT_GFX_MAN_2", 17, 18, giver(s, "Miner", "FLAG_RECEIVED_HOLLOW_ROCK_GIFT", "EVIOLITE", [
        "Forty years I've dug here. Know what I found? Rock.", "And one of these. It makes POKéMON that aren't done growing yet a good deal tougher.",
        "I'm done growing. You take it."], ["Listen. The rock hums when the tide turns. That's why it's hollow, see?", "Or maybe it's the other way around."],
        [prize(s, "HOLLOW_ROCK", None)]), LOOK))
    isle("HOLLOW_ROCK", s, o, 206, [warp(*m.spots["cave"], "MAP_HOLLOW_ROCK_CAVE", 0)], "MUS_ROUTE110", ("BLOSSOM_ISLE", "left"))
    s, o = start("HOLLOW_ROCK_CAVE")
    foe(s, o, "FLINT", 17, 19, D, 3), foe(s, o, "DELVE", 24, 16, L, 4), foe(s, o, "CRAG", 14, 7, L, 3)
    stone(s, o, 3, 26, 10)
    finish("HOLLOW_ROCK_CAVE", s, o, "LAYOUT_ALTERING_CAVE", "MUS_CAVE_OF_ORIGIN", "MAP_TYPE_UNDERGROUND",
           [warp(18, 22, "MAP_HOLLOW_ROCK", 0)], sec="HOLLOW_ROCK", **CAVE_KW)

    # ---- Wreck Reef
    m = built["WreckReef"]
    s, o = start("WRECK_REEF")
    foe(s, o, "NEREID", 16, 6, L), foe(s, o, "BOSUN", 12, 17, R)
    E = "WreckReef_EventScript_"
    a = s.say("OldHand", ["I sailed on that ship. We ran onto the reef on the one night the lamp at DUSKMOOR stayed dark.",
                          "Everybody got off safely. But we could have used that light.", "Tell that to whoever says nobody needed it."])
    b = s.say("OldHandLit", ["You see that glow in the west at night? The lamp at DUSKMOOR is burning again!",
                             "I rowed over and told the keeper about our ship. He didn't say a word for a long time.", "Then he thanked me."])
    s.code("EventScript_OldHand", "lock", "faceplayer", prize(s, "WRECK_REEF", None), "goto_if_set FLAG_DUSKMOOR_LAMP_LIT, %sOldHandLit" % E, box(a), "release", "end")
    s.code("EventScript_OldHandLit", box(b), "release", "end")
    o.append(obj("OBJ_EVENT_GFX_OLD_MAN", 20, 26, E + "OldHand", LOOK))
    stone(s, o, 4, 5, 29)
    isle("WRECK_REEF", s, o, 207, [warp(*m.spots["ship"], "MAP_WRECK_REEF_DECK", 0)], "MUS_ABANDONED_SHIP", ("TIDEPOOL_CAY", "left"))
    ship = dict(sec="WRECK_REEF", show_name=False, cycling=False, weather="WEATHER_NONE")
    s, o = start("WRECK_REEF_DECK")
    foe(s, o, "KEEL", 9, 11, R, 4)
    finish("WRECK_REEF_DECK", s, o, "LAYOUT_ABANDONED_SHIP_DECK", "MUS_ABANDONED_SHIP", "MAP_TYPE_UNDERGROUND",
           [warp(13, 15, "MAP_WRECK_REEF", 0), warp(14, 15, "MAP_WRECK_REEF", 0), warp(13, 9, "MAP_WRECK_REEF_CABINS", 2),
            warp(8, 9, "MAP_WRECK_REEF_CABINS", 0), warp(12, 5, "MAP_WRECK_REEF_OFFICE", 0)], **ship)
    s, o = start("WRECK_REEF_CABINS")
    foe(s, o, "HAUNT", 14, 12, L, 3)
    finish("WRECK_REEF_CABINS", s, o, "LAYOUT_ABANDONED_SHIP_ROOMS_1F", "MUS_ABANDONED_SHIP", "MAP_TYPE_UNDERGROUND",
           [warp(4, 16, "MAP_WRECK_REEF_DECK", 3), warp(5, 16, "MAP_WRECK_REEF_DECK", 3), warp(13, 16, "MAP_WRECK_REEF_DECK", 2),
            warp(14, 16, "MAP_WRECK_REEF_DECK", 2)], **ship)
    s, o = start("WRECK_REEF_OFFICE")
    E = "WreckReefOffice_EventScript_"
    log = s.say("Log", ["It's the captain's log.", "“No light from DUSKMOOR tonight. In all my years at sea, that has never happened.”",
                        "“We are on the reef. All passengers and crew are safe in the boats.”",
                        "“I hope the keeper is all right.”"])
    egg = s.say("Egg", ["Something is tucked behind the log. It's still warm!"])
    s.code("EventScript_Log", "lockall", box(log), "goto_if_set FLAG_RECEIVED_WRECK_GIFT, %sLogEnd" % E, box(egg), "giveitem ITEM_LUCKY_EGG",
           "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "setflag FLAG_RECEIVED_WRECK_GIFT", "goto %sLogEnd" % E)
    s.code("EventScript_LogEnd", "releaseall", "end")
    finish("WRECK_REEF_OFFICE", s, o, "LAYOUT_ABANDONED_SHIP_CAPTAINS_OFFICE", "MUS_ABANDONED_SHIP", "MAP_TYPE_UNDERGROUND",
           [warp(7, 6, "MAP_WRECK_REEF_DECK", 4), warp(8, 6, "MAP_WRECK_REEF_DECK", 4)], bgs=[sign(x, 5, E + "Log") for x in (3, 4)], **ship)

    # ---- Starfall Isle
    m = built["StarfallIsle"]
    s, o = start("STARFALL_ISLE")
    foe(s, o, "SKYE", 12, 5, R), foe(s, o, "TORRENT", 3, 15, R), foe(s, o, "ASTRA", 17, 20, L, 3)
    E = "StarfallIsle_EventScript_"
    a = s.say("Stella", ["STELLA: Oh! Company! I study the stars. This is where one of them landed.",
                         "Rest a moment. And take this lens, I've ground a better one."])
    b = s.say("StellaRested", ["STELLA: The old stories say a great eel swallowed the star. All that's left is the hole it fell into."])
    c = s.say("StellaCalm", ["STELLA: Something wonderful happened! The crater started to glow the moment LUMBRAL calmed down.",
                             "As if the star were saying hello."])
    s.code("EventScript_Stella", "lock", "faceplayer", prize(s, "STARFALL_ISLE", "STELLA"), "call_if_unset FLAG_RECEIVED_STARFALL_GIFT, %sStellaMeets" % E, "closemessage",
           "fadescreen FADE_TO_BLACK", "special HealPlayerParty", "playfanfare MUS_HEAL", "waitfanfare", "fadescreen FADE_FROM_BLACK",
           "goto_if_set FLAG_LUMBRAL_CALMED, %sStellaCalm" % E, box(b), "release", "end")
    s.code("EventScript_StellaMeets", box(a), "giveitem ITEM_SCOPE_LENS", "goto_if_eq VAR_RESULT, FALSE, %sStellaKeeps" % E,
           "setflag FLAG_RECEIVED_STARFALL_GIFT", "return")
    s.code("EventScript_StellaKeeps", "return")
    s.code("EventScript_StellaCalm", box(c), "release", "end")
    o.append(obj("OBJ_EVENT_GFX_SCIENTIST_2", 11, 23, E + "Stella", LOOK))
    isle("STARFALL_ISLE", s, o, 209, [warp(*m.spots["cave"], "MAP_STARFALL_CRATER", 0)], "MUS_ROUTE120")
    s, o = start("STARFALL_CRATER")
    foe(s, o, "COMET", 13, 20 + 5, L, 3)
    stone(s, o, 5, 19, 3)
    finish("STARFALL_CRATER", s, o, "LAYOUT_METEOR_FALLS_STEVENS_CAVE", "MUS_SEALED_CHAMBER", "MAP_TYPE_UNDERGROUND",
           [warp(10, 29, "MAP_STARFALL_ISLE", 0)], sec="STARFALL_ISLE", **CAVE_KW)
    return out


# --------------------------------------------------------------------------- check
def check(name, m, start=None):
    """Every event must be reachable by walking and surfing from the first entrance."""
    from mapdata import LayoutRenderer, load_layout
    l, b = load_layout(m["layout"])
    w, h = l["width"], l["height"]
    r = LayoutRenderer(l["primary_tileset"], l["secondary_tileset"])
    wet = [r.behavior(v & 0x3FF) in (0x10, 0x11, 0x12, 0x15) for v in b]
    block = {(o["x"], o["y"]) for o in m["object_events"] if "ITEM_BALL" not in o["graphics_id"]}
    starts = [start] if start else [(14, 0)] if m["map_type"] == "MAP_TYPE_OCEAN_ROUTE" else [(m["warp_events"][0]["x"], m["warp_events"][0]["y"])]
    if name == "WreckReefDeck":         # its two halves only meet through the cabins
        starts.append((8, 9))
    seen = {(p, b[p[1] * w + p[0]] >> 12) for p in starts}
    todo = list(seen)
    while todo:
        (x, y), e = todo.pop()
        for n in ((x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)):
            if not (0 <= n[0] < w and 0 <= n[1] < h) or n in block or b[n[1] * w + n[0]] >> 10 & 3:
                continue
            i, ne = n[1] * w + n[0], b[n[1] * w + n[0]] >> 12
            if not (wet[i] or wet[y * w + x]) and ne not in (0, 15) and e not in (0, 15) and ne != e:
                continue        # surfing starts and ends across an elevation step; walking doesn't
            if wet[i] != wet[y * w + x] and (ne if wet[y * w + x] else e) not in (0, 3):
                continue
            st = (n, e if ne == 15 else ne)
            if st not in seen:
                seen.add(st)
                todo.append(st)
    cells = {c for c, _ in seen}
    near = lambda x, y: any(c in cells for c in ((x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    bad = []
    if start:                           # an older map: its people were checked on foot already
        m = dict(m, object_events=[o for o in m["object_events"] if o["script"].endswith("ItemSandbank")], warp_events=[], bg_events=[], coord_events=[])
    for o in m["object_events"]:
        if b[o["y"] * w + o["x"]] >> 10 & 3 and o["graphics_id"] != MARKER:
            bad.append("%s stands in a wall at %d,%d" % (o["graphics_id"], o["x"], o["y"]))
    for k in ("object_events", "warp_events", "bg_events", "coord_events"):
        bad += ["%s unreachable at %d,%d" % (k, e["x"], e["y"]) for e in m[k] if not near(e["x"], e["y"])]
    for c in m["connections"]:
        if c["map"][4:] not in ISLES and m["map_type"] != "MAP_TYPE_OCEAN_ROUTE":
            continue
        edge = {"up": [(x, 0) for x in range(w)], "left": [(0, y) for y in range(h)], "right": [(w - 1, y) for y in range(h)], "down": [(x, h - 1) for x in range(w)]}[c["direction"]]
        if not all(wet[y * w + x] for x, y in edge if not b[y * w + x] >> 10 & 3) or not any(p in cells for p in edge):
            bad.append("edge %s isn't open sea" % c["direction"])
    return ["%s: %s" % (name, x) for x in bad]
