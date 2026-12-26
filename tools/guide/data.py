"""Reads the game's own files for the printable guide: wild Pokémon, trainers' teams, HM moves."""
import json
import os
import re
from collections import OrderedDict, defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf8") as f:
        return f.read()


def obtainable():
    return re.findall(r"NATIONAL_DEX_(\w+), ", read("src/obtainable_species.c"))


# Places in the order a player meets them: (name in the guide, map constants without MAP_, note).
KANTO = """Route 1: ROUTE1
Route 22: ROUTE22
Viridian City: VIRIDIAN_CITY
Pallet Town: PALLET_TOWN
Route 2: ROUTE2
Viridian Forest: VIRIDIAN_FOREST
Route 3: ROUTE3
Mt. Moon: MT_MOON_1F MT_MOON_B1F MT_MOON_B2F
Route 4: ROUTE4
Cerulean City: CERULEAN_CITY
Route 24: ROUTE24
Route 25: ROUTE25
Route 5: ROUTE5
Route 6: ROUTE6
Vermilion City: VERMILION_CITY
S.S. Anne dock: SSANNE_EXTERIOR
Route 11: ROUTE11
Diglett's Cave: DIGLETTS_CAVE_B1F
Route 9: ROUTE9
Route 10: ROUTE10
Rock Tunnel: ROCK_TUNNEL_1F ROCK_TUNNEL_B1F
Route 8: ROUTE8
Route 7: ROUTE7
Celadon City: CELADON_CITY
Pokémon Tower: POKEMON_TOWER_3F POKEMON_TOWER_4F POKEMON_TOWER_5F POKEMON_TOWER_6F POKEMON_TOWER_7F
Route 16: ROUTE16
Route 17: ROUTE17
Route 18: ROUTE18
Route 12: ROUTE12
Route 13: ROUTE13
Route 14: ROUTE14
Route 15: ROUTE15
Fuchsia City: FUCHSIA_CITY
Safari Zone: SAFARI_ZONE_CENTER SAFARI_ZONE_EAST SAFARI_ZONE_NORTH_FRLG SAFARI_ZONE_WEST
Power Plant: POWER_PLANT
Route 19: ROUTE19
Route 20: ROUTE20
Seafoam Islands: SEAFOAM_ISLANDS_1F SEAFOAM_ISLANDS_B1F SEAFOAM_ISLANDS_B2F SEAFOAM_ISLANDS_B3F SEAFOAM_ISLANDS_B4F
Cinnabar Island: CINNABAR_ISLAND
Pokémon Mansion: POKEMON_MANSION_1F POKEMON_MANSION_2F POKEMON_MANSION_3F POKEMON_MANSION_B1F
Route 21: ROUTE21_NORTH ROUTE21_SOUTH
One Island: ONE_ISLAND ONE_ISLAND_KINDLE_ROAD ONE_ISLAND_TREASURE_BEACH
Mt. Ember: MT_EMBER_EXTERIOR MT_EMBER_SUMMIT_PATH_1F MT_EMBER_SUMMIT_PATH_2F MT_EMBER_SUMMIT_PATH_3F
Two Island (Cape Brink): TWO_ISLAND_CAPE_BRINK
Three Island: THREE_ISLAND_BOND_BRIDGE THREE_ISLAND_PORT THREE_ISLAND_BERRY_FOREST
Route 23: ROUTE23
Victory Road: VICTORY_ROAD_1F_FRLG VICTORY_ROAD_2F VICTORY_ROAD_3F
* Mt. Ember (Ruby Path): MT_EMBER_RUBY_PATH_1F MT_EMBER_RUBY_PATH_B1F MT_EMBER_RUBY_PATH_B2F MT_EMBER_RUBY_PATH_B3F MT_EMBER_RUBY_PATH_B1F_STAIRS MT_EMBER_RUBY_PATH_B2F_STAIRS
* Four Island: FOUR_ISLAND
* Icefall Cave: FOUR_ISLAND_ICEFALL_CAVE_ENTRANCE FOUR_ISLAND_ICEFALL_CAVE_1F FOUR_ISLAND_ICEFALL_CAVE_B1F FOUR_ISLAND_ICEFALL_CAVE_BACK
* Five Island: FIVE_ISLAND FIVE_ISLAND_RESORT_GORGEOUS FIVE_ISLAND_WATER_LABYRINTH FIVE_ISLAND_MEADOW FIVE_ISLAND_MEMORIAL_PILLAR
* Lost Cave: FIVE_ISLAND_LOST_CAVE_ROOM1 FIVE_ISLAND_LOST_CAVE_ROOM2 FIVE_ISLAND_LOST_CAVE_ROOM3 FIVE_ISLAND_LOST_CAVE_ROOM4 FIVE_ISLAND_LOST_CAVE_ROOM5 FIVE_ISLAND_LOST_CAVE_ROOM6 FIVE_ISLAND_LOST_CAVE_ROOM7 FIVE_ISLAND_LOST_CAVE_ROOM8 FIVE_ISLAND_LOST_CAVE_ROOM9 FIVE_ISLAND_LOST_CAVE_ROOM10 FIVE_ISLAND_LOST_CAVE_ROOM11 FIVE_ISLAND_LOST_CAVE_ROOM12 FIVE_ISLAND_LOST_CAVE_ROOM13 FIVE_ISLAND_LOST_CAVE_ROOM14
* Six Island: SIX_ISLAND_OUTCAST_ISLAND SIX_ISLAND_GREEN_PATH SIX_ISLAND_WATER_PATH SIX_ISLAND_RUIN_VALLEY SIX_ISLAND_PATTERN_BUSH SIX_ISLAND_ALTERING_CAVE
* Seven Island: SEVEN_ISLAND_TRAINER_TOWER SEVEN_ISLAND_SEVAULT_CANYON_ENTRANCE SEVEN_ISLAND_SEVAULT_CANYON SEVEN_ISLAND_TANOBY_RUINS
* Tanoby Chambers: SEVEN_ISLAND_TANOBY_RUINS_MONEAN_CHAMBER SEVEN_ISLAND_TANOBY_RUINS_LIPTOO_CHAMBER SEVEN_ISLAND_TANOBY_RUINS_WEEPTH_CHAMBER SEVEN_ISLAND_TANOBY_RUINS_DILFORD_CHAMBER SEVEN_ISLAND_TANOBY_RUINS_SCUFIB_CHAMBER SEVEN_ISLAND_TANOBY_RUINS_RIXY_CHAMBER SEVEN_ISLAND_TANOBY_RUINS_VIAPOIS_CHAMBER
* Cerulean Cave: CERULEAN_CAVE_1F CERULEAN_CAVE_2F CERULEAN_CAVE_B1F"""

