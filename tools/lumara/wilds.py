"""The places the routes run through, and everybody folk.py puts on Lumara's maps. Used by lumara_gen.py.

  Whisperwood    halfway up Route 203: a green maze in two parts
  Cinder Cave    under the mountain on Route 204, with pools of lava
  Echo Tunnel    through the cliffs of Route 206, up and down ladders
  Gloomwood      Route 207: dark woods in thick mist; Team Gloam put out the lanterns
  Frostvein Cave Route 209: ice, and Team Gloam's admin Corvin at the far end
  Lumen Tower    four floors of people above Lumen City
  Gloam Hideout  two floors above the old one

A dungeon's maps lie in a row: warp 0 leads back towards the dock, warp 1 on towards the town. Forests have no
doors, so triggers in the gaps between the trees do the same. Nothing leads past a dungeon (see check()).
"""
import caverns
import city
import safari
from caverns import Cave, Maze, wood
from folk import AREAS

G = "OBJ_EVENT_GFX_"
DOWN, UP, LEFT, RIGHT = ("MOVEMENT_TYPE_FACE_" + d for d in ("DOWN", "UP", "LEFT", "RIGHT"))
LOOK = "MOVEMENT_TYPE_LOOK_AROUND"

# code -> class, picture, gender, music, look
KINDS = {
    "aroma": ("Aroma Lady", "Aroma Lady", "Female", "Female", "WOMAN_2"), "battle": ("Battle Girl", "Battle Girl", "Female", "Intense", "GIRL_3"),
    "beauty": ("Beauty", "Beauty", "Female", "Female", "BEAUTY"), "bird": ("Bird Keeper", "Bird Keeper", "Male", "Cool", "MAN_5"),
    "belt": ("Black Belt", "Black Belt", "Male", "Intense", "BLACK_BELT"), "bug": ("Bug Catcher", "Bug Catcher", "Male", "Male", "BUG_CATCHER"),
    "maniac": ("Bug Maniac", "Bug Maniac", "Male", "Suspicious", "MANIAC"), "camper": ("Camper", "Camper", "Male", "Male", "CAMPER"),
    "collector": ("Collector", "Collector", "Male", "Suspicious", "MANIAC"), "acef": ("Cooltrainer", "Cooltrainer F", "Female", "Cool", "WOMAN_5"),
    "acem": ("Cooltrainer", "Cooltrainer M", "Male", "Cool", "MAN_3"), "dragon": ("Dragon Tamer", "Dragon Tamer", "Male", "Intense", "MAN_5"),
    "expertf": ("Expert", "Expert F", "Female", "Intense", "EXPERT_F"), "expertm": ("Expert", "Expert M", "Male", "Intense", "EXPERT_M"),
    "fisher": ("Fisherman", "Fisherman", "Male", "Hiker", "FISHERMAN"), "gent": ("Gentleman", "Gentleman", "Male", "Rich", "GENTLEMAN"),
    "guitar": ("Guitarist", "Guitarist", "Male", "Intense", "ROCKER"), "hex": ("Hex Maniac", "Hex Maniac", "Female", "Suspicious", "HEX_MANIAC"),
    "hiker": ("Hiker", "Hiker", "Male", "Hiker", "HIKER"), "kindler": ("Kindler", "Kindler", "Male", "Hiker", "MAN_4"),
    "lady": ("Lady", "Lady", "Female", "Female", "WOMAN_2"), "lass": ("Lass", "Lass", "Female", "Female", "LASS"),
    "ninja": ("Ninja Boy", "Ninja Boy", "Male", "Suspicious", "NINJA_BOY"), "parasol": ("Parasol Lady", "Parasol Lady", "Female", "Female", "WOMAN_5"),
    "picnic": ("Picnicker", "Picnicker", "Female", "Girl", "PICNICKER"), "breederf": ("Pkmn Breeder", "Pokemon Breeder F", "Female", "Female", "WOMAN_2"),
    "breederm": ("Pkmn Breeder", "Pokemon Breeder M", "Male", "Male", "MAN_4"), "rangerf": ("Pkmn Ranger", "Pokemon Ranger F", "Female", "Cool", "PICNICKER"),
    "rangerm": ("Pkmn Ranger", "Pokemon Ranger M", "Male", "Cool", "CAMPER"), "fanf": ("Pokefan", "Pokefan F", "Female", "Twins", "POKEFAN_F"),
    "fanm": ("Pokefan", "Pokefan M", "Male", "Twins", "POKEFAN_M"), "monster": ("Pokemaniac", "Pokemaniac", "Male", "Suspicious", "MANIAC"),
    "psyf": ("Psychic", "Psychic F", "Female", "Intense", "LASS"), "psym": ("Psychic", "Psychic M", "Male", "Intense", "PSYCHIC_M"),
    "rich": ("Rich Boy", "Rich Boy", "Male", "Rich", "RICH_BOY"), "ruin": ("Ruin Maniac", "Ruin Maniac", "Male", "Hiker", "HIKER"),
    "sailor": ("Sailor", "Sailor", "Male", "Male", "SAILOR"), "kidf": ("School Kid", "School Kid F", "Female", "Girl", "GIRL_3"),
    "kidm": ("School Kid", "School Kid M", "Male", "Male", "SCHOOL_KID_M"), "swimf": ("Swimmer F", "Swimmer F", "Female", "Swimmer", "SWIMMER_F"),
    "swimm": ("Swimmer M", "Swimmer M", "Male", "Swimmer", "SWIMMER_M"), "runf": ("Triathlete", "Running Triathlete F", "Female", "Female", "RUNNING_TRIATHLETE_F"),
    "runm": ("Triathlete", "Running Triathlete M", "Male", "Male", "RUNNING_TRIATHLETE_M"), "tubef": ("Tuber F", "Tuber F", "Female", "Girl", "TUBER_F"),
    "tubem": ("Tuber M", "Tuber M", "Male", "Girl", "TUBER_M"), "young": ("Youngster", "Youngster", "Male", "Male", "YOUNGSTER"),
    # pairs: one look each
    "twins": ("Twins", "Twins", "Female", "Twins", "TWIN+TWIN"), "couple": ("Young Couple", "Young Couple", "Female", "Girl", "LASS+YOUNGSTER"),
    "oldies": ("Old Couple", "Old Couple", "Female", "Intense", "EXPERT_F+EXPERT_M"), "sibs": ("Sis And Bro", "Sis And Bro", "Female", "Swimmer", "TUBER_F+TUBER_M"),
    "gloamduo": ("Team Gloam", "Gloam Grunt F", "Female", "Magma", "GLOAM_MEMBER_F+GLOAM_MEMBER_M"),
    "gloamm": ("Team Gloam", "Gloam Grunt M", "Male", "Magma", "GLOAM_MEMBER_M"), "gloamf": ("Team Gloam", "Gloam Grunt F", "Female", "Magma", "GLOAM_MEMBER_F"),
}
SWIMS = ("swimf", "swimm")

