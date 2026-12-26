"""Builds the printable guide: cd tools/guide && python3 build_guide.py OUT.pdf

Wild Pokémon, teams, levels and HM learners are read from the game's files (data.py).
The gift, trade and item lists below are written by hand; check_facts() compares them with the scripts.
"""
import base64
import html
import io
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image

import data
from data import ROOT, read

NAMES = {"UNOWN": "Unown", "PICHU": "Pichu"}
TYPES_NOTE = "Can evolve in this game: Pichu, Cleffa and Igglybuff (friendship), Lotad and Seedot (Lv. 14)."

GYMS = {
    "Kanto": [("Pewter City", "Brock", "Rock", "Boulder", "LEADER_BROCK", "Flash"), ("Cerulean City", "Misty", "Water", "Cascade", "LEADER_MISTY", "Cut"),
              ("Vermilion City", "Lt. Surge", "Electric", "Thunder", "LEADER_LT_SURGE", "Fly"), ("Celadon City", "Erika", "Grass", "Rainbow", "LEADER_ERIKA", "Strength"),
              ("Fuchsia City", "Koga", "Poison", "Soul", "LEADER_KOGA", "Surf"), ("Saffron City", "Sabrina", "Psychic", "Marsh", "LEADER_SABRINA", "Rock Smash"),
              ("Cinnabar Island", "Blaine", "Fire", "Volcano", "LEADER_BLAINE", "Waterfall"), ("Viridian City", "Giovanni", "Ground", "Earth", "LEADER_GIOVANNI", "")],
    "Hoenn": [("Rustboro City", "Roxanne", "Rock", "Stone", "ROXANNE_1", "Cut"), ("Dewford Town", "Brawly", "Fighting", "Knuckle", "BRAWLY_1", "Flash"),
              ("Mauville City", "Wattson", "Electric", "Dynamo", "WATTSON_1", "Rock Smash"), ("Lavaridge Town", "Flannery", "Fire", "Heat", "FLANNERY_1", "Strength"),
              ("Petalburg City", "Norman", "Normal", "Balance", "NORMAN_1", "Surf"), ("Fortree City", "Winona", "Flying", "Feather", "WINONA_1", "Fly"),
              ("Mossdeep City", "Tate & Liza", "Psychic", "Mind", "TATE_AND_LIZA_1", "Dive"), ("Sootopolis City", "Juan", "Water", "Rain", "JUAN_1", "Waterfall")],
    "Lumara": [("Coralport City", "Marlo", "Electric", "Spark", "MARLO_1", "Cut"), ("Mossgrove Town", "Fen", "Grass", "Bloom", "LUMARA_FEN", "Flash"),
               ("Emberfall Town", "Brann", "Fire", "Ember", "LUMARA_BRANN", "Rock Smash"), ("Driftwood City", "Nerissa", "Water", "Tide", "LUMARA_NERISSA", "Strength"),
               ("Stonehaven Town", "Garrow", "Rock", "Cairn", "LUMARA_GARROW", "Surf"), ("Duskmoor Town", "Morwen", "Ghost", "Shade", "LUMARA_MORWEN", "Fly"),
               ("Lumen City", "Orin", "Psychic", "Prism", "LUMARA_ORIN", "Dive"), ("Skyreach Town", "Tavia", "Dragon", "Scale", "LUMARA_TAVIA", "Waterfall")],
}
LEAGUE = {
    "Kanto": [("Lorelei", "Ice", "ELITE_FOUR_LORELEI"), ("Bruno", "Fighting", "ELITE_FOUR_BRUNO"), ("Agatha", "Ghost", "ELITE_FOUR_AGATHA"), ("Lance", "Dragon", "ELITE_FOUR_LANCE"),
              ("Your rival, if you began with Pansage", "Mixed", "CHAMPION_FIRST_CHARMANDER"), ("Your rival, if you began with Pansear", "Mixed", "CHAMPION_FIRST_SQUIRTLE"),
              ("Your rival, if you began with Panpour", "Mixed", "CHAMPION_FIRST_BULBASAUR")],
    "Hoenn": [("Sidney", "Dark", "SIDNEY"), ("Phoebe", "Ghost", "PHOEBE"), ("Glacia", "Ice", "GLACIA"), ("Drake", "Dragon", "DRAKE"), ("Champion Wallace", "Water", "WALLACE")],
    "Lumara": [("Elowen", "Fairy", "LUMARA_ELOWEN"), ("Rurik", "Ice", "LUMARA_RURIK"), ("Vesta", "Steel", "LUMARA_VESTA"), ("Nyx", "Dark", "LUMARA_NYX"), ("Champion Calder", "Mixed", "LUMARA_CALDER")],
}
# (HM move, where, map the script is in)
HMS = {
    "Kanto": [("Cut", "Vermilion City: the captain of the S.S. Anne", "SSAnne_CaptainsOffice_Frlg"),
              ("Flash", "Route 2, east gate: Oak's aide, once you have caught 10 kinds", "Route2_EastBuilding_Frlg"),
              ("Fly", "Route 16: the house behind the Cut tree", "Route16_House_Frlg"), ("Strength", "Fuchsia City: the Warden, for his Gold Teeth", "FuchsiaCity_WardensHouse_Frlg"),
              ("Surf", "Fuchsia City Safari Zone: the Secret House in the west area", "SafariZone_SecretHouse_Frlg"),
              ("Rock Smash", "One Island: Ember Spa on Kindle Road", "OneIsland_KindleRoad_EmberSpa_Frlg"),
              ("Waterfall", "Four Island: Icefall Cave (only after the Lumara League)", "item_ball_scripts_frlg")],
    "Hoenn": [("Cut", "Rustboro City: the Cutter's house", "RustboroCity_CuttersHouse"), ("Flash", "Granite Cave 1F: the hiker by the entrance", "GraniteCave_1F"),
              ("Rock Smash", "Mauville City: the house beside the Poké Mart", "MauvilleCity_House1"), ("Strength", "Rusturf Tunnel: clear the rocks with Rock Smash", "RusturfTunnel"),
              ("Surf", "Petalburg City: Wally's father, after you beat Norman", "PetalburgCity_WallysHouse"), ("Fly", "Route 119: your rival, after the Weather Institute", "Route119"),
              ("Dive", "Mossdeep City: Steven, after the Space Center", "MossdeepCity_StevensHouse"), ("Waterfall", "Sootopolis City: Wallace, once Rayquaza has calmed the storm", "SootopolisCity")],
}
# (item, where, what it is for, map the script is in, item constant)
KEYS = {
    "Kanto": [
        ("Exp. Share", "Oak's lab, with the Pokédex", "The whole party gains Exp. Turn it on or off in the bag.", "PalletTown_ProfessorOaksLab_Frlg", "EXP_SHARE"),
        ("Inf. Repel", "Oak's lab, with the Pokédex", "Keeps wild Pokémon away. Turn it on or off in the bag.", "PalletTown_ProfessorOaksLab_Frlg", "INFINITE_REPEL"),
        ("Town Map", "Pallet Town: your rival's sister", "Shows where you are.", "PalletTown_RivalsHouse_Frlg", "TOWN_MAP"),
        ("S.S. Ticket", "Route 25: Bill's cottage", "Boards the S.S. Anne.", "Route25_SeaCottage_Frlg", "SS_TICKET"),
        ("Old Rod", "Vermilion City: the fisherman's house", "Fishing.", "VermilionCity_House1_Frlg", "OLD_ROD"),
        ("Bike Voucher", "Vermilion City: Pokémon Fan Club chairman", "Trade it for the Bicycle at Cerulean City's bike shop.", "VermilionCity_PokemonFanClub_Frlg", "BIKE_VOUCHER"),
        ("Vs. Seeker", "Vermilion City: Pokémon Center", "Finds trainers who want a rematch.", "VermilionCity_PokemonCenter_1F_Frlg", "VS_SEEKER"),
        ("Itemfinder", "Route 11 gate, upstairs: Oak's aide, for 20 kinds caught", "Finds hidden items. The game calls it Dowsing Machine.", "Route11_EastEntrance_2F_Frlg", "ITEMFINDER"),
        ("Tea", "Celadon City: the old lady on the mansion's ground floor", "Gets you past Saffron City's guards.", "CeladonCity_Condominiums_1F_Frlg", "TEA"),
        ("Coin Case", "Celadon City: a man in the restaurant", "Needed for the Game Corner.", "CeladonCity_Restaurant_Frlg", "COIN_CASE"),
        ("Lift Key", "Celadon City: Rocket Hideout B4F", "Runs the hideout's elevator.", "RocketHideout_B4F_Frlg", "LIFT_KEY"),
        ("Silph Scope", "Celadon City: Rocket Hideout B4F, from Giovanni", "Shows the ghost in Pokémon Tower.", "RocketHideout_B4F_Frlg", "SILPH_SCOPE"),
        ("Poké Flute", "Lavender Town: Mr. Fuji, after Pokémon Tower", "Wakes the two Snorlax.", "LavenderTown_VolunteerPokemonHouse_Frlg", "POKE_FLUTE"),
        ("Card Key", "Saffron City: Silph Co. 5F", "Opens Silph Co.'s doors.", "item_ball_scripts_frlg", "CARD_KEY"),
        ("Super Rod", "Route 12: the fishing house", "Better fishing.", "Route12_FishingHouse_Frlg", "SUPER_ROD"),
        ("Good Rod", "Fuchsia City: the fishing brother's house", "Better fishing.", "FuchsiaCity_House2_Frlg", "GOOD_ROD"),
        ("Gold Teeth", "Safari Zone, west area", "The Warden swaps them for HM Strength.", "item_ball_scripts_frlg", "GOLD_TEETH"),
        ("Secret Key", "Cinnabar Island: Pokémon Mansion B1F", "Opens the Cinnabar Gym.", "item_ball_scripts_frlg", "SECRET_KEY"),
        ("Tri-Pass", "One Island: Celio, after you beat Blaine", "Ferry to One, Two and Three Island.", "OneIsland_PokemonCenter_1F_Frlg", "TRI_PASS"),
        ("Rainbow Pass", "One Island: Celio, for the Ruby from Mt. Ember (only after the Lumara League)", "Ferry to every Sevii Island.", "OneIsland_PokemonCenter_1F_Frlg", "RAINBOW_PASS")],
    "Hoenn": [
        ("Wailmer Pail", "Route 104: Pretty Petal flower shop", "Waters berries.", "Route104_PrettyPetalFlowerShop", "WAILMER_PAIL"),
        ("Old Rod", "Dewford Town: the fisherman by the Gym", "Fishing.", "DewfordTown", "OLD_ROD"),
        ("Itemfinder", "Route 110: your rival, after the battle", "Finds hidden items. The game calls it Dowsing Machine.", "Route110", "DOWSING_MACHINE"),
        ("Mach or Acro Bike", "Mauville City: Rydel's Cycles", "Swap them there as often as you like.", "MauvilleCity_BikeShop", "MACH_BIKE"),
        ("Coin Case", "Mauville City: a lady's house, for Harbor Mail", "Needed for the Game Corner.", "MauvilleCity_House2", "COIN_CASE"),
        ("Soot Sack", "Route 113: the glass workshop", "Collects ash to trade for flutes.", "Route113_GlassWorkshop", "SOOT_SACK"),
        ("Go-Goggles", "Lavaridge Town: your rival, after you beat Flannery", "Lets you cross the Route 111 desert.", "LavaridgeTown", "GO_GOGGLES"),
        ("Basement Key", "Mauville City: Wattson, after you beat Norman", "Opens New Mauville.", "MauvilleCity", "BASEMENT_KEY"),
        ("Good Rod", "Route 118: the fisherman", "Better fishing.", "Route118", "GOOD_ROD"),
        ("Devon Scope", "Route 120: Steven, on the bridge", "Shows the hidden Kecleon that block paths.", "Route120", "DEVON_SCOPE"),
        ("Magma Emblem", "Mt. Pyre: the old couple at the summit", "Opens the Magma Hideout.", "MtPyre_Summit", "MAGMA_EMBLEM"),
        ("Super Rod", "Mossdeep City: the fisherman's house", "Better fishing.", "MossdeepCity_House3", "SUPER_ROD")],
    "Lumara": [
        ("Coin Case", "Lumen City: the coin counter in the Game Corner (if you don't have one)", "Comes with 50 coins.", "LumenGameCorner", "COIN_CASE"),
        ("Exp. Charm", "Stonehaven Town: the visitor in the Pokémon Center, once you have read the tide stones on all five Surf islands", "Your Pokémon gain more Exp.", "StonehavenTown_PokemonCenter_1F", "EXP_CHARM")],
}
# (species, level, where and how, map the script is in)
GIFTS = {
    "Kanto": [
        ("PANSAGE PANSEAR PANPOUR", 5, "Oak's lab: your starter, one of the three", "PalletTown_ProfessorOaksLab_Frlg"), ("WISHIWASHI", 5, "Route 4 Pokémon Center: the salesman", "Route4_PokemonCenter_1F_Frlg"),
        ("MINCCINO", 25, "Celadon City: the mansion's roof room", "CeladonCity_Condominiums_RoofRoom_Frlg"), ("KARRABLAST SHELMET", 25, "Saffron City: Fighting Dojo, one of the two", "SaffronCity_Dojo_Frlg"),
        ("CLAMPERL", 25, "Saffron City: Silph Co. 7F", "SilphCo_7F_Frlg"), ("SHELLDER", 5, "Cinnabar Lab: Helix Fossil (Mt. Moon, pick one fossil)", "CinnabarIsland_PokemonLab_ExperimentRoom_Frlg"),
        ("CLAMPERL", 5, "Cinnabar Lab: Dome Fossil (Mt. Moon, pick one fossil)", "CinnabarIsland_PokemonLab_ExperimentRoom_Frlg"), ("DELIBIRD", 5, "Cinnabar Lab: Old Amber (Pewter Museum, back door, needs Cut)", "CinnabarIsland_PokemonLab_ExperimentRoom_Frlg"),
        ("MUNNA", 9, "Celadon Game Corner: 180 coins", "CeladonCity_GameCorner_PrizeRoom_Frlg"), ("CLEFFA", 8, "Celadon Game Corner: 500 coins", "CeladonCity_GameCorner_PrizeRoom_Frlg"),
        ("APPLIN", 18, "Celadon Game Corner: 2,800 coins", "CeladonCity_GameCorner_PrizeRoom_Frlg"), ("SINISTEA", 25, "Celadon Game Corner: 5,500 coins", "CeladonCity_GameCorner_PrizeRoom_Frlg"),
        ("MELTAN", 26, "Celadon Game Corner: 9,999 coins", "CeladonCity_GameCorner_PrizeRoom_Frlg"), ("IGGLYBUFF", "Egg", "Five Island, Water Labyrinth: with a very friendly first Pokémon (after the Lumara League)", "FiveIsland_WaterLabyrinth_Frlg")],
    "Hoenn": [
        ("SEEDOT VULPIX CLAMPERL", 5, "Route 101: Prof. Birch's bag, your new starter, one of the three", "../../src/starter_choose.c"), ("HAPPINY", "Egg", "Lavaridge Town: the old lady by the hot springs", "LavaridgeTown"),
        ("APPLIN", 20, "Rustboro City: Devon Corp. 2F, Root Fossil (desert, pick one fossil)", "RustboroCity_DevonCorp_2F"), ("SHELMET", 20, "Rustboro City: Devon Corp. 2F, Claw Fossil (desert, pick one fossil)", "RustboroCity_DevonCorp_2F"),
        ("DELIBIRD", 25, "Route 119: Weather Institute", "Route119_WeatherInstitute_2F"), ("MELTAN", 5, "Mossdeep City: Steven's house (when you come back after the Hoenn League)", "MossdeepCity_StevensHouse")],
    "Lumara": [
        ("PETILIL CHARCADET WISHIWASHI", 5, "Seabright Town lab: your new starter, one of the three", "SeabrightTown_Lab"),
        ("LUMBRAL", 50, "Route 210: Lumara Shrine. Beat Vesper, then Selwyn in the chamber below. If you faint it or run, it stays there for another try.", "LumaraShrine_Chamber")],
}
TRADES = {   # trade constant: (region, where)
    "MR_MIME": ("Kanto", "Route 2, house"), "JYNX": ("Kanto", "Cerulean City, house"), "NIDORAN": ("Kanto", "Underground Path, north gate (Route 5)"), "FARFETCHD": ("Kanto", "Vermilion City, house"),
    "NIDORINOA": ("Kanto", "Route 11 gate, upstairs"), "LICKITUNG": ("Kanto", "Route 18 gate, upstairs"), "ELECTRODE": ("Kanto", "Cinnabar Lab, lounge"), "TANGELA": ("Kanto", "Cinnabar Lab, lounge"),
    "SEEL": ("Kanto", "Cinnabar Lab, experiment room"), "SEEDOT": ("Hoenn", "Rustboro City, house"), "PLUSLE": ("Hoenn", "Fortree City, house"), "HORSEA": ("Hoenn", "Pacifidlog Town, house"),
    "MEOWTH": ("Hoenn", "Battle Frontier, lounge")}