HOENN = """Route 101: ROUTE101
Route 103: ROUTE103
Route 102: ROUTE102
Petalburg City: PETALBURG_CITY
Route 104: ROUTE104
Petalburg Woods: PETALBURG_WOODS
Route 116: ROUTE116
Rusturf Tunnel: RUSTURF_TUNNEL
Dewford Town: DEWFORD_TOWN
Route 106: ROUTE106
Route 107: ROUTE107
Granite Cave: GRANITE_CAVE_1F GRANITE_CAVE_B1F GRANITE_CAVE_B2F GRANITE_CAVE_STEVENS_ROOM
Slateport City: SLATEPORT_CITY
Route 109: ROUTE109
Route 110: ROUTE110
Route 117: ROUTE117
Route 111: ROUTE111
Mirage Tower: MIRAGE_TOWER_1F MIRAGE_TOWER_2F MIRAGE_TOWER_3F MIRAGE_TOWER_4F
Route 112: ROUTE112
Fiery Path: FIERY_PATH
Route 113: ROUTE113
Route 114: ROUTE114
Meteor Falls: METEOR_FALLS_1F_1R METEOR_FALLS_1F_2R METEOR_FALLS_B1F_1R METEOR_FALLS_B1F_2R
Route 115: ROUTE115
Jagged Pass: JAGGED_PASS
Route 105: ROUTE105
Route 108: ROUTE108
Abandoned Ship: ABANDONED_SHIP_ROOMS_B1F ABANDONED_SHIP_HIDDEN_FLOOR_CORRIDORS
New Mauville: NEW_MAUVILLE_ENTRANCE NEW_MAUVILLE_INSIDE
Route 118: ROUTE118
Route 119: ROUTE119
Route 120: ROUTE120
Route 121: ROUTE121
Safari Zone: SAFARI_ZONE_SOUTH SAFARI_ZONE_SOUTHWEST SAFARI_ZONE_NORTH SAFARI_ZONE_NORTHWEST
Route 122: ROUTE122
Route 123: ROUTE123
Mt. Pyre: MT_PYRE_1F MT_PYRE_2F MT_PYRE_3F MT_PYRE_4F MT_PYRE_5F MT_PYRE_6F MT_PYRE_EXTERIOR MT_PYRE_SUMMIT
Lilycove City: LILYCOVE_CITY
Magma Hideout: MAGMA_HIDEOUT_1F MAGMA_HIDEOUT_2F_1R MAGMA_HIDEOUT_2F_2R MAGMA_HIDEOUT_3F_1R MAGMA_HIDEOUT_3F_2R MAGMA_HIDEOUT_4F MAGMA_HIDEOUT_3F_3R MAGMA_HIDEOUT_2F_3R
Route 124: ROUTE124 UNDERWATER_ROUTE124
Mossdeep City: MOSSDEEP_CITY
Route 125: ROUTE125
Shoal Cave: SHOAL_CAVE_LOW_TIDE_STAIRS_ROOM SHOAL_CAVE_LOW_TIDE_LOWER_ROOM SHOAL_CAVE_LOW_TIDE_INNER_ROOM SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM SHOAL_CAVE_LOW_TIDE_ICE_ROOM
Route 126: ROUTE126 UNDERWATER_ROUTE126
Route 127: ROUTE127
Route 128: ROUTE128
Seafloor Cavern: SEAFLOOR_CAVERN_ENTRANCE SEAFLOOR_CAVERN_ROOM1 SEAFLOOR_CAVERN_ROOM2 SEAFLOOR_CAVERN_ROOM3 SEAFLOOR_CAVERN_ROOM4 SEAFLOOR_CAVERN_ROOM5 SEAFLOOR_CAVERN_ROOM6 SEAFLOOR_CAVERN_ROOM7 SEAFLOOR_CAVERN_ROOM8
Sootopolis City: SOOTOPOLIS_CITY
Cave of Origin: CAVE_OF_ORIGIN_ENTRANCE CAVE_OF_ORIGIN_1F
Sky Pillar: SKY_PILLAR_1F SKY_PILLAR_3F SKY_PILLAR_5F
Route 129: ROUTE129
Route 130: ROUTE130
Route 131: ROUTE131
Pacifidlog Town: PACIFIDLOG_TOWN
Route 132: ROUTE132
Route 133: ROUTE133
Route 134: ROUTE134
Ever Grande City: EVER_GRANDE_CITY
Victory Road: VICTORY_ROAD_1F VICTORY_ROAD_B1F VICTORY_ROAD_B2F
* Safari Zone (new area): SAFARI_ZONE_SOUTHEAST SAFARI_ZONE_NORTHEAST
* Desert Underpass: DESERT_UNDERPASS
* Steven's Cave (Meteor Falls): METEOR_FALLS_STEVENS_CAVE
* Altering Cave (Route 103): ALTERING_CAVE
* Artisan Cave (Battle Frontier): ARTISAN_CAVE_B1F ARTISAN_CAVE_1F"""