# area -> level of its first and last trainer's strongest
LEVELS = {
    "ROUTE_201": (6, 7), "ROUTE_202": (8, 9), "ROUTE_203": (13, 14), "WHISPERWOOD_SOUTH": (14, 16), "WHISPERWOOD_NORTH": (16, 18),
    "ROUTE_204": (20, 21), "CINDER_CAVE_1F": (21, 22), "CINDER_CAVE_B1F": (22, 23), "CINDER_CAVE_B2F": (23, 24), "ROUTE_205": (24, 26),
    "ROUTE_206": (29, 30), "ECHO_TUNNEL_1F": (29, 30), "ECHO_TUNNEL_B1F": (30, 31), "ECHO_TUNNEL_2F": (31, 32),
    "ROUTE_207": (33, 34), "GLOOMWOOD_EDGE": (33, 34), "GLOOMWOOD_DEPTHS": (34, 35), "GLOOMWOOD_HEART": (35, 36),
    "ROUTE_208": (37, 38), "GLOAM_HIDEOUT_B1F": (39, 40), "GLOAM_HIDEOUT_B2F": (40, 40), "LUMEN_TOWER_2F": (38, 39), "LUMEN_TOWER_3F": (39, 39),
    "LUMEN_TOWER_4F": (39, 40), "LUMEN_TOWER_5F": (40, 41), "ROUTE_209": (42, 43), "FROSTVEIN_CAVE_1F": (42, 43), "FROSTVEIN_CAVE_B1F": (43, 44),
    "FROSTVEIN_CAVE_B2F": (44, 45), "ROUTE_210": (45, 46), "LUMARA_SHRINE": (47, 47),
    "CORALPORT_CITY_GYM": (9, 10), "MOSSGROVE_TOWN_GYM": (17, 18), "EMBERFALL_TOWN_GYM": (23, 24), "DRIFTWOOD_CITY_GYM": (26, 27),
    "STONEHAVEN_TOWN_GYM": (32, 33), "DUSKMOOR_TOWN_GYM": (35, 36), "LUMEN_CITY_GYM": (39, 40), "SKYREACH_TOWN_GYM": (45, 46),
    "BLOSSOM_ISLE": (32, 33), "TIDEPOOL_CAY": (33, 34), "TIDEPOOL_GROTTO": (33, 34), "HOLLOW_ROCK": (34, 34), "HOLLOW_ROCK_CAVE": (34, 35),
    "WRECK_REEF": (35, 35), "WRECK_REEF_CABINS": (35, 36), "STARFALL_ISLE": (40, 40), "STARFALL_CRATER": (40, 41),
}
PARTNERS = {}       # key -> what the second one of a pair says before and after
CORVIN = ("LUMARA_CORVIN_3", "CORVIN", "Gloam Admin", "Gloam Admin M", "Male", "Magma",
          [("Golbat", 41), ("Sableye", 41), ("Muk", 42), ("Houndoom", 43)], True, dict(iv=12))
CAPTAIN = ("LUMARA_GLOAM_LANTERNS", "GRUNT", "Team Gloam", "Gloam Grunt M", "Male", "Magma",
           [("Golbat", 35), ("Duskull", 35), ("Houndour", 36)], False, dict(iv=6))


def cast():
    """Everybody in folk.py: area -> (key, kind, team, before, beaten, after)."""
    out, grunts = {}, 6
    for area, lines in AREAS.items():
        rows = [[p.strip() for p in line.split("|")] for line in lines.strip().split("\n")]
        lo, hi = LEVELS[area]
        out[area] = []
        for i, (who, before, beaten, after, *partner) in enumerate(rows):
            name, kind, *team = who.split(None, 2)
            name, _, shown = name.partition("=")
            if name == "GRUNT":
                grunts += 1
                key = "GLOAM_GRUNT_%d" % grunts
            else:
                key = name
            top = round(lo + (hi - lo) * i / max(1, len(rows) - 1))
            mons = [t.strip() for t in team[0].split(",")]
            if partner:
                PARTNERS[key] = [p.split(" / ") for p in partner]
            out[area].append((key, shown.replace("&", " & ") or name, kind, [(m, top - (1 if len(mons) > 1 and k < len(mons) - 1 else 0)) for k, m in enumerate(mons)], before, beaten, after))
    return out


CAST = cast()


def trainers():
    out = [("LUMARA_" + key, name) + KINDS[kind][:4] + (team, False, dict(double=True) if key in PARTNERS else {}) for rows in CAST.values() for key, name, kind, team, *_ in rows]
    return out + [CORVIN, CAPTAIN]


SPOTS = {"TIDEPOOL_GROTTO": [(7, 14, LEFT, 3)], "WRECK_REEF_CABINS": [(7, 14, LEFT, 3), (11, 6, RIGHT, 3)]}      # where the search finds nothing