COLOUR = {"Kanto": "#b3392f", "Hoenn": "#1f6f54", "Lumara": "#4a3f8f"}
TYPE = dict(Rock="#9a8544", Water="#3f78c9", Electric="#b58a00", Grass="#4c9140", Poison="#8d4a94", Psychic="#cc4a74", Fire="#cc5a22", Ground="#a5793a", Fighting="#a5382f",
            Normal="#77775e", Flying="#6f7fc4", Ghost="#5f4f86", Dragon="#5140c4", Ice="#3d97a3", Dark="#4d4038", Steel="#6d7488", Fairy="#c06090", Mixed="#555555", Bug="#7f8f1c")
E = html.escape


def name(s):
    return NAMES.get(s, s.capitalize())


def icon(s):
    im = Image.open(os.path.join(ROOT, "graphics/pokemon", s.lower(), "icon.png"))
    w = im.width
    im = im.crop((0, 0, w, w))
    mask = Image.new("L", im.size)
    mask.putdata([255 if p else 0 for p in im.tobytes()])      # colour 0 is the see-through one
    out = im.convert("RGBA")
    out.putalpha(mask)
    b = io.BytesIO()
    out.save(b, "PNG")
    return '<img class="icon" src="data:image/png;base64,%s">' % base64.b64encode(b.getvalue()).decode()


