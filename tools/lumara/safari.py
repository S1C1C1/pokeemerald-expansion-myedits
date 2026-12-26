"""Safari Isle: the ferry goes there after the fourth badge. Used by lumara_gen.py.

  a landing with a gatehouse, and behind it four areas with their own ground and their own Pokémon:

                 Forest
        Marsh               Rocks         every area leads on to its two neighbours,
                 Meadow                   and the Meadow's south gate leads back out

The rarest families of the player's list live here. The rules (30 balls, 600 steps) are the ones of Kanto and Hoenn;
data/scripts/safari_zone.inc sends players back to this gatehouse when their game is over.
"""
from autotile import GRASS, SAND, TALL, TREE, WATER

DOWN, UP, LEFT, RIGHT = ("MOVEMENT_TYPE_FACE_" + d for d in ("DOWN", "UP", "LEFT", "RIGHT"))
LOOK, WANDER = "MOVEMENT_TYPE_LOOK_AROUND", "MOVEMENT_TYPE_WANDER_AROUND"
G = "OBJ_EVENT_GFX_"
BADGE, SEC = "FLAG_LUMARA_BADGE04_GET", "MAPSEC_SAFARI_ISLE"
MUSIC = "MUS_SAFARI_ZONE"
AREAS = ["SAFARI_MEADOW", "SAFARI_MARSH", "SAFARI_ROCKS", "SAFARI_FOREST"]
ITEMS = {"SAFARI_MEADOW": "RARE_CANDY HONEY FULL_RESTORE", "SAFARI_MARSH": "HELIX_FOSSIL BIG_PEARL MAX_ETHER", "SAFARI_ROCKS": "SKULL_FOSSIL ARMOR_FOSSIL NUGGET",
         "SAFARI_FOREST": "OLD_AMBER BIG_MUSHROOM LUM_BERRY"}
LAND = {    # lowest level, highest level, twelve land slots, water slots
    "SAFARI_MEADOW": (24, 28, "SKITTY SMEARGLE MINCCINO SUNKERN PICHU SKITTY SMEARGLE PIKACHU IGGLYBUFF PIKACHU PANSEAR DITTO", None),
    "SAFARI_MARSH": (25, 29, "LOTAD KARRABLAST LOMBRE CLEFFA LOTAD KARRABLAST WISHIWASHI LOMBRE CLEFFA SINISTEA PANPOUR DITTO", "WISHIWASHI CLAMPERL LUVDISC STARYU SHELLDER"),
    "SAFARI_ROCKS": (26, 30, "CHARCADET VULPIX HELIOPTILE CAPSAKID CHARCADET VULPIX SMEARGLE HELIOPTILE CLEFFA CLEFAIRY PANSEAR DITTO", None),
    "SAFARI_FOREST": (26, 30, "APPLIN SEEDOT MILCERY IGGLYBUFF NUZLEAF APPLIN MILCERY MUNNA COTTONEE SINISTEA PANSAGE DITTO", None),
}
# area -> look, secondary tileset, exits: side -> (first tile, area there)
LOOKS = {"SAFARI_MEADOW": ("Gold", "Petalburg"), "SAFARI_MARSH": ("Drift", "Dewford"), "SAFARI_ROCKS": ("Stone", "Rustboro"), "SAFARI_FOREST": ("Moss", "Petalburg")}
EXITS = {"SAFARI_MEADOW": {"west": (14, "SAFARI_MARSH"), "east": (20, "SAFARI_ROCKS"), "north": (18, "SAFARI_FOREST"), "south": (18, None)},
         "SAFARI_MARSH": {"east": (24, "SAFARI_MEADOW"), "north": (12, "SAFARI_FOREST")}, "SAFARI_ROCKS": {"west": (26, "SAFARI_MEADOW"), "north": (22, "SAFARI_FOREST")},
         "SAFARI_FOREST": {"south": (18, "SAFARI_MEADOW"), "west": (22, "SAFARI_MARSH"), "east": (14, "SAFARI_ROCKS")}}
W, H = 40, 36
BACK = {"north": "south", "south": "north", "east": "west", "west": "east"}


def camel(const):
    return "".join(w.capitalize() for w in const.split("_"))