def folk(s, area, layout, objects, starts, avoid=(), seed=1, flag="0", crowd=11, lid=None, fixed=None):
    """Puts an area's trainers on its map and writes their scripts. Returns their keys."""
    from build_maps import obj
    from mapdata import LayoutRenderer, load_layout
    rows = CAST.get(area, [])
    if not rows:
        return []
    l, words = load_layout(layout)
    behave = LayoutRenderer(l["primary_tileset"], l["secondary_tileset"]).behavior
    keys = []
    for swim in (False, True):
        some = [t for t in rows if (t[2] in SWIMS and not fixed and "CAVE" not in area) == swim]
        if not some:
            continue
        taken = {(o["x"], o["y"]) for o in objects}
        spots = fixed or SPOTS.get(area) or caverns.people(words, l["width"], l["height"], behave, taken, list(avoid) + list(starts), len(some), list(starts), seed, swim, crowd)
        if len(spots) != len(some):
            print("%s: room for %d of %d" % (area, len(spots), len(some)))
        for (x, y, facing, sight), (key, name, kind, team, before, beaten, after) in zip(spots, some):
            e = words[y * l["width"] + x] >> 12
            look, _, look2 = KINDS[kind][4].partition("+")
            if look2:
                w = l["width"]
                sides = [(x + 1, y), (x - 1, y)] if facing in (DOWN, UP) else [(x, y + 1), (x, y - 1)]
                room = [(i, j) for i, j in sides if 0 <= i < w and not (words[j * w + i] >> 10) & 3 and words[j * w + i] >> 12 == e and (i, j) not in {(o["x"], o["y"]) for o in objects} | {p[:2] for p in spots}
                        and (i, j) not in set(avoid)]
                assert room, "%s: no room for the second one of %s" % (area, key)
                objects.append(dict(obj(G + look2, *room[0], s.partner(key, *PARTNERS[key]), facing, trainer_type="TRAINER_TYPE_NORMAL", sight=str(sight),
                                        flag="FLAG_TEMP_2" if kind.startswith("gloam") else flag), elevation=3 if e in (0, 15) else e))
            o = obj(G + look, x, y, s.trainer(key, before.split(" / "), [beaten], after.split(" / "), double=bool(look2)), facing,
                    trainer_type="TRAINER_TYPE_NORMAL", sight=str(sight), flag="FLAG_TEMP_2" if kind.startswith("gloam") else flag)
            o["elevation"] = 3 if e in (0, 15) else e
            if lid:
                o = dict(o, local_id=lid % len(keys))
            objects.append(o)
            keys.append(key)
    return keys


# --------------------------------------------------------------------------- the dungeons
BIG, ROOMY = ((4, 8), (4, 7)), ((5, 8), (4, 7))
W1, W2 = ((6, 10), (4, 8)), ((4, 8), (4, 6))


def dig(name, seed, maze, size, look, *args, **kw):
    """A cave from the first maze that has room for its doors and ladders."""
    for s in range(seed, seed + 900, 10):
        try:
            Cave(name, Maze(s, *maze, size=size), look, *args, **kw).blocks()
            return Cave(name, Maze(s, *maze, size=size), look, *args, **kw)
        except (StopIteration, AssertionError):
            pass
    raise ValueError(name)


def paint():
    """name -> painted map, in the order the player walks them"""
    from autotile import SAND
    from terrain import PALE
    red, blue = (0x348, 0x349), (0x34A, 0x34B, 0x34D)
    return {
        203: [wood("Whisperwood_South", Maze(4, 4, 5, 12, 10, (0, 4), (2, 0), 1, 2, W1), (0, 4), (2, 0), SAND, 3, 9, 10, 5, 9),
              wood("Whisperwood_North", Maze(15, 5, 4, 10, 10, (2, 3), (3, 0), 0, 2, W1), (2, 3), (3, 0), None, 2, 10, 12, 4, 7)],
        204: [dig("CinderCave_1F", 21, (5, 4, 10, 9, (1, 3), (4, 0), 1), ROOMY, "brown", [(1, 3)], downs=[(4, 0)], pools=4, stones=12, gems=[(red, 3)]),
              dig("CinderCave_B1F", 22, (5, 4, 10, 9, (4, 0), (0, 2), 0), ROOMY, "brown", ups=[(4, 0)], downs=[(0, 2)], pools=7, stones=9, gems=[(red, 5)]),
              dig("CinderCave_B2F", 23, (5, 4, 10, 9, (0, 1), (3, 3), 0), ROOMY, "brown", [(3, 3)], ups=[(0, 1)], pools=9, stones=8, gems=[(red, 7)])],
        206: [dig("EchoTunnel_1F", 31, (5, 4, 9, 9, (2, 3), (0, 0), 1), BIG, "brown", [(2, 3)], downs=[(0, 0)], sand=3, stones=14, gems=[(blue, 2)]),
              dig("EchoTunnel_B1F", 32, (5, 4, 9, 9, (0, 0), (4, 1), 0), BIG, "brown", ups=[(0, 0), (4, 1)], sand=5, stones=10, gems=[(blue, 9)]),
              dig("EchoTunnel_2F", 33, (5, 4, 9, 9, (4, 1), (1, 3), 0), BIG, "brown", [(1, 3)], downs=[(4, 1)], sand=2, stones=16, gems=[(blue, 4)])],
        207: [wood("Gloomwood_Edge", Maze(8, 5, 5, 10, 8, (0, 4), (4, 0), 1, 2, W2), (0, 4), (4, 0), None, 1, 9, 12, 5),
              wood("Gloomwood_Depths", Maze(42, 5, 5, 10, 8, (4, 4), (1, 0), 0, 2, W2), (4, 4), (1, 0), None, 2, 9, 14, 6),
              wood("Gloomwood_Heart", Maze(47, 5, 5, 10, 8, (1, 4), (3, 0), 0, 2, W2, edge=4), (1, 4), (3, 0), None, 2, 9, 14, 6)],
        208: [dig("GloamHideout_B1F", 51, (4, 3, 9, 9, (0, 2), (3, 0), 0), BIG, "grey", ups=[(0, 2)], downs=[(3, 0)], stones=8),
              dig("GloamHideout_B2F", 52, (4, 3, 9, 9, (3, 0), (1, 2), 0), BIG, "grey", ups=[(3, 0)], downs=[(1, 2)], stones=8)],
        209: [dig("FrostveinCave_1F", 61, (5, 4, 9, 9, (0, 3), (4, 0), 1), BIG, "ice", [(0, 3)], downs=[(4, 0)], ice=4, stones=14),
              dig("FrostveinCave_B1F", 62, (5, 4, 9, 9, (4, 0), (0, 0), 0), BIG, "ice", ups=[(4, 0)], downs=[(0, 0)], ice=7, stones=10),
              dig("FrostveinCave_B2F", 63, (5, 4, 9, 9, (0, 0), (3, 3), 0), BIG, "ice", [(3, 3)], ups=[(0, 0)], ice=8, stones=10)],
    }