def types(s):
    """Read from the finished ROM (build it first): the source has too many config switches around the types."""
    if not hasattr(types, "at"):
        names = re.findall(r"^\s*TYPE_(\w+)", read("include/constants/pokemon.h"), re.M)
        types.names = names[names.index("NONE"):]
        line = next(l.split() for l in subprocess.check_output(["arm-none-eabi-nm", "-S", os.path.join(ROOT, "pokeemerald.elf")], text=True).splitlines() if l.endswith(" gSpeciesInfo"))
        types.ids, value = {}, -1
        for m in re.finditer(r"^\s*(\w*SPECIES\w*)\s*(?:=\s*(\w+))?\s*,", read("include/constants/species.h"), re.M):
            value = value + 1 if not m[2] else int(m[2]) if m[2].isdigit() else types.ids[m[2]]
            types.ids[m[1]] = value
        types.at = int(line[0], 16) - 0x8000000
        types.step, rest = divmod(int(line[1], 16), types.ids["NUM_SPECIES"] + 1)
        assert not rest
        with open(os.path.join(ROOT, "pokeemerald.gba"), "rb") as f:
            types.rom = f.read()
    at = types.at + types.ids["SPECIES_" + s] * types.step + 6
    return [t.capitalize() for t in dict.fromkeys(types.names[types.rom[at + i]] for i in (0, 1))]