def flags():
    return ["FLAG_VISITED_SAFARI_ISLE"] + ["FLAG_ITEM_%s_%s" % (a, i) for a in AREAS for i in ITEMS[a].split()]


def mapsecs():
    return [(SEC, "SAFARI ISLE")]


def encounters(mon):
    out = []
    for a, (lo, hi, land, water) in LAND.items():
        names = land.split()
        assert len(names) == 12, a
        e = {"map": "MAP_" + a, "base_label": "g" + camel(a), "land_mons": {"encounter_rate": 25, "mons": [mon(s, lo + i // 6, hi - (11 - i) // 6) for i, s in enumerate(names)]}}
        if water:
            w = water.split()
            e["water_mons"] = {"encounter_rate": 9, "mons": [mon(s, lo, hi) for s in w]}
            e["fishing_mons"] = {"encounter_rate": 35, "mons": [mon(w[i], lo, hi) for i in (2, 4, 2, 3, 4, 0, 1, 2, 1, 0)]}
        out.append(e)
    return out


# --------------------------------------------------------------------------- painting
def opened(a, m, floor):
    """The gaps in the wall around an area: three tiles deep, two wide."""
    for side, (p, _) in EXITS[a].items():
        x, y, w, h = {"west": (0, p, 4, 2), "east": (W - 4, p, 4, 2), "north": (p, 0, 2, 4), "south": (p, H - 4, 2, 4)}[side]
        m.paint(floor, (x, y, w, h))


def isle():
    from places import land_class
    from terrain import CREAM, PAVE
    m = land_class()("SafariIsle", 30, 26, GRASS, pave=CREAM)
    m.paint(TREE, (0, 0, 30, 4), (0, 0, 4, 16), (26, 0, 4, 16)).paint(SAND, (0, 18, 30, 2)).paint(WATER, (0, 20, 30, 6), (0, 16, 2, 10), (28, 16, 2, 10))
    m.paint(PAVE, (12, 10, 7, 5), (14, 15, 2, 3))
    m.paint(SAND, (14, 17, 2, 2))
    m.spots["gate"] = m.stamp("tan_shop", 12, 5)
    m.flowers((9, 9, 2, 5), (20, 9, 2, 5), (5, 5, 6, 1), (20, 5, 5, 1))
    m.stamp("sign", 18, 12)
    m.spots.update(sign=(18, 12), dock=(15, 18), sailor=(17, 18))
    return m


def meadow(m):
    from terrain import PALE, THIN
    m.paint(TREE, (0, 0, W, 4), (0, H - 4, W, 4), (0, 0, 2, H), (W - 2, 0, 2, H), (8, 6, 4, 2), (28, 26, 4, 2))
    m.paint(TALL, (6, 9, 9, 4), (4, 18, 10, 9), (24, 6, 11, 6), (25, 22, 10, 3), (24, 28, 4, 3))
    m.paint(WATER, (9, 28, 6, 3), (27, 14, 6, 3))
    m.paint(PALE, (18, 4, 2, 28), (4, 14, 15, 2), (18, 20, 18, 2))
    m.paint(THIN, (16, 7, 1, 3), (22, 8, 1, 3), (16, 24, 1, 3), (22, 24, 1, 3), (34, 14, 1, 3))
    m.flowers((14, 17, 3, 2), (21, 16, 4, 3), (4, 5, 3, 3), (30, 18, 4, 1), (12, 26, 3, 1), (21, 29, 2, 2))


def marsh(m):
    from terrain import SHOAL, THIN
    m.paint(TREE, (0, 0, W, 4), (0, H - 4, W, 4), (0, 0, 2, H), (W - 2, 0, 2, H))
    m.paint(WATER, (5, 7, 4, 7), (7, 10, 4, 6), (17, 6, 6, 5), (19, 8, 7, 5), (28, 8, 6, 5), (26, 11, 6, 5), (6, 21, 6, 7), (9, 19, 5, 6), (19, 18, 5, 5), (17, 20, 5, 4), (24, 28, 5, 3), (27, 26, 6, 4))
    m.paint(SHOAL, (5, 17, 3, 2), (30, 18, 4, 3), (32, 20, 3, 3), (15, 25, 3, 3))
    m.paint(TALL, (12, 6, 4, 8), (26, 5, 9, 2), (14, 15, 4, 4), (25, 17, 4, 6), (4, 29, 14, 2), (34, 25, 3, 5), (20, 25, 3, 3))
    m.paint(THIN, (4, 16, 1, 3), (36, 5, 1, 3), (36, 18, 1, 3), (22, 14, 1, 3), (4, 23, 1, 3))


def rocks(m):
    from terrain import PAVE, THIN
    m.mountain(1, (0, 0, W, 4), (0, H - 4, W, 4), (0, 0, 3, H), (W - 3, 0, 3, H)).mountain(2, (0, 0, W, 3), (0, 0, 2, H), (W - 2, 0, 2, H))
    m.cliffs(22, (8, 28), tall=1)
    m.cliffs(12, (22,), tall=2)
    m.paint(TALL, (6, 25, 9, 6), (22, 26, 12, 4), (5, 15, 9, 5), (24, 16, 10, 4), (5, 5, 9, 5), (27, 6, 8, 4))
    m.boulder((17, 28), (18, 17), (16, 7), (34, 22 - 5), (4, 11 - 1), (30, 30 - 6), (20, 24))
    m.stones((12, 24), (26, 15), (16, 20), (24, 9), (32, 11), (6, 21), (15, 5), (36, 25))
    m.paint(THIN, (15, 15, 1, 3), (36, 14, 1, 3), (25, 5, 1, 3))


def forest(m):
    from terrain import PALE
    m.paint(TREE, (0, 0, W, H))
    m.paint(GRASS, (16, 24, 8, 8), (4, 20, 14, 8), (24, 24, 12, 6), (4, 6, 10, 10), (6, 16, 4, 4), (26, 12, 10, 8), (28, 20, 4, 4), (14, 8, 4, 4), (18, 6, 10, 8), (22, 14, 4, 4))
    m.paint(TALL, (5, 21, 6, 6), (27, 25, 8, 4), (5, 7, 8, 4), (27, 13, 6, 5), (19, 7, 8, 3), (22, 14, 4, 4))
    m.paint(WATER, (13, 21, 4, 3))
    m.flowers((20, 25, 3, 2), (5, 13, 5, 2), (33, 14, 2, 3), (19, 11, 4, 1), (12, 25, 3, 2))


def paint():
    from places import land_class
    out = [isle()]
    for a, fn in zip(AREAS, (meadow, marsh, rocks, forest)):
        kw = {}
        if a == "SAFARI_MARSH":
            from terrain import PALMS
            kw["thin"] = PALMS
        m = land_class()(camel(a), W, H, GRASS, **kw)
        fn(m)
        if a == "SAFARI_ROCKS":
            for side, (p, _) in EXITS[a].items():
                m.level(GRASS, {"west": (0, p, 4, 2), "north": (p, 0, 2, 4)}[side])
        else:
            opened(a, m, GRASS)
        out.append(m)
    return out


def layouts():
    from palettes import tileset
    global PAINTED
    PAINTED = paint()
    water = [("LAYOUT_SAFARI_ISLE", "Lumen", "Rustboro", 0x1170)]
    rock = 0x071 | 1 << 10
    rows = water + [("LAYOUT_" + a, *LOOKS[a], rock if a == "SAFARI_ROCKS" else None) for a in AREAS]
    return [(m, lid, tileset("gTileset_General", look), tileset("gTileset_" + second, look), border) for m, (lid, look, second, border) in zip(PAINTED, rows)]


# --------------------------------------------------------------------------- maps
def spot(side, p, deep):
    return {"west": (deep, p), "east": (W - 1 - deep, p), "north": (p, deep), "south": (p, H - 1 - deep)}[side]


PEOPLE = {
    "SAFARI_MEADOW": [("RANGER", "PICNICKER", ["Four areas: MEADOW, MARSH, ROCKS and FOREST. They go round in a ring!", "PIKACHU likes the tall grass up in the corner. Shh."]),
                      ("PAINTER", "ARTIST", ["I'm painting the SMEARGLE that's painting me."])],
    "SAFARI_MARSH": [("ANGLER", "FISHERMAN", ["Bring a rod and SURF, and this place is twice as big."]), ("LOST", "CAMPER", ["My shoes are full of marsh. My hat is full of marsh. I love it here."])],
    "SAFARI_ROCKS": [("DIGGER", "HIKER", ["People find real FOSSILS between these rocks! The museum in STONEHAVEN TOWN can wake them up."]),
                     ("KNIGHT", "GIRL_1", ["I followed a little flame up the steps. It had armor on! CHARCADET, I think."])],
    "SAFARI_FOREST": [("COOK", "COOK", ["APPLIN live in apples. MILCERY live in cream. I live in hope of dessert."]), ("WATCHER", "EXPERT_F", ["Step softly, throw gently. That's all there is to it."])],
}


def maps(built, Script, fix):
    from build_maps import map_json, obj, sign, trigger, warp
    from wilds import place
    out = []
    # ---- the landing
    name, m = "SafariIsle", built["SafariIsle"]
    s = Script(name)
    s.on("ON_TRANSITION", "OnTransition", "setflag FLAG_VISITED_SAFARI_ISLE", "end")
    sp = m.spots
    objects = [obj(G + "SAILOR", *sp["sailor"], "Lumara_EventScript_Ferry", LEFT), obj(G + "GIRL_2", 11, 13, s.npc("Girl", ["The SAFARI ZONE has POKéMON I've only seen in books! Small ones. My favorite kind."]), WANDER, rx=1, ry=1),
               obj(G + "POKEFAN_M", 20, 15, s.npc("Fan", ["Thirty balls, and I came out with three POKéMON and a sunburn. Best day of my life."]), LEFT)]
    bgs = [sign(*sp["sign"], s.sign("Sign", "LUMARA SAFARI ZONE\\n", "“Small POKéMON, big adventure!”$"))]
    s.write()
    out.append((name, map_json("MAP_SAFARI_ISLE", name, "LAYOUT_SAFARI_ISLE", SEC, MUSIC, "MAP_TYPE_ROUTE", objects=fix("LAYOUT_SAFARI_ISLE", objects), warps=[warp(*sp["gate"], "MAP_SAFARI_ISLE_GATEHOUSE", 2)], bgs=bgs)))
    # ---- the gatehouse, laid out like Route 121's
    name, layout = "SafariIsle_Gatehouse", "LAYOUT_ROUTE121_SAFARI_ZONE_ENTRANCE"
    s, E, V = Script(name), name + "_EventScript_", "Route121_SafariZoneEntrance_"
    s.on("ON_FRAME_TABLE", "OnFrame", "map_script_2 VAR_SAFARI_ZONE_STATE, 1, %sBack" % E, ".2byte 0")
    s.code("EventScript_Back", "lockall", "applymovement LOCALID_PLAYER, %sMovement_ExitSafariZone" % V, "waitmovement 0", "setvar VAR_SAFARI_ZONE_STATE, 0", "releaseall", "end")
    ask = s.say("Ask", ["Welcome to the LUMARA SAFARI ZONE!", "It's ¥500 for 30 SAFARI BALLS and 600 steps. Would you like to play?"])
    s.code("EventScript_Counter", "lockall", "applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp", "waitmovement 0", "showmoneybox 0, 0", "msgbox %s, MSGBOX_YESNO" % ask,
           "goto_if_eq VAR_RESULT, YES, %sEnter" % E, "msgbox %sText_PlayAnotherTime, MSGBOX_DEFAULT" % V, "goto %sEventScript_MovePlayerBackFromCounter" % V)
    s.code("EventScript_Enter", "call %sEventScript_CheckHasRoomForPokemon" % V, "checkmoney 500", "goto_if_eq VAR_RESULT, FALSE, %sEventScript_NotEnoughMoney" % V, "playse SE_SHOP",
           "msgbox %sText_ThatWillBe500Please, MSGBOX_DEFAULT" % V, "removemoney 500", "updatemoneybox", "playfanfare MUS_OBTAIN_ITEM", "message %sText_Received30SafariBalls" % V, "waitfanfare",
           "msgbox %sText_PleaseEnjoyYourself, MSGBOX_DEFAULT" % V, "closemessage", "hidemoneybox", "applymovement LOCALID_PLAYER, %sMovement_EnterSafariZone" % V, "waitmovement 0",
           "special EnterSafariMode", "warp MAP_SAFARI_MEADOW, %d, %d" % spot("south", EXITS["SAFARI_MEADOW"]["south"][0], 4), "waitstate", "end")
    objects = [obj(G + "CAMPER", 8, 2, s.npc("Seller", ["Step up to the left of the counter if you'd like to play!"]), DOWN),
               obj(G + "PICNICKER", 17, 9, s.npc("Guide", ["Your game ends after 600 steps or 30 balls. The START MENU lets you leave early.",
                                                           "The MEADOW comes first. Go west for the MARSH, east for the ROCKS, and north for the FOREST."]), LEFT),
               obj(G + "WOMAN_2", 14, 3, s.npc("Guest", ["There's one kind of monkey in three of the areas. Each area has a different one!"]), LOOK)]
    s.write()
    out.append((name, map_json("MAP_SAFARI_ISLE_GATEHOUSE", name, layout, SEC, MUSIC, "MAP_TYPE_INDOOR", objects=fix(layout, objects),
                               warps=[warp(2, 5, "MAP_SAFARI_MEADOW", 0), warp(3, 5, "MAP_SAFARI_MEADOW", 0), warp(14, 13, "MAP_SAFARI_ISLE", 0), warp(15, 13, "MAP_SAFARI_ISLE", 0)],
                               coords=[trigger(8, 4, "VAR_TEMP_1", 0, E + "Counter")], show_name=False, cycling=False)))
    # ---- the four areas
    for k, a in enumerate(AREAS):
        name = camel(a)
        s, E, coords, objects = Script(name), camel(a) + "_EventScript_", [], []
        avoid, starts = [], []
        for side, (p, there) in EXITS[a].items():
            tag = side.capitalize()
            if there:
                q = EXITS[there][BACK[side]][0] if BACK[side] in EXITS[there] and EXITS[there][BACK[side]][1] == a else None
                back = BACK[side] if q is not None else next(b for b, (_, t) in EXITS[there].items() if t == a)
                q = EXITS[there][back][0]
                s.code("EventScript_Go" + tag, "lockall", "playse SE_EXIT", "warp MAP_%s, %d, %d" % (there, *spot(back, q, 3)), "waitstate", "releaseall", "end")
            else:
                s.code("EventScript_Go" + tag, "lockall", "msgbox %s, MSGBOX_YESNO" % s.say("Leave", ["This way out of the SAFARI ZONE. Would you like to end your game?"]),
                       "goto_if_eq VAR_RESULT, YES, SafariZone_EventScript_Exit", "closemessage", "applymovement LOCALID_PLAYER, %s_Movement_Back" % name, "waitmovement 0", "releaseall", "end")
                s.parts.append("%s_Movement_Back:\n\twalk_up\n\tstep_end\n" % name)
            x, y = spot(side, p, 1)
            dx, dy = (0, 1) if side in ("west", "east") else (1, 0)
            coords += [trigger(x + dx * i, y + dy * i, "VAR_TEMP_1", 0, E + "Go" + tag) for i in (0, 1)]
            for d in range(6):
                sx, sy = spot(side, p, d)
                avoid += [(sx, sy), (sx + dx, sy + dy)]
            starts.append(spot(side, p, 3))
        things = place(a, objects, starts, avoid, 3, 31 + k)
        for item, (x, y) in zip(ITEMS[a].split(), things):
            label = "Item" + camel(item)
            s.code("EventScript_" + label, "finditem ITEM_" + item, "end")
            objects.append(obj(G + "ITEM_BALL", x, y, E + label, flag="FLAG_ITEM_%s_%s" % (a, item)))
        for (who, gfx, lines), (x, y) in zip(PEOPLE[a], place(a, objects, starts, avoid + things, 2, 51 + k)):
            objects.append(obj(G + gfx, x, y, s.npc(camel(who), lines), LOOK))
        assert len(objects) == 5, a
        s.write()
        CHECK[name] = starts[0]
        out.append((name, map_json("MAP_" + a, name, "LAYOUT_" + a, SEC, MUSIC, "MAP_TYPE_ROUTE", objects=fix("LAYOUT_" + a, objects), coords=coords,
                                   weather="WEATHER_SHADE" if a == "SAFARI_FOREST" else "WEATHER_SUNNY", show_name=False)))
    return out


CHECK = {"SafariIsle": (15, 18), "SafariIsle_Gatehouse": (14, 12)}