LUMARA = """Route 201: ROUTE201
Route 202: ROUTE202
Route 203: ROUTE203
Whisperwood: WHISPERWOOD_SOUTH WHISPERWOOD_NORTH
Route 204: ROUTE204
Cinder Cave: CINDER_CAVE_1F CINDER_CAVE_B1F CINDER_CAVE_B2F
Route 205: ROUTE205
Safari Zone, Meadow: SAFARI_MEADOW
Safari Zone, Marsh: SAFARI_MARSH
Safari Zone, Rocks: SAFARI_ROCKS
Safari Zone, Forest: SAFARI_FOREST
Route 206: ROUTE206
Echo Tunnel: ECHO_TUNNEL_1F ECHO_TUNNEL_B1F ECHO_TUNNEL_2F
Blossom Isle (Surf): BLOSSOM_ISLE
Tidepool Cay (Surf): TIDEPOOL_CAY TIDEPOOL_GROTTO
Hollow Rock (Surf): HOLLOW_ROCK HOLLOW_ROCK_CAVE
Route 207: ROUTE207
Gloomwood: GLOOMWOOD_EDGE GLOOMWOOD_DEPTHS GLOOMWOOD_HEART
Wreck Reef (Surf): WRECK_REEF WRECK_REEF_CABINS
Route 208: ROUTE208
Route 209: ROUTE209
Frostvein Cave: FROSTVEIN_CAVE_1F FROSTVEIN_CAVE_B1F FROSTVEIN_CAVE_B2F
Starfall Isle (Surf): STARFALL_ISLE STARFALL_CRATER
Route 210: ROUTE210"""