def pills(ts):
    return "".join('<span class="type" style="background:%s">%s</span>' % (TYPE[t], t) for t in ts)


def learners():
    text = read("src/data/pokemon/teachable_learnsets.h")
    lists = {m[1].upper(): m[2] for m in re.finditer(r"s(\w+)TeachableLearnset\[\] = \{(.*?)\};", text, re.S)}
    out = {}
    for move in ("Cut", "Fly", "Surf", "Strength", "Flash", "Rock Smash", "Waterfall", "Dive"):
        out[move] = [s for s in data.obtainable() if re.search(r"MOVE_%s\b" % move.upper().replace(" ", "_"), lists[s])]
    return out


def span(lo, hi):
    return "%d" % lo if lo == hi else "%d–%d" % (lo, hi)


def trades():
    text = subprocess.run(["cpp", "-P", "-DEMERALD", "-undef"], input=re.sub(r"_\(|COMPOUND_STRING\(", "(", read("src/data/trade.h")), capture_output=True, text=True).stdout
    out = {}
    for m in re.finditer(r"\[INGAME_TRADE_(\w+)\]\s*=\s*\{(.*?)\n?\s*\.requestedSpecies = SPECIES_(\w+)", text, re.S):
        out[m[1]] = (re.search(r"\.species = SPECIES_(\w+)", m[2])[1], m[3])
    return out