SECS = {203: "WHISPERWOOD", 204: "CINDER CAVE", 206: "ECHO TUNNEL", 207: "GLOOMWOOD", 209: "FROSTVEIN CAVE"}
MUSIC = {203: "MUS_RG_VIRIDIAN_FOREST", 204: "MUS_MT_CHIMNEY", 206: "MUS_RG_MT_MOON", 207: "MUS_MT_PYRE", 208: "MUS_AQUA_MAGMA_HIDEOUT", 209: "MUS_RG_SEVII_CAVE"}
ITEMS = {
    "WHISPERWOOD_SOUTH": "SUPER_POTION TINY_MUSHROOM SILVER_POWDER GREAT_BALL", "WHISPERWOOD_NORTH": "BIG_MUSHROOM FULL_RESTORE ETHER SUPER_REPEL MENTAL_HERB",
    "CINDER_CAVE_1F": "BURN_HEAL ROCK_INCENSE REVIVE", "CINDER_CAVE_B1F": "HEAT_ROCK HYPER_POTION STAR_PIECE GREAT_BALL", "CINDER_CAVE_B2F": "FLAME_PLATE ELIXIR EXP_CANDY_S NUGGET",
    "ECHO_TUNNEL_1F": "SMOOTH_ROCK ULTRA_BALL HYPER_POTION", "ECHO_TUNNEL_B1F": "STARDUST STAR_PIECE FLOAT_STONE REVIVE", "ECHO_TUNNEL_2F": "ROCKY_HELMET MAX_REPEL EXP_CANDY_M ULTRA_BALL",
    "GLOOMWOOD_EDGE": "DUSK_BALL SPELL_TAG HYPER_POTION", "GLOOMWOOD_DEPTHS": "BLACK_SLUDGE BIG_MUSHROOM MAX_ETHER DUSK_BALL", "GLOOMWOOD_HEART": "REAPER_CLOTH EXP_CANDY_M REVIVE BLACK_GLASSES",
    "GLOAM_HIDEOUT_B1F": "FULL_HEAL WIDE_LENS NUGGET", "GLOAM_HIDEOUT_B2F": "BLUNDER_POLICY MAX_POTION ULTRA_BALL",
    "FROSTVEIN_CAVE_1F": "ICY_ROCK MAX_POTION NEVER_MELT_ICE", "FROSTVEIN_CAVE_B1F": "NUGGET MAX_REVIVE EXP_CANDY_L SNOWBALL", "FROSTVEIN_CAVE_B2F": "ICICLE_PLATE MAX_ELIXIR BIG_PEARL FULL_RESTORE",
}
LAND = {    # lowest level, highest level, twelve slots
    "WHISPERWOOD_SOUTH": (11, 13, "SEEDOT PETILIL KARRABLAST SHELMET SUNKERN LOTAD EXEGGCUTE COTTONEE SKITTY PIKACHU APPLIN PIKACHU"),
    "WHISPERWOOD_NORTH": (13, 15, "KARRABLAST SHELMET SEEDOT SUNKERN EXEGGCUTE PETILIL APPLIN COTTONEE PIKACHU APPLIN PIKACHU SKITTY"),
    "CINDER_CAVE_1F": (18, 20, "VULPIX TADBULB CAPSAKID HELIOPTILE UNOWN VULPIX TADBULB SMEARGLE UNOWN DITTO SMEARGLE DITTO"),
    "CINDER_CAVE_B1F": (19, 21, "VULPIX CAPSAKID TADBULB UNOWN VULPIX HELIOPTILE UNOWN SMEARGLE TADBULB DITTO CLEFAIRY DITTO"),
    "CINDER_CAVE_B2F": (20, 22, "VULPIX TADBULB CAPSAKID VULPIX UNOWN TADBULB HELIOPTILE UNOWN SMEARGLE CLEFAIRY DITTO CLEFAIRY"),
    "ECHO_TUNNEL_1F": (26, 28, "TADBULB UNOWN HELIOPTILE SHELMET MINCCINO TADBULB UNOWN CLEFAIRY MINCCINO JIGGLYPUFF DITTO CLEFAIRY"),
    "ECHO_TUNNEL_B1F": (27, 29, "TADBULB UNOWN CLEFAIRY SHELMET UNOWN TADBULB CLEFAIRY JIGGLYPUFF MINCCINO DITTO MUNNA DITTO"),
    "ECHO_TUNNEL_2F": (28, 30, "HELIOPTILE UNOWN CLEFAIRY TADBULB MINCCINO SHELMET JIGGLYPUFF CLEFAIRY UNOWN DITTO MUNNA DITTO"),
    "GLOOMWOOD_EDGE": (30, 32, "PHANTUMP PUMPKABOO EXEGGCUTE NUZLEAF POLTCHAGEIST PHANTUMP PUMPKABOO SINISTEA NUZLEAF MUNNA SHELMET MUNNA"),
    "GLOOMWOOD_DEPTHS": (31, 33, "PHANTUMP PUMPKABOO SINISTEA PHANTUMP NUZLEAF POLTCHAGEIST EXEGGCUTE PUMPKABOO MUNNA SINISTEA DITTO MUNNA"),
    "GLOOMWOOD_HEART": (32, 34, "PHANTUMP SINISTEA PUMPKABOO POLTCHAGEIST PHANTUMP PUMPKABOO MUNNA NUZLEAF SINISTEA UNOWN DITTO UNOWN"),
    "FROSTVEIN_CAVE_1F": (39, 41, "CETODDLE DELIBIRD CLEFAIRY CETODDLE UNOWN DELIBIRD MILCERY JIGGLYPUFF CLEFAIRY UNOWN DITTO JIGGLYPUFF"),
    "FROSTVEIN_CAVE_B1F": (40, 42, "CETODDLE DELIBIRD CETODDLE CLEFAIRY DELIBIRD UNOWN JIGGLYPUFF MILCERY CETODDLE UNOWN DITTO CLEFAIRY"),
    "FROSTVEIN_CAVE_B2F": (41, 43, "CETODDLE DELIBIRD CLEFAIRY CETODDLE DELIBIRD MUNNA UNOWN CLEFAIRY MILCERY JIGGLYPUFF DITTO DITTO"),
}
# Whoever lets the player's team rest: map -> label, look, before, after
REST = {
    "WHISPERWOOD_NORTH": ("Ranger", G + "PICNICKER", ["You found my clearing! Not many do.", "Sit down. The forest looks after people who sit still."],
                          ["There! Good as new. North is the side the moss grows on. Mostly."]),
    "CINDER_CAVE_B1F": ("Cook", G + "HIKER", ["Care for some stew? The lava does all the cooking!", "Mind the pot. And the floor. And the walls."],
                        ["Full? Then off you go. Come back when you're hungry!"]),
    "ECHO_TUNNEL_B1F": ("Miner", G + "MAN_2", ["Hello! …hello… There, now we've all said it.", "I keep a camp down here for tired folk. Rest a while."],
                        ["The echo says you snore. Don't worry, so do I."]),
    "GLOOMWOOD_DEPTHS": ("Keeper", G + "OLD_WOMAN", ["Shh, dear. Come close to the fire, where it's warm.", "I light the lanterns of GLOOMWOOD. Or I did, until those pointed hats came along."],
                         ["Off you go. If you see the one with my matches, give them a piece of my mind."]),
    "FROSTVEIN_CAVE_B1F": ("Climber", G + "EXPERT_F", ["Your nose is blue! Quick, under the blankets!", "I climb down here every winter. It's always winter down here."],
                           ["Warm again? Then keep moving! Standing still is for icicles."]),
}
# what lies in the way of a map's far end is written in scenes()