UNUSED = {"CAVE_OF_ORIGIN_UNUSED_RUBY_SAPPHIRE_MAP%d" % n for n in (1, 2, 3)}


def places(text):
    """[(name, after the League?, [maps])]"""
    rows = []
    for line in text.splitlines():
        name, maps = line.rsplit(": ", 1)
        rows.append((name.lstrip("* "), name.startswith("*"), maps.split()))
    return rows


def wild():
    """map -> {method: {species: [lowest, highest, percent]}}. The first table of a map is the one the game starts with."""
    group = json.loads(read("src/data/wild_encounters.json"))["wild_encounter_groups"][0]
    fields = {f["type"]: f for f in group["fields"]}
    out = OrderedDict()
    for enc in group["encounters"]:
        name = enc["map"][4:]
        if name in out or enc["base_label"].endswith("_LeafGreen"):
            continue
        out[name] = methods = OrderedDict()
        for field, label in (("land_mons", "Grass"), ("water_mons", "Surf"), ("rock_smash_mons", "Rock Smash"), ("fishing_mons", None)):
            if field not in enc:
                continue
            rates = fields[field]["encounter_rates"]
            groups = {label: range(len(rates))} if label else {{"old_rod": "Old Rod", "good_rod": "Good Rod", "super_rod": "Super Rod"}[k]: v
                                                               for k, v in fields[field]["groups"].items()}
            for method, slots in groups.items():
                table = methods.setdefault(method, OrderedDict())
                for i in slots:
                    m = enc[field]["mons"][i]
                    row = table.setdefault(m["species"][8:], [99, 0, 0])
                    row[:] = min(row[0], m["min_level"]), max(row[1], m["max_level"]), row[2] + rates[i]
    return out


def merged(maps, table):
    """The floors of one place put together: method -> {species: [lowest, highest, lowest %, highest %]}"""
    out = OrderedDict()
    for m in maps:
        for method, mons in table[m].items():
            for s, (lo, hi, pct) in mons.items():
                r = out.setdefault(method, OrderedDict()).setdefault(s, [99, 0, 0, 0])
                r[:] = min(r[0], lo), max(r[1], hi), min(r[2] or 101, pct), max(r[3], pct)
    return out


def trainers():
    out = {}
    for path in ("trainers.party", "trainers_frlg.party", "trainers_lumara.party"):
        text = read("src/data/" + path)
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        for m in re.finditer(r"^=== TRAINER_(\w+) ===\n(.*?)(?=^=== |\Z)", text, re.S | re.M):
            head, *mons = re.split(r"\n\s*\n", m[2].strip())
            info = dict(l.split(": ", 1) for l in head.splitlines() if ": " in l)
            team = []
            for mon in mons:
                first = mon.splitlines()[0]
                name = re.sub(r"\s*\((M|F)\)", "", first.split("@")[0]).strip()
                name = re.search(r"\((.+)\)", name)[1] if "(" in name else name
                level = re.search(r"^Level: (\d+)", mon, re.M)
                team.append((name, int(level[1]) if level else 100))
            out[m[1]] = (info, team)
    return out


def check():
    table = wild()
    listed = [m for t in (KANTO, HOENN, LUMARA) for _, _, ms in places(t) for m in ms]
    assert len(listed) == len(set(listed)), [m for m in listed if listed.count(m) > 1]
    assert set(listed) == set(table) - UNUSED, (set(listed) ^ (set(table) - UNUSED))


if __name__ == "__main__":
    check()
    table = wild()
    for region, text in (("KANTO", KANTO), ("HOENN", HOENN), ("LUMARA", LUMARA)):
        for rods in (("Grass", "Old Rod"), None):
            seen = []
            print(region, "grass and Old Rod" if rods else "everything")
            for name, late, maps in places(text):
                new = [s for meth, mons in merged(maps, table).items() if not rods or meth in rods for s in mons if s not in seen]
                new = list(dict.fromkeys(new))
                seen += new
                if new:
                    print("  %-28s %2d %s %s" % (name, len(seen), "*" if late else " ", " ".join(new)))