def check_facts():
    where = lambda f: read("data/scripts/%s.inc" % f if f.startswith("item_ball") else f[6:] if f.startswith("../../") else "data/maps/%s/scripts.inc" % f)
    for region, rows in HMS.items():
        for move, _, f in rows:
            n = {"Cut": 1, "Fly": 2, "Surf": 3, "Strength": 4, "Flash": 5, "Rock Smash": 6, "Waterfall": 7, "Dive": 8}[move]
            assert re.search(r"(giveitem|finditem|giveitem_msg)\b.*ITEM_HM(0%d|_%s)\b" % (n, move.upper().replace(" ", "_")), where(f)), (move, f)
    for region, rows in KEYS.items():
        for item, _, _, f, c in rows:
            assert re.search(r"(giveitem|finditem|giveitem_msg|additem)\b.*ITEM_%s\b" % c, where(f)), (item, f)
    for region, rows in GIFTS.items():
        for mons, level, _, f in rows:
            text = where(f)
            for s in mons.split():
                assert re.search(r"SPECIES_%s\b" % s, text), (s, f)
            assert level == "Egg" and "giveegg" in text or f.startswith("..") or re.search(r"(givemon|setwildbattle) \w+, %s\b" % level, text), (mons, level, f)
    maps = subprocess.run(["grep", "-rhoE", "INGAME_TRADE_[A-Z_]+", os.path.join(ROOT, "data/maps"), "--include=scripts.inc"], capture_output=True, text=True).stdout.split()
    assert {t[13:] for t in maps} == set(TRADES), set(TRADES) ^ {t[13:] for t in maps}