def const_of(name):
    """CinderCave_B1F -> CINDER_CAVE_B1F"""
    import re
    return re.sub(r"(?<=[a-z])(?=[A-Z])", "_", name).upper()


def flags():
    """These live in their own part of the save (see GetFlagPointer), from LUMARA_OTHER_FLAGS on. New ones go at the end."""
    return ["FLAG_GLOOMWOOD_LIT", "FLAG_RECEIVED_GLOOMWOOD_GIFT", "FLAG_RECEIVED_LUMEN_TOWER_GIFT"] + [
        "FLAG_ITEM_%s_%s" % (c, i) for c, items in ITEMS.items() for i in items.split()] + city.FLAGS + safari.flags()


def write_flags(root):
    names = flags()
    assert len(names) <= 0x80
    out = ["#ifndef GUARD_CONSTANTS_FLAGS_LUMARA_H\n#define GUARD_CONSTANTS_FLAGS_LUMARA_H\n",
           "// Generated by tools/lumara/wilds.py: flags stored in SaveBlock3 (see GetFlagPointer).\n", "#if MERGED_REGIONS"]
    out += ["#define %-48s (LUMARA_OTHER_FLAGS + 0x%02X)" % (n, i) for i, n in enumerate(names)] + ["#else"]
    out += ["#define %-48s 0" % n for n in names] + ["#endif\n\n#endif // GUARD_CONSTANTS_FLAGS_LUMARA_H\n"]
    open(root + "/include/constants/flags_lumara.h", "w").write("\n".join(out))


def mapsecs():
    return [("MAPSEC_" + n.replace(" ", "_"), n) for n in SECS.values()]


def positions(places):
    return {"MAPSEC_" + n.replace(" ", "_"): places["MAPSEC_ROUTE_%d" % r] for r, n in SECS.items()}