def main(out_pdf):
    data.check()
    check_facts()
    table, team, listed = data.wild(), data.trainers(), data.obtainable()
    regions = {"Kanto": data.places(data.KANTO), "Hoenn": data.places(data.HOENN), "Lumara": data.places(data.LUMARA)}
    found = {s: {r: [] for r in regions} for s in listed}
    sections = []
    for region, places in regions.items():
        rows = []
        for place, late, maps in places:
            cells = {"Grass": [], "Surf": [], "Fish": []}
            for method, mons in data.merged(maps, table).items():
                kind = "Fish" if "Rod" in method else "Surf" if method == "Surf" else "Grass"
                items = []
                for s, (lo, hi, p1, p2) in sorted(mons.items(), key=lambda kv: -kv[1][3]):
                    assert s in found, s
                    found[s][region].append((place, late, method, lo, hi, p2))
                    items.append("<b>%s</b>&nbsp;%s%%" % (name(s), span(p1, p2)))
                lo, hi = min(m[0] for m in mons.values()), max(m[1] for m in mons.values())
                label = "" if method in ("Grass", "Surf") else "<i>%s</i> " % method.replace(" Rod", "")
                cells[kind].append("%s<span class=lv>Lv.&nbsp;%s</span> %s" % (label, span(lo, hi), ", ".join(items)))
            rows.append("<tr%s><th>%s%s</th>%s</tr>" % (' class="late"' if late else "", E(place), " *" if late else "",
                                                       "".join("<td>%s</td>" % ("<br>".join(cells[k]) or "–") for k in ("Grass", "Surf", "Fish"))))
        sections.append((region, "\n".join(rows)))

    def show(key):
        info, mons = team[key]
        return ", ".join("%s&nbsp;%d" % (E(n).replace(" ", "&nbsp;"), lv) for n, lv in mons), max(lv for _, lv in mons)

    body = []
    learn = learners()
    swaps = trades()
    for region, wildrows in sections:
        c = COLOUR[region]
        b = ['<section style="--c:%s" id="%s"><h1>%s</h1>' % (c, region, region)]
        intro = {"Kanto": "Your journey starts in Pallet Town. When you first beat the Kanto League, save and choose Continue: you wake up on the way to Hoenn.",
                 "Hoenn": "You get a new starter from Prof. Birch. Your Kanto Pokémon stay locked in the PC until you have all eight Hoenn badges. When you first beat the Hoenn League, save and choose Continue to travel to the Lumara Isles.",
                 "Lumara": "You get a third starter in Seabright Town. Your older Pokémon stay locked in the PC until you have all eight Lumara badges. Each badge opens the ferry to the next island, and the fourth also opens Safari Isle. After you beat the Lumara League, the ferry also sails to Kanto, Hoenn and the Battle Frontier."}[region]
        b.append("<p class=intro>%s</p>" % intro)
        b.append("<h2>Gym leaders</h2><table class=gyms><thead><tr><th>#</th><th>Where</th><th>Leader</th><th>Type</th><th>Top level</th><th>Team and levels</th><th>Badge lets you use</th></tr></thead>")
        for i, (town, who, kind, badge, key, hm) in enumerate(GYMS[region], 1):
            t, top = show(key)
            b.append("<tr><td class=n>%d</td><td>%s</td><td><b>%s</b></td><td>%s</td><td class=n><b>%d</b></td><td>%s</td><td><b>%s</b><br><span class=dim>%s Badge</span></td></tr>" % (i, town, E(who), pills([kind]), top, t, hm or "–", badge))
        b.append("</table><h2>Pokémon League</h2><table class=gyms><thead><tr><th>Opponent</th><th>Type</th><th>Top level</th><th>Team and levels</th></tr></thead>")
        for who, kind, key in LEAGUE[region]:
            t, top = show(key)
            b.append("<tr><td class=who><b>%s</b></td><td>%s</td><td class=n><b>%d</b></td><td>%s</td></tr>" % (E(who), pills([kind]), top, t))
        b.append("</table>")
        if region in HMS:
            badge = {g[5]: g[3] for g in GYMS[region]}
            b.append("<h2>HMs</h2><table><thead><tr><th>HM</th><th>Where to get it</th><th>Badge you need to use it</th></tr></thead>")
            b += ["<tr><td><b>%s</b></td><td>%s</td><td>%s Badge</td></tr>" % (m, E(w), badge[m]) for m, w, _ in HMS[region]]
            b.append("</table>")
        else:
            b.append("<h2>HMs</h2><p>There are no new HMs here: you use the ones you brought from Hoenn. Each badge unlocks one again, as shown in the gym table. "
                     "The main route never needs one. <b>Surf</b> (fifth badge) opens five extra islands.</p>")
        b.append("<h2>Key items</h2><table><thead><tr><th>Item</th><th>Where</th><th>What it does</th></tr></thead>")
        b += ["<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (E(i), E(w), E(u)) for i, w, u, _, _ in KEYS[region]]
        b.append("</table><h2>Gifts, prizes and trades</h2><table><thead><tr><th>Pokémon</th><th>Level</th><th>Where</th></tr></thead>")
        rows = list(GIFTS[region])
        if region == "Lumara":
            src = read("tools/lumara/city.py")
            prizes = eval(re.search(r"^PRIZE_MONS = (\[.*?\])$", src, re.M)[1])
            fossils = eval(re.search(r"^FOSSILS = (\[.*?\])\nF", src, re.M | re.S)[1])
            level = int(re.search(r"^FOSSIL_LEVEL, DIG_PRICE = (\d+), 3000", src, re.M)[1])
            rows += [(s, lv, "Lumen City Game Corner: %s coins" % format(coins, ","), None) for s, lv, coins in prizes]
            rows += [(new, level, "Stonehaven Museum: %s" % item.replace("_", " ").title(), None) for item, _, new in fossils]
        b += ["<tr><td><b>%s</b></td><td class=n>%s</td><td>%s</td></tr>" % (" / ".join(name(x) for x in s.split()), lv, E(w)) for s, lv, w, _ in rows]
        b += ["<tr><td><b>%s</b></td><td class=n>trade</td><td>%s: they want your <b>%s</b></td></tr>" % (name(swaps[k][0]), E(w), name(swaps[k][1])) for k, (r, w) in TRADES.items() if r == region]
        b.append("</table>")
        if region == "Lumara":
            b.append("<p class=dim>Fossils: the digger in the Stonehaven Museum lets you dig one up. The first dig is free, then ¥3,000 each. Some also lie in the Safari Zone.</p>")
        note = {"Kanto": "* Only after the Lumara League, when you can sail back.", "Hoenn": "* Only after the Hoenn League, when you can sail back from Lumara.", "Lumara": "Places marked (Surf) are side islands you reach with Surf."}[region]
        b.append("<h2>Wild Pokémon, place by place</h2><p class=dim>In the order you reach them. The number is the chance per encounter; a range means it differs between floors. %s</p>" % note)
        b.append('<table class=wild><thead><tr><th>Place</th><th>Grass or cave</th><th>Surfing</th><th>Fishing rod</th></tr></thead>%s</table></section>' % wildrows)
        body.append("".join(b))

    gifts = {s: {r: [] for r in regions} for s in listed}
    for r, rows in GIFTS.items():
        for mons, lv, w, _ in rows:
            for s in mons.split():
                gifts[s][r].append(("starter" if "starter" in w else "gift") if lv != "Egg" else "egg")
    index = []
    for s in sorted(listed, key=lambda s: (s == "LUMBRAL", s)):
        cells = []
        for r in regions:
            spots = found[s][r]
            lines = []
            if spots:
                early = [x for x in spots if not x[1]] or spots
                first = next((x for x in early if x[2] == "Grass"), early[0])
                best = max(early, key=lambda x: x[5])
                say = lambda x: "%s%s%s, Lv.&nbsp;%s, %d%%" % (E(x[0]), " *" if x[1] else "", "" if x[2] == "Grass" or "Surf" in x[0] and x[2] == "Surf" else " (%s)" % x[2], span(x[3], x[4]), x[5])
                lines.append(say(first))
                if best[5] > first[5]:
                    lines.append("<b>Best:</b> " + say(best))
            if s == "LUMBRAL" and r == "Lumara":
                lines.append("Route 210, Lumara Shrine, Lv.&nbsp;50, one of a kind")
            elif gifts[s][r]:
                lines.append("<i>Also: %s</i>" % ", ".join(dict.fromkeys(gifts[s][r])) if lines else "<i>%s, see the %s gifts</i>" % (gifts[s][r][0].capitalize(), r))
            cells.append("<td>%s</td>" % ("<br>".join(lines) or "–"))
        assert any("–" != re.sub("<.*?>", "", c) for c in cells), s
        index.append("<tr><td class=mon>%s</td><td><b>%s</b><br>%s</td>%s</tr>" % (icon(s), name(s), pills(types(s)), "".join(cells)))

    hm = "".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % (m, ", ".join(name(s) for s in ss)) for m, ss in learn.items())
    css = read("tools/guide/guide.css")
    front = """<section class=front style="--c:#26324a"><h1 class=title>Three Regions Guide</h1><p class=sub>Kanto, Hoenn and the Lumara Isles</p>
<p class=spoil><b>Spoilers inside.</b> This guide shows every gym team, where every Pokémon lives and what waits at the end of Lumara.</p>
<h2>How to use it</h2><ul><li><b>Looking for a Pokémon?</b> Use the list on the next page: first place you can find it, and best chance, for each region.</li>
<li><b>Just reached a new place?</b> Go to that region's chapter and look it up under “Wild Pokémon, place by place”.</li>
<li><b>Getting ready for a gym?</b> Each chapter starts with the leaders, their types and their levels.</li></ul>
<h2>Good to know</h2><ul><li>You can catch %d weak Pokémon and one legend, Lumbral. Balls thrown at anything else miss.</li>
<li>%s Evolution stones are Full Restores in this game, so the others stay as they are.</li>
<li>There are no level caps, but every region starts you again with a new Lv. 5 partner.</li></ul>
<h2>Who can learn each HM</h2><table><thead><tr><th>HM</th><th>Pokémon you can get</th></tr></thead>%s</table></section>""" % (len(listed) - 1, TYPES_NOTE, hm)
    front += '<section style="--c:#26324a"><h1>Where to find each Pokémon</h1><p class=dim>Top line: the first place where it lives, on foot if possible. “Best”: the place with the highest chance. A place without a note means grass or cave. * marks places that open late; see the chapter.</p><table class=index><thead><tr><th></th><th>Pokémon</th><th>Kanto</th><th>Hoenn</th><th>Lumara</th></tr></thead>%s</table></section>' % "".join(index)
    page = "<!doctype html><html lang=en><meta charset=utf-8><title>Three Regions Guide</title><style>%s</style>%s%s</html>" % (css, front, "".join(body))
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "guide.html")
        open(src, "w", encoding="utf8").write(page)
        js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[1]);
await p.pdf({path:process.argv[2],format:'Letter',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="font:8px sans-serif;color:#555;width:100%;text-align:center">Three Regions Guide &nbsp;·&nbsp; page <span class="pageNumber"></span> of <span class="totalPages"></span></div>',
margin:{top:'13mm',bottom:'15mm',left:'12mm',right:'12mm'}});await b.close()})()"""
        subprocess.run(["node", "-e", js, src, os.path.abspath(out_pdf)], check=True)


if __name__ == "__main__":
    main(sys.argv[1])