def encounters(mon):
    out = []
    for c, (lo, hi, land) in LAND.items():
        names = land.split()
        assert len(names) == 12, c
        out.append({"map": "MAP_" + c, "base_label": "g" + "".join(w.capitalize() for w in c.split("_")),
                    "land_mons": {"encounter_rate": 14 if "WOOD" in c else 7, "mons": [mon(s, lo + i // 6, hi - (11 - i) // 6) for i, s in enumerate(names)]}})
    return out


def layouts():
    """(map, layout id, primary, secondary, border or None for trees)"""
    from palettes import tileset
    global PAINTED
    PAINTED = paint()
    out = []
    for route, maps in PAINTED.items():
        for m in maps:
            pair = {203: (tileset("gTileset_General", "Moss"), tileset("gTileset_Petalburg", "Moss")), 207: (tileset("gTileset_General", "Dusk"), tileset("gTileset_Mauville", "Dusk")),
                    204: ("gTileset_General", tileset("gTileset_Cave", "Cinder")),
                    206: ("gTileset_General", tileset("gTileset_Cave", "Echo")), 209: ("gTileset_General", tileset("gTileset_Cave", "Frost"))}.get(route, ("gTileset_General", "gTileset_Cave"))
            out.append((m, "LAYOUT_" + const_of(m.name)) + pair + (getattr(m, "border", None),))
    return out


def ends(m):
    """A cave's ways in and out: first back to the dock, then on to the town."""
    sp = m.spots
    way = {"CinderCave_1F": ("exit0", "down0"), "CinderCave_B2F": ("up0", "exit0"), "EchoTunnel_1F": ("exit0", "down0"), "EchoTunnel_B1F": ("up0", "up1"),
           "EchoTunnel_2F": ("down0", "exit0"), "FrostveinCave_1F": ("exit0", "down0"), "FrostveinCave_B2F": ("up0", "exit0")}.get(m.name, ("up0", "down0"))
    return sp[way[0]], sp[way[1]]


# --------------------------------------------------------------------------- on the routes
def on_route(n, name, s, sp, coords):
    """The ends of a dungeon on its route. Returns warps as (x, y, map, warp)."""
    if n not in SECS:
        return []
    from build_maps import trigger
    first, last = PAINTED[n][0], PAINTED[n][-1]
    if n in (203, 207):
        for tag, spot, m, at in (("In", sp["wild_in"], first, (first.spots["south"][0], first.height - 4)), ("Out", sp["wild_out"], last, (last.spots["north"][0], 3))):
            x, y = spot
            s.code("EventScript_Woods" + tag, "lockall", "playse SE_EXIT", "warp MAP_%s, %d, %d" % (const_of(m.name), *at), "waitstate", "releaseall", "end")
            coords += [trigger(x + i, y, "VAR_TEMP_1", 0, "%s_EventScript_Woods%s" % (name, tag)) for i in (0, 1)]
        return []
    return [sp["wild_in"] + ("MAP_" + const_of(first.name), 0), sp["wild_out"] + ("MAP_" + const_of(last.name), 1)]


def outside(n, sp):
    """Where somebody stands on the route after walking out: towards the dock, towards the town."""
    (ax, ay), (bx, by) = sp["wild_in"], sp["wild_out"]
    return ((ax, ay + 2), (bx, by - 2)) if n in (203, 207) else ((ax, ay + 1), (bx, by + 1))


# --------------------------------------------------------------------------- maps
def maps(built, Script, fix_elevation):
    import gloam
    import seas
    from build_maps import map_json, obj, sign, trigger, warp
    out = []
    for n, row in PAINTED.items():
        dark = n in (207, 208, 209)
        for i, m in enumerate(row):
            name, const = m.name, const_of(m.name)
            s, objects, coords, warps = Script(name), [], [], []
            E = name + "_EventScript_"
            avoid = []
            if n in (203, 207):
                lead = outside(n, built["Route%d" % n].spots)
                here = {"South": m.spots["south"], "North": m.spots["north"]}
                back = ("MAP_ROUTE%d" % n,) + lead[0] if i == 0 else ("MAP_" + const_of(row[i - 1].name), row[i - 1].spots["north"][0], 3)
                on = ("MAP_ROUTE%d" % n,) + lead[1] if i == len(row) - 1 else ("MAP_" + const_of(row[i + 1].name), row[i + 1].spots["south"][0], row[i + 1].height - 4)
                for tag, dest in (("South", back), ("North", on)):
                    x, y = here[tag]
                    s.code("EventScript_Go" + tag, "lockall", "playse SE_EXIT", "warp %s, %d, %d" % dest, "waitstate", "releaseall", "end")
                    coords += [trigger(x + k, y, "VAR_TEMP_1", 0, E + "Go" + tag) for k in (0, 1)]
                starts = [(here["South"][0], m.height - 4)]
                avoid += [(here["North"][0] + k, y) for k in (0, 1) for y in range(0, 9)]
            else:
                a, b = ends(m)
                back = ("MAP_ROUTE%d" % n, {208: 0}.get(n, 0)) if i == 0 else ("MAP_" + const_of(row[i - 1].name), 1)
                on = (("MAP_GLOAM_HIDEOUT", 0) if n == 208 else ("MAP_ROUTE%d" % n, 1)) if i == len(row) - 1 else ("MAP_" + const_of(row[i + 1].name), 0)
                warps = [warp(*a, *back), warp(*b, *on)]
                starts = [a]
                avoid += [b]
            things = [m.spots[k] for k in sorted(m.spots) if k.startswith("item")]
            things += place(const, objects, starts, avoid + things, len(ITEMS[const].split()) - len(things), 9) if len(things) < len(ITEMS[const].split()) else []
            for item, (x, y) in zip(ITEMS[const].split(), things):
                label = "Item" + "".join(w.capitalize() for w in item.split("_"))
                s.code("EventScript_" + label, "finditem ITEM_" + item, "end")
                objects.append(obj(G + "ITEM_BALL", x, y, E + label, flag="FLAG_ITEM_%s_%s" % (const, item)))
            transition, rest = [], REST.get(const)
            if n == 208:
                transition += gloam.once(s, name, "CORVIN")
            elif dark:
                s.code("EventScript_HideGloam", "setflag FLAG_TEMP_2", "return")
                transition.append("call_if_set FLAG_LUMBRAL_CALMED, %sHideGloam" % E)
            scenes(name, m, s, objects, coords, transition, avoid)
            if rest:
                label, gfx, before, after = rest
                (spot,) = place(const, objects, starts, avoid, 1, 77)
                first = ["goto_if_set FLAG_GLOOMWOOD_LIT, %sKeeperThanks" % E] if n == 207 else []
                objects.append(obj(gfx, *spot, seas.rest(s, label, before, after, first), LOOK))
                if n == 207:
                    keeper(s, seas)
            folk(s, const, "LAYOUT_" + const, objects, starts, avoid, seed=n + i)
            if transition:
                s.on("ON_TRANSITION", "OnTransition", *transition, "end")
            s.write()
            fix_elevation("LAYOUT_" + const, objects)
            sec = "MAPSEC_" + (SECS[n].replace(" ", "_") if n in SECS else "ROUTE_208")
            woods = n in (203, 207)
            out.append((name, map_json("MAP_" + const, name, "LAYOUT_" + const, sec, MUSIC[n], "MAP_TYPE_ROUTE" if woods else "MAP_TYPE_UNDERGROUND", (), objects, warps, coords,
                                       weather={203: "WEATHER_SHADE", 207: "WEATHER_FOG_HORIZONTAL"}.get(n, "WEATHER_NONE"), show_name=n != 208 and i == 0, cycling=woods, escaping=n in (204, 206, 209))))
    return out + tower(Script, fix_elevation)


def place(const, objects, starts, avoid, count, seed):
    from mapdata import LayoutRenderer, load_layout
    l, words = load_layout("LAYOUT_" + const)
    behave = LayoutRenderer(l["primary_tileset"], l["secondary_tileset"]).behavior
    return [p[:2] for p in caverns.people(words, l["width"], l["height"], behave, {(o["x"], o["y"]) for o in objects}, list(avoid) + list(starts), count, starts, seed)]


def keeper(s, seas):
    """The old woman of Gloomwood, once her lanterns burn again."""
    E = s.name + "_EventScript_Keeper"
    a = s.say("KeeperThanks", ["My lanterns! You got them burning again!", "I've nothing to give but this. It has kept me company through many a dark night."])
    b = s.say("KeeperHappy", ["See how the mist keeps away from the light? Rest here whenever you like, dear."])
    s.code("EventScript_KeeperThanks", "goto_if_set FLAG_RECEIVED_GLOOMWOOD_GIFT, %sHappy" % E, seas.box(a), "giveitem ITEM_LEFTOVERS",
           "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "setflag FLAG_RECEIVED_GLOOMWOOD_GIFT", "goto %sHappy" % E)
    s.code("EventScript_KeeperHappy", seas.box(b), "closemessage", "fadescreen FADE_TO_BLACK", "special HealPlayerParty", "playfanfare MUS_HEAL", "waitfanfare",
           "fadescreen FADE_FROM_BLACK", "release", "end")


def scenes(name, m, s, objects, coords, transition, avoid):
    """Team Gloam's part in the two dark dungeons."""
    from build_maps import obj, trigger
    E = name + "_EventScript_"
    if name.startswith("Gloomwood"):
        s.code("EventScript_Lit", "setweather WEATHER_SHADE", "return")
        transition.append("call_if_set FLAG_GLOOMWOOD_LIT, %sLit" % E)
    if name == "Gloomwood_Heart":
        x = m.spots["north"][0]
        s.code("EventScript_HideCaptain", "setflag FLAG_TEMP_3", "setvar VAR_TEMP_2, 0", "return")
        transition += ["setvar VAR_TEMP_2, 1", "call_if_set FLAG_GLOOMWOOD_LIT, %sHideCaptain" % E]
        a = s.say("LanternsIntro", ["Psst! Isn't it lovely and dark in here?", "ADMIN VESPER told us to put out every lantern in GLOOMWOOD. It took all night, and I burned my thumb!",
                                    "You're not going to light them again. Not while I've got the matches!"])
        b = s.say("LanternsDefeat", ["Ow! My other thumb!"])
        c = s.say("LanternsAfter", ["Fine! Take the matches! ADMIN VESPER is waiting up ahead anyway.", "She said the dark would keep us safe. It's just been cold."])
        d = s.say("LanternsLit", ["{PLAYER} lit the first lantern… and one by one, the others began to glow.", "The mist over GLOOMWOOD lifted!"])
        s.code("EventScript_Lanterns", "lockall", "playbgm MUS_ENCOUNTER_MAGMA, FALSE", "applymovement LOCALID_GLOOMWOOD_CAPTAIN, Common_Movement_ExclamationMark", "waitmovement 0",
               "msgbox %s, MSGBOX_DEFAULT" % a, "trainerbattle_no_intro TRAINER_LUMARA_GLOAM_LANTERNS, %s" % b, "msgbox %s, MSGBOX_DEFAULT" % c, "closemessage",
               "fadescreen FADE_TO_BLACK", "setflag FLAG_TEMP_3", "setvar VAR_TEMP_2, 0", "setflag FLAG_GLOOMWOOD_LIT", "removeobject LOCALID_GLOOMWOOD_CAPTAIN", "playse SE_EXIT",
               "setweather WEATHER_SHADE", "doweather", "delay 40", "fadescreen FADE_FROM_BLACK", "fadedefaultbgm", "msgbox %s, MSGBOX_DEFAULT" % d, "releaseall", "end")
        objects.append(obj(G + "GLOAM_MEMBER_M", x, 4, E + "Lanterns", DOWN, local_id="LOCALID_GLOOMWOOD_CAPTAIN", flag="FLAG_TEMP_3"))
        coords += [trigger(x + k, 5, "VAR_TEMP_2", 1, E + "Lanterns") for k in (0, 1)]
    if name == "FrostveinCave_B2F":
        x, y = m.spots["exit0"]
        s.code("EventScript_HideCorvin", "setflag FLAG_TEMP_3", "setvar VAR_TEMP_2, 0", "return")
        transition += ["setvar VAR_TEMP_2, 1", "checktrainerflag TRAINER_LUMARA_CORVIN_3", "call_if TRUE, %sHideCorvin" % E,
                       "call_if_set FLAG_LUMBRAL_CALMED, %sHideCorvin" % E]
        a = s.say("CorvinIntro", ["CORVIN: You again. I hoped the cold would keep the noise away.",
                                  "Do you see how the ice glows? When the star fell, some of its light froze in here.",
                                  "LUMBRAL will smell it from the bottom of the sea. We only need one piece to call it.",
                                  "And I have it. You may leave now, or be quiet the hard way."])
        b = s.say("CorvinDefeat", ["CORVIN: …Loud. So loud."])
        c = s.say("CorvinAfter", ["CORVIN: Keep the cave. The ice is already on its way to SELWYN, at SUMMIT ISLE.",
                                  "Listen, trainer. That's the last sound this island will make. A drip. Then nothing."])
        s.code("EventScript_Corvin", "lockall", "playbgm MUS_ENCOUNTER_MAGMA, FALSE", "applymovement LOCALID_FROSTVEIN_CORVIN, Common_Movement_FacePlayer", "waitmovement 0",
               "applymovement LOCALID_FROSTVEIN_CORVIN, Common_Movement_ExclamationMark", "waitmovement 0", "applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp", "waitmovement 0",
               "msgbox %s, MSGBOX_DEFAULT" % a, "trainerbattle_no_intro TRAINER_LUMARA_CORVIN_3, %s" % b, "msgbox %s, MSGBOX_DEFAULT" % c, "closemessage",
               "fadescreen FADE_TO_BLACK", "setflag FLAG_TEMP_3", "setvar VAR_TEMP_2, 0", "removeobject LOCALID_FROSTVEIN_CORVIN", "playse SE_EXIT", "delay 30",
               "fadescreen FADE_FROM_BLACK", "fadedefaultbgm", "releaseall", "end")
        spot = (x, y - 2)
        assert m.walk(spot) and m.walk((x, y - 1)), "Corvin has no room"
        objects.append(obj(G + "GLOAM_ADMIN_M", *spot, E + "Corvin", DOWN, local_id="LOCALID_FROSTVEIN_CORVIN", flag="FLAG_TEMP_3"))
        coords += [trigger(*p, "VAR_TEMP_2", 1, E + "Corvin") for p in ((x, y - 1), (x - 1, y), (x + 1, y)) if m.walk(p)]


# --------------------------------------------------------------------------- gyms and the first maps
# Rooms with a puzzle keep to the places Hoenn's own trainers stand in, or to the edges.
GYM_SPOTS = {2: [(5, 17, LEFT, 1), (1, 10, UP, 3), (9, 8, DOWN, 2)], 4: [(5, 22, RIGHT, 2), (11, 23, LEFT, 2), (12, 3, LEFT, 2)],
             5: [(9, 16, LEFT, 3), (1, 6, DOWN, 3), (9, 4, LEFT, 3)], 6: [(14, 12, RIGHT, 2), (16, 9, DOWN, 3), (15, 3, DOWN, 3)],
             7: [(4, 29, UP, 1), (22, 25, UP, 1), (25, 22, UP, 1)]}


def gym(s, n, area, c, objects, warps, coords):
    avoid = [c["leader"], c["guide"]] + c["statues"] + [(w["x"], w["y"]) for w in warps] + [(e["x"], e["y"]) for e in coords]
    folk(s, area, c["layout"], objects, [c["exits"][0]], avoid, seed=n, fixed=GYM_SPOTS.get(n))


FIRST = {"Route201": ("ROUTE_201", "LAYOUT_ROUTE201", (11, 38)), "Route202": ("ROUTE_202", "LAYOUT_ROUTE202", (11, 19)),
         "CoralportCity_Gym": ("CORALPORT_CITY_GYM", "LAYOUT_CORALPORT_CITY_GYM", (4, 20))}
SCRIPTS = {}


def first_maps(out):
    """Adds folk to maps whose scripts are written by hand; theirs go to first_scripts()."""
    from lumara_gen import Script
    for name, (area, layout, start) in FIRST.items():
        data = dict(out)[name]
        s = SCRIPTS[name] = Script(name + "Folk")
        avoid = [(e["x"], e["y"]) for k in ("warp_events", "coord_events", "bg_events") for e in data[k]]
        if name == "Route202":      # the way in from Route 201 and out to the city
            avoid += [(x, y) for x in (11, 12) for y in range(13, 20)] + [(47, y) for y in range(8, 14)]
        folk(s, area, layout, data["object_events"], [start], avoid, seed=3)


def first_scripts(Script):
    return list(SCRIPTS.values())


# --------------------------------------------------------------------------- Lumen Tower
FLOORS = [  # layout, stairs down, stairs up
    ("LUMEN_TOWER_2F", "LAYOUT_RUSTBORO_CITY_DEVON_CORP_2F", (14, 1), (2, 1)), ("LUMEN_TOWER_3F", "LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_3F", (13, 1), (16, 1)),
    ("LUMEN_TOWER_4F", "LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_4F", (16, 1), (13, 1)), ("LUMEN_TOWER_5F", "LAYOUT_MOSSDEEP_CITY_SPACE_CENTER_2F", (13, 1), None)]


def tower(Script, fix_elevation):
    import seas
    from build_maps import map_json, obj, warp
    out = []
    for i, (const, layout, down, up) in enumerate(FLOORS):
        name = "LumenTower_%s" % const[-2:]
        s, objects = Script(name), []
        warps = [warp(*down, *(("MAP_LUMEN_CITY_HOUSE2", 2) if i == 0 else ("MAP_" + FLOORS[i - 1][0], 1)))]
        if up:
            warps.append(warp(*up, "MAP_" + FLOORS[i + 1][0], 0))
        else:
            objects.append(obj(G + "SCIENTIST_1", 7, 1 + 1, seas.giver(s, "Watcher", "FLAG_RECEIVED_LUMEN_TOWER_GIFT", "CHOICE_SCARF", [
                "You walked? All the way up? Nobody walks up!", "I count the city's lights from here. Nine hundred and ninety-nine tonight.",
                "Here, wear this on the way down. It makes the stairs go faster."], ["There's number one thousand! That's the reflection in your eyes. It still counts."]), DOWN))
        folk(s, const, layout, objects, [(down[0], down[1] + 1)], [up] if up else [], seed=i + 5, crowd=14)
        s.write()
        out.append((name, map_json("MAP_" + const, name, layout, "MAPSEC_LUMEN_CITY", "MUS_RG_SILPH", "MAP_TYPE_INDOOR", objects=fix_elevation(layout, objects), warps=warps,
                                   show_name=False, cycling=False)))
    return out


# --------------------------------------------------------------------------- check
def check(maps):
    """Walks every dungeon from its south end: everything must be reachable, and the far end must lie at the end of it."""
    from mapdata import load_layout
    data = {m["id"]: m for _, m in maps}
    bad = []
    for n, row in PAINTED.items():
        ids = ["MAP_" + const_of(m.name) for m in row]
        first = data[ids[0]]
        start = (row[0].spots["south"][0], row[0].height - 4) if n in (203, 207) else (first["warp_events"][0]["x"], first["warp_events"][0]["y"])
        seen, todo, done = {(ids[0],) + start}, [(ids[0],) + start], False
        grid = {}
        for i in ids:
            l, b = load_layout(data[i]["layout"])
            grid[i] = l["width"], l["height"], b, {(o["x"], o["y"]) for o in data[i]["object_events"] if "ITEM_BALL" not in o["graphics_id"] and o["flag"] != "FLAG_TEMP_3"}
        while todo:
            i, x, y = todo.pop()
            jump = [(w["dest_map"], int(w["dest_warp_id"])) for w in data[i]["warp_events"] if (w["x"], w["y"]) == (x, y)]
            for dest, k in jump:
                if dest in data and dest in ids:
                    w = data[dest]["warp_events"][k]
                    p = (dest, w["x"], w["y"])
                    if p not in seen:
                        seen.add(p)
                        todo.append(p)
                elif i == ids[-1]:
                    done = True
            if n in (203, 207) and (x, y) == PAINTED[n][ids.index(i)].spots["north"]:
                k = ids.index(i)
                if k == len(ids) - 1:
                    done = True
                else:
                    p = (ids[k + 1], row[k + 1].spots["south"][0], row[k + 1].height - 4)
                    if p not in seen:
                        seen.add(p)
                        todo.append(p)
            w, h, b, block = grid[i]
            for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= p[0] < w and 0 <= p[1] < h and not b[p[1] * w + p[0]] >> 10 & 3 and p not in block and (i,) + p not in seen:
                    seen.add((i,) + p)
                    todo.append((i,) + p)
        if not done:
            bad.append("%s: no way through" % row[0].name)
        for i in ids:
            for k in ("object_events", "warp_events", "coord_events"):
                for e in data[i][k]:
                    x, y = e["x"], e["y"]
                    if not {(i, x, y), (i, x + 1, y), (i, x - 1, y), (i, x, y + 1), (i, x, y - 1)} & seen:
                        bad.append("%s: %s at %d,%d is out of reach" % (i, k, x, y))
    return bad


def busy(name, m):
    """No screen may hold more people and things than the game can show (16, with the player)."""
    p = [(o["x"], o["y"]) for o in m["object_events"]]
    most = max([sum(1 for q in p if abs(q[0] - a) <= 9 and abs(q[1] - b) <= 8) for a, b in p] or [0])
    return ["%s: %d things on one screen" % (name, most)] * (most > 15) + ["%s: %d objects" % (name, len(p))] * (len(p) > 64)
