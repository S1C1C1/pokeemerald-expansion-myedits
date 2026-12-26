"""Lumara's big attractions. Used by lumara_gen.py and lumara_maps.py.

  Lumen Department Store   five floors and a roof garden        Lumen City
  Lumen Game Corner        slots, roulette and prizes           Lumen City
  Stonehaven Museum        exhibits, a dig and the fossil lab   Stonehaven Town
  Day Care, Name Rater, Move Deleter, Move Reminder             Driftwood, Coralport, Emberfall, Skyreach

Counters that only need Hoenn's own scripts (day care, name rater, vending machines, slots, roulette) point at them.
The doors come after every older door of a town, so that warp numbers in old maps stay the same.
"""
DOWN, UP, LEFT, RIGHT = ("MOVEMENT_TYPE_FACE_" + d for d in ("DOWN", "UP", "LEFT", "RIGHT"))
LOOK, WANDER = "MOVEMENT_TYPE_LOOK_AROUND", "MOVEMENT_TYPE_WANDER_AROUND"
G = "OBJ_EVENT_GFX_"
KW = dict(show_name=False, cycling=False)

# town -> [(name of the door in places.py, map it leads to, how many door tiles)]
DOORS = {"DRIFTWOOD_CITY": [("daycare", "MAP_DRIFTWOOD_CITY_DAY_CARE", 1)], "EMBERFALL_TOWN": [("deleter", "MAP_EMBERFALL_TOWN_MOVE_DELETER", 1)],
         "SKYREACH_TOWN": [("reminder", "MAP_SKYREACH_TOWN_MOVE_REMINDER", 1)], "STONEHAVEN_TOWN": [("museum", "MAP_STONEHAVEN_MUSEUM_1F", 1)],
         "LUMEN_CITY": [("store", "MAP_LUMEN_DEPARTMENT_STORE_1F", 1), ("corner", "MAP_LUMEN_GAME_CORNER", 1)]}
SIGNS = {"DRIFTWOOD_CITY": [("daycare_sign", "DRIFTWOOD DAY CARE\\n", "“Your POKéMON grow while you go!”$")],
         "STONEHAVEN_TOWN": [("museum_sign", "STONEHAVEN MUSEUM\\n", "“Older than your grandmother!”$")],
         "LUMEN_CITY": [("store_sign", "LUMEN DEPARTMENT STORE\\n", "“Five floors, and not one bored!”$"), ("corner_sign", "LUMEN GAME CORNER\\n", "“The lights never go out!”$")]}

# fossil -> what it was, its little cousin of today (one of the player's 47 families)
FOSSILS = [("HELIX_FOSSIL", "OMANYTE", "SHELLDER"), ("DOME_FOSSIL", "KABUTO", "CLAMPERL"), ("OLD_AMBER", "AERODACTYL", "DELIBIRD"),
           ("ROOT_FOSSIL", "LILEEP", "APPLIN"), ("CLAW_FOSSIL", "ANORITH", "SHELMET"), ("SKULL_FOSSIL", "CRANIDOS", "SEEDOT"),
           ("ARMOR_FOSSIL", "SHIELDON", "KARRABLAST"), ("COVER_FOSSIL", "TIRTOUGA", "STARYU"), ("PLUME_FOSSIL", "ARCHEN", "COTTONEE"),
           ("JAW_FOSSIL", "TYRUNT", "HELIOPTILE"), ("SAIL_FOSSIL", "AMAURA", "CETODDLE")]
FOSSIL_LEVEL, DIG_PRICE = 25, 3000
# prize counters: (label, prize, coins)
PRIZES = [("LIFE ORB", "LIFE_ORB", 3000), ("LEFTOVERS", "LEFTOVERS", 3000), ("FOCUS SASH", "FOCUS_SASH", 1500), ("TM EARTHQUAKE", "TM_EARTHQUAKE", 2500),
          ("TM HYPER BEAM", "TM_HYPER_BEAM", 2000), ("TM SOLAR BEAM", "TM_SOLAR_BEAM", 1500), ("TM FOCUS PUNCH", "TM_FOCUS_PUNCH", 1500), ("TM SKILL SWAP", "TM_SKILL_SWAP", 1000)]
PRIZE_MONS = [("CLEFFA", 15, 300), ("SKITTY", 20, 400), ("SMEARGLE", 25, 900), ("MUNNA", 30, 1200), ("DITTO", 30, 1500), ("PIKACHU", 35, 2000)]
FLAGS = ["FLAG_RECEIVED_LUMEN_COIN_CASE", "FLAG_STONEHAVEN_FIRST_DIG"]

# floor -> layout, warps (x, y, floor, warp there), counters (x, y, label, goods), people (look, x, y, facing, lines)
F1, F2, F3, F4, F5, ROOF = "1F 2F 3F 4F 5F ROOFTOP".split()
STORE = {
    F1: ("1F", [(8, 7, None, 9), (9, 7, None, 9), (16, 1, F2, 0)], [(10, 2, "Balls", "POKE_BALL GREAT_BALL ULTRA_BALL NEST_BALL REPEAT_BALL TIMER_BALL NET_BALL DIVE_BALL DUSK_BALL QUICK_BALL HEAL_BALL LUXURY_BALL")],
         [("BEAUTY", 8, 2, DOWN, ["Welcome to the LUMEN DEPARTMENT STORE!", "1F: BALLS of every kind. 2F: medicine and battle items. 3F: TMs.",
                                  "4F: things to hold. 5F: everything that makes POKéMON grow. And the roof is for sitting down."]),
          ("LITTLE_GIRL", 4, 4, WANDER, ["I got lost on purpose. It's nicer in here!"]), ("POKEFAN_F", 14, 5, LEFT, ["Five floors, and he waits by the door with the bags. That's love."]),
          ("POKEFAN_M", 12, 6, RIGHT, ["I'm in charge of the bags. There are more bags than before. How?"])]),
    F2: ("2F", [(16, 1, F1, 2), (13, 1, F3, 0)], [(7, 6, "Medicine", "SUPER_POTION HYPER_POTION MAX_POTION FULL_RESTORE REVIVE FULL_HEAL ANTIDOTE PARALYZE_HEAL AWAKENING BURN_HEAL ICE_HEAL"),
                                                  (10, 6, "Battle", "X_ATTACK X_DEFENSE X_SPEED X_SP_ATK X_SP_DEF X_ACCURACY DIRE_HIT GUARD_SPEC POKE_DOLL MAX_REPEL")],
         [("NURSE", 14, 4, LEFT, ["I come here on my day off. I just like looking at bandages."]), ("RUNNING_TRIATHLETE_M", 4, 5, DOWN, ["X SPEED for POKéMON. What about X SPEED for ME?"])]),
    F3: ("3F", [(13, 1, F2, 1), (16, 1, F4, 0)], [(8, 2, "Attack", "TM_FIRE_BLAST TM_BLIZZARD TM_THUNDER TM_GIGA_DRAIN TM_BRICK_BREAK TM_SHOCK_WAVE TM_AERIAL_ACE TM_STEEL_WING TM_IRON_TAIL TM_DIG TM_FACADE TM_THIEF TM_SECRET_POWER"),
                                                  (10, 2, "Support", "TM_SUNNY_DAY TM_RAIN_DANCE TM_HAIL TM_SANDSTORM TM_LIGHT_SCREEN TM_REFLECT TM_SAFEGUARD TM_PROTECT TM_DOUBLE_TEAM TM_TOXIC TM_TAUNT TM_BULK_UP TM_HIDDEN_POWER TM_REST TM_ATTRACT")],
         [("SCHOOL_KID_M", 5, 5, UP, ["Teacher said to learn something new every day. So I bought something new every day."]),
          ("COOLTRAINER_F", 13, 5, LEFT, ["The left counter hits. The right counter plans. I always go right."])]),
    F4: ("4F", [(16, 1, F3, 1), (13, 1, F5, 0)], [(7, 6, "Types", "SILK_SCARF CHARCOAL MYSTIC_WATER MIRACLE_SEED MAGNET NEVER_MELT_ICE BLACK_BELT POISON_BARB SOFT_SAND SHARP_BEAK TWISTED_SPOON SILVER_POWDER HARD_STONE SPELL_TAG DRAGON_FANG BLACK_GLASSES FAIRY_FEATHER"),
                                                  (9, 6, "Hold", "MUSCLE_BAND WISE_GLASSES EXPERT_BELT SCOPE_LENS WIDE_LENS SHELL_BELL BRIGHT_POWDER BIG_ROOT LIGHT_CLAY WHITE_HERB MENTAL_HERB POWER_HERB AIR_BALLOON SOOTHE_BELL EVERSTONE")],
         [("GENTLEMAN", 13, 4, LEFT, ["My PIKACHU holds a different scarf every day. It has a drawer."]), ("LASS", 4, 4, RIGHT, ["Which one makes me strong? …Oh. They're not for me."])]),
    F5: ("5F", [(13, 1, F4, 1), (16, 1, ROOF, 0)], [(7, 2, "Vitamins", "HP_UP PROTEIN IRON CALCIUM ZINC CARBOS PP_UP"),
                                                    (9, 2, "Mints", "ADAMANT_MINT JOLLY_MINT BRAVE_MINT MODEST_MINT TIMID_MINT QUIET_MINT BOLD_MINT IMPISH_MINT RELAXED_MINT CALM_MINT CAREFUL_MINT SASSY_MINT"),
                                                    (15, 6, "Training", "MACHO_BRACE POWER_WEIGHT POWER_BRACER POWER_BELT POWER_LENS POWER_BAND POWER_ANKLET"), (17, 6, "Scales", "HEART_SCALE STARDUST TINY_MUSHROOM")],
         [("BLACK_BELT", 4, 4, UP, ["Vitamins? In my day we ate rocks. It didn't work."]), ("WOMAN_2", 12, 4, DOWN, ["HEART SCALES, over there! The MOVE REMINDER in SKYREACH TOWN will do anything for one."])]),
}


def camel(const):
    return "".join(w.capitalize() for w in const.split("_"))


def box(t):
    return "msgbox %s, MSGBOX_DEFAULT" % t


def people(s, rows):
    from build_maps import obj
    return [obj(G + g, x, y, s.npc("Guest%d" % i, lines), f, **(dict(rx=2, ry=1) if f == WANDER else {})) for i, (g, x, y, f, lines) in enumerate(rows, 1)]


PEN = [("SKITTY", ["SKITTY chases its own tail. The tail is winning."]), ("LOTAD", ["LOTAD is waiting for someone. It looks very patient."])]     # at the day care


def outside(const, s, m, bgs, warps, objects):
    """Adds a town's new doors and signs, after everything it had before."""
    from build_maps import obj, sign, warp
    from quests import pet
    for key, dest, n in DOORS.get(const, []):
        x, y = m.doors_by[key]
        warps += [warp(x + i, y, dest, i) for i in range(n)]
    for spot, *lines in SIGNS.get(const, []):
        bgs.append(sign(*m.spots[spot], s.sign("Sign" + camel(spot), *lines)))
    for (species, lines), spot in zip(PEN, m.spots.get("pen", [])):
        objects.append(obj("OBJ_EVENT_GFX_SPECIES(%s)" % species, *spot, pet(s, s.name, species, lines), WANDER, rx=1, ry=1))


# --------------------------------------------------------------------------- shared by the lab and the prize counter
def common(Script):
    """VAR_TEMP_6 = species, VAR_TEMP_7 = level. Leaves MON_CANT_GIVE in VAR_RESULT if there was no room."""
    s, E = Script("Lumara"), "Lumara_EventScript_GiveMon"
    got = s.say("ReceivedMon", ["{PLAYER} received {STR_VAR_2}!"])
    s.code("EventScript_GiveMon", "copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_TEMP_6", "givemon VAR_TEMP_6, VAR_TEMP_7", "copyvar VAR_TEMP_5, VAR_RESULT",
           "goto_if_eq VAR_TEMP_5, MON_CANT_GIVE, %sFull" % E, "bufferspeciesname STR_VAR_2, VAR_TEMP_6", "playfanfare MUS_OBTAIN_ITEM", "message " + got, "waitmessage", "waitfanfare",
           "bufferspeciesname STR_VAR_1, VAR_TEMP_6", "msgbox gText_NicknameThisPokemon, MSGBOX_YESNO", "goto_if_eq VAR_RESULT, NO, %sNamed" % E,
           "goto_if_eq VAR_TEMP_5, MON_GIVEN_TO_PC, %sNameBox" % E, "call Common_EventScript_GetGiftMonPartySlot", "call Common_EventScript_NameReceivedPartyMon", "goto %sNamed" % E)
    s.code("EventScript_GiveMonNameBox", "call Common_EventScript_NameReceivedBoxMon", "goto %sNamed" % E)
    s.code("EventScript_GiveMonNamed", "call_if_eq VAR_TEMP_5, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC", "setvar VAR_RESULT, MON_GIVEN_TO_PARTY", "return")
    s.code("EventScript_GiveMonFull", "msgbox gText_NoMoreRoomForPokemon, MSGBOX_DEFAULT", "setvar VAR_RESULT, MON_CANT_GIVE", "return")
    return s


def menu(s, name, rows):
    """rows of (label, number or condition item). Leaves the chosen number in VAR_RESULT, or MULTI_B_PRESSED."""
    out = []
    for i, label in rows:
        t = "%s_Text_%s%d" % (s.name, name, i)
        s.texts.append('%s:\n\t.string "%s$"\n' % (t, label))
        out.append("dynmultipush %s, %d" % (t, i))
    return out + ["dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE"]


# --------------------------------------------------------------------------- department store
def store(Script, fix):
    from build_maps import map_json, obj, sign, warp
    from homes import shop
    out = []
    for floor, (tail, ways, counters, folk) in STORE.items():
        name = "LumenDepartmentStore_" + floor
        layout = "LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_" + tail
        s = Script(name)
        objects = [obj(G + "MART_EMPLOYEE", x, y, shop(s, "Clerk" + label, goods.split()), DOWN if y == 2 else UP) for x, y, label, goods in counters]
        objects += people(s, folk)
        bgs = []
        if floor == F1:
            bgs = [sign(2, 1, s.sign("Lift", "“LIFT CLOSED. Both TADBULB are\\n", "having lunch. Please take the stairs.”$"))]
        s.write()
        warps = [warp(x, y, "MAP_LUMEN_DEPARTMENT_STORE_" + to if to else "MAP_LUMEN_CITY", k) for x, y, to, k in ways]
        out.append((name, map_json("MAP_LUMEN_DEPARTMENT_STORE_" + floor, name, layout, "MAPSEC_LUMEN_CITY", "MUS_LILYCOVE", "MAP_TYPE_INDOOR", objects=fix(layout, objects), warps=warps, bgs=bgs, **KW)))
    name, layout = "LumenDepartmentStore_Rooftop", "LAYOUT_LILYCOVE_CITY_DEPARTMENT_STORE_ROOFTOP"
    s = Script(name)
    objects = people(s, [("MAN_3", 7, 5, UP, ["You can see the whole city from here. My house is the one with the light on."]),
                         ("WOMAN_3", 15, 5, LEFT, ["Lemonade, a bench and a breeze. That's the sixth floor, if you ask me."]),
                         ("BOY_1", 4, 4, WANDER, ["Sometimes the machine drops two cans! I tell it a joke first."])])
    s.write()
    can = "LilycoveCity_DepartmentStoreRooftop_EventScript_VendingMachine"
    out.append((name, map_json("MAP_LUMEN_DEPARTMENT_STORE_ROOFTOP", name, layout, "MAPSEC_LUMEN_CITY", "MUS_LILYCOVE", "MAP_TYPE_INDOOR", objects=fix(layout, objects),
                               warps=[warp(13, 3, "MAP_LUMEN_DEPARTMENT_STORE_5F", 1)], bgs=[sign(9, 1, can), sign(10, 1, can)], **KW)))
    return out


# --------------------------------------------------------------------------- game corner
def corner(Script, fix):
    import json
    from build_maps import map_json, obj, sign, warp
    from mapdata import ROOT
    name, layout = "LumenGameCorner", "LAYOUT_MAUVILLE_CITY_GAME_CORNER"
    s, E = Script(name), name + "_EventScript_"
    M = "MauvilleCity_GameCorner_"
    s.code("EventScript_Coins", "lock", "faceplayer", box(s.say("Welcome", ["Welcome to the LUMEN GAME CORNER, where the lights never go out!"])),
           "checkitem ITEM_COIN_CASE", "goto_if_eq VAR_RESULT, FALSE, %sGiveCase" % E, "goto %sSell" % E)
    s.code("EventScript_GiveCase", box(s.say("NoCase", ["You don't have a COIN CASE? We can't have that!", "It's your first visit, so this one's on the house."])),
           "giveitem ITEM_COIN_CASE", "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "goto_if_set FLAG_RECEIVED_LUMEN_COIN_CASE, %sSell" % E,
           "addcoins 50", "setflag FLAG_RECEIVED_LUMEN_COIN_CASE", "playse SE_SHOP", box(s.say("FirstCoins", ["And 50 coins to get you started. Good luck!"])), "goto %sSell" % E)
    s.code("EventScript_Sell", "message %sText_WereYouLookingForCoins" % M, "waitmessage", "showmoneybox 0, 0", "showcoinsbox 0, 5", "goto %sEventScript_ChooseCoinsDefault50" % M)
    ask, no = s.say("Prizes", ["Trade your coins for fabulous prizes! What will it be?"]), s.say("NoPrize", ["Come back with a full COIN CASE!"])
    sure, poor, here = s.say("Sure", ["{STR_VAR_1}! Is that the one?"]), s.say("Poor", ["Oh, dear. That's not quite enough coins."]), s.say("Here", ["Here you go! Wear it, use it, frame it!"])
    for who, rows in (("Items", PRIZES), ("Mons", PRIZE_MONS)):
        W = E + who
        labels = [(i, "%s{CLEAR_TO 0x68}%d" % (r[0], r[2])) for i, r in enumerate(rows)]
        s.code("EventScript_" + who, "lock", "faceplayer", "checkitem ITEM_COIN_CASE", "goto_if_eq VAR_RESULT, FALSE, %sEventScript_NoCoinCase" % M, "showcoinsbox 0, 0x0D", "goto %sAsk" % W)
        s.code("EventScript_%sAsk" % who, "message " + ask, "waitmessage", *menu(s, who, labels), "switch VAR_RESULT", *["case %d, %s%d" % (i, W, i) for i, _ in labels], "goto %sEnd" % W)
        for i, r in enumerate(rows):
            if who == "Items":
                s.code("EventScript_Items%d" % i, "setvar VAR_TEMP_4, ITEM_" + r[1], "setvar VAR_TEMP_3, %d" % r[2], "bufferitemname STR_VAR_1, ITEM_" + r[1], "goto %sBuy" % W)
            else:
                s.code("EventScript_Mons%d" % i, "setvar VAR_TEMP_6, SPECIES_" + r[0], "setvar VAR_TEMP_7, %d" % r[1], "setvar VAR_TEMP_3, %d" % r[2], "bufferspeciesname STR_VAR_1, SPECIES_" + r[0], "goto %sBuy" % W)
        s.code("EventScript_%sBuy" % who, "msgbox %s, MSGBOX_YESNO" % sure, "goto_if_eq VAR_RESULT, NO, %sAsk" % W, "checkcoins VAR_TEMP_2", "goto_if_lt VAR_TEMP_2, VAR_TEMP_3, %sPoor" % W,
               *(["checkitemspace VAR_TEMP_4", "goto_if_eq VAR_RESULT, FALSE, %sFull" % W, "removecoins VAR_TEMP_3", "updatecoinsbox", "additem VAR_TEMP_4", "playse SE_SHOP", box(here), "goto %sAsk" % W]
                 if who == "Items" else ["hidecoinsbox", "call Lumara_EventScript_GiveMon", "goto_if_eq VAR_RESULT, MON_CANT_GIVE, %sDone" % W, "removecoins VAR_TEMP_3", "goto %sDone" % W]))
        s.code("EventScript_%sPoor" % who, box(poor), "goto %sAsk" % W)
        if who == "Items":
            s.code("EventScript_ItemsFull", "msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT", "goto %sAsk" % W)
        else:
            s.code("EventScript_MonsDone", "release", "end")
        s.code("EventScript_%sEnd" % who, box(no), "hidecoinsbox", "release", "end")
    objects = [obj(G + "BEAUTY", 11, 2, E + "Coins", DOWN), obj(G + "BEAUTY", 13, 2, E + "Items", DOWN), obj(G + "WOMAN_5", 14, 2, E + "Mons", DOWN)]
    objects += people(s, [("GENTLEMAN", 16, 5, DOWN, ["Roulette is pure luck. I have a system for luck. It doesn't work."]), ("MANIAC", 9, 8, LEFT, ["Seven… seven… cherry. Every time. CHERRY."]),
                          ("COOK", 6, 8, RIGHT, ["I'm on my break. I've been on my break since Friday."]), ("GIRL_2", 6, 3, DOWN, ["The girl at the right counter has POKéMON for prizes! Can you win a friend? You can!"]),
                          ("OLD_MAN", 20, 8, LEFT, ["Never bet the coins you came home with. My wife told me that. She has all the coins."])])
    src = json.load(open(ROOT + "/data/maps/MauvilleCity_GameCorner/map.json"))["bg_events"]
    s.write()
    return [(name, map_json("MAP_LUMEN_GAME_CORNER", name, layout, "MAPSEC_LUMEN_CITY", "MUS_GAME_CORNER", "MAP_TYPE_INDOOR", objects=fix(layout, objects),
                            warps=[warp(11, 10, "MAP_LUMEN_CITY", 10), warp(12, 10, "MAP_LUMEN_CITY", 10)], bgs=src, **KW))]


# --------------------------------------------------------------------------- museum
def museum(Script, fix):
    from build_maps import map_json, obj, sign, warp
    out = []
    name, layout = "StonehavenMuseum_1F", "LAYOUT_LILYCOVE_CITY_LILYCOVE_MUSEUM_1F"
    s = Script(name)
    objects = people(s, [("BEAUTY", 5, 11, UP, ["Welcome to the STONEHAVEN MUSEUM! It's free today. It's free every day. Nobody ever checks the old things.",
                                                "Upstairs is the FOSSIL HALL. If you own a fossil, the professor will want to meet it."]),
                         ("EXPERT_M", 13, 7, UP, ["This hall was carved out of the cliff. We found half the exhibits while making room for the exhibits."]),
                         ("SCHOOL_KID_M", 11, 3, UP, ["The big eel in the painting looks angry. Hungry? Hangry!"]),
                         ("RICH_BOY", 19, 3, LEFT, ["How much is the museum? The whole thing. I have cash."])])
    old = [("Eel", [(1, 1), (2, 1)], ["A painting of a huge, dark eel under a sea without stars. The frame is cold."]),
           ("Star", [(5, 1), (6, 1)], ["A painting of nine islands. One bright line falls from the sky towards them."]),
           ("Boats", [(9, 1), (11, 1)], ["A sketch of boats full of tiny lanterns. “The first ferry”, says the plate."]),
           ("Garden", [(2, 6), (3, 6), (6, 6)], ["A painting of ROUTE 208's hedges. Someone in the corner is lost."]),
           ("Champion", [(19, 1), (20, 1)], ["A portrait of a CHAMPION from long ago. The nose looks a lot like CALDER's."]),
           ("Tablet", [(16, 9), (17, 9), (18, 9)], ["A stone tablet. “WE LIT THE LAMP AND THE SEA WENT QUIET.”", "The rest has been licked away by the tide."]),
           ("Bird", [(15, 12)], ["A sculpture of a bird with no wings. “Work in progress”, says the plate. It's two hundred years old."]),
           ("Ball", [(18, 11)], ["The first POKé BALL ever sold in LUMARA. There's a dent. The POKéMON won."])]
    bgs = [sign(x, y, look) for label, at, lines in old for look in [s.npc(label, lines)] for x, y in at]
    s.parts = [p.replace("MSGBOX_NPC", "MSGBOX_SIGN") if any("EventScript_%s::" % o[0] in p for o in old) else p for p in s.parts]
    s.write()
    out.append((name, map_json("MAP_STONEHAVEN_MUSEUM_1F", name, layout, "MAPSEC_STONEHAVEN_TOWN", "MUS_LILYCOVE_MUSEUM", "MAP_TYPE_INDOOR", objects=fix(layout, objects),
                               warps=[warp(9, 13, "MAP_STONEHAVEN_TOWN", 6), warp(10, 13, "MAP_STONEHAVEN_TOWN", 6), warp(16, 1, "MAP_STONEHAVEN_MUSEUM_2F", 0)], bgs=bgs, **KW)))

    name, layout = "StonehavenMuseum_2F", "LAYOUT_LILYCOVE_CITY_LILYCOVE_MUSEUM_2F"
    s, E = Script(name), name + "_EventScript_"
    # the professor
    T = {k: s.say(k, v) for k, v in dict(
        Hello=["PROF. MARLSTONE: Fossils! Did somebody say fossils? I did. I say it a lot.", "My machine can wake one up. It takes a minute and most of the town's power."],
        None_=["Bring me a fossil and I'll show you what it was! My sister by the sand pile lets people dig for them."], Which=["Which one shall we wake?"],
        How=["Now, the dial has two settings.", "ANCIENT brings back what it really was, a hundred million years ago. MODERN wakes the little cousin that still lives today.",
             "Which setting would you like?"], No=["No hurry. It has waited a hundred million years."], Go=["Stand back! Further! Hold on to your hat!"], Done=["It's awake! And it's looking at you! Go on, say hello."]).items()}
    s.code("EventScript_Professor", "lock", "faceplayer", box(T["Hello"]), "setvar VAR_TEMP_4, 0",
           *[x for i, (item, _, _) in enumerate(FOSSILS) for x in ("checkitem ITEM_" + item, "call_if_eq VAR_RESULT, TRUE, %sHas%d" % (E, i))],
           "goto_if_eq VAR_TEMP_4, 0, %sNoFossil" % E, "message " + T["Which"], "waitmessage", "dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE",
           "goto_if_eq VAR_RESULT, MULTI_B_PRESSED, %sNotNow" % E, "copyvar VAR_TEMP_3, VAR_RESULT", "message " + T["How"], "waitmessage",
           *menu(s, "Dial", [(0, "ANCIENT"), (1, "MODERN")]), "goto_if_eq VAR_RESULT, MULTI_B_PRESSED, %sNotNow" % E, "copyvar VAR_TEMP_4, VAR_RESULT", "switch VAR_TEMP_3",
           *["case %d, %sWake%d" % (i, E, i) for i in range(len(FOSSILS))], "release", "end")
    for i, (item, old_, new) in enumerate(FOSSILS):
        s.texts.append('%s_Text_Fossil%d:\n\t.string "%s$"\n' % (name, i, item.replace("_", " ")))
        s.code("EventScript_Has%d" % i, "dynmultipush %s_Text_Fossil%d, %d" % (name, i, i), "setvar VAR_TEMP_4, 1", "return")
        s.code("EventScript_Wake%d" % i, "setvar VAR_TEMP_3, ITEM_" + item, "setvar VAR_TEMP_6, SPECIES_" + old_, "goto_if_eq VAR_TEMP_4, 0, %sWake" % E, "setvar VAR_TEMP_6, SPECIES_" + new, "goto %sWake" % E)
    s.code("EventScript_Wake", box(T["Go"]), "closemessage", "removeitem VAR_TEMP_3", "playse SE_PC_ON", "delay 30", "playse SE_M_CHARGE", "fadescreen FADE_TO_WHITE", "delay 90",
           "playse SE_BALL_OPEN", "fadescreen FADE_FROM_WHITE", "playmoncry VAR_TEMP_6, CRY_MODE_NORMAL", box(T["Done"]), "waitmoncry", "setvar VAR_TEMP_7, %d" % FOSSIL_LEVEL,
           "call Lumara_EventScript_GiveMon", "goto_if_eq VAR_RESULT, MON_CANT_GIVE, %sGiveBack" % E, "release", "end")
    s.code("EventScript_GiveBack", "additem VAR_TEMP_3", "release", "end")
    s.code("EventScript_NoFossil", box(T["None_"]), "release", "end")
    s.code("EventScript_NotNow", box(T["No"]), "release", "end")
    # the dig
    d = {k: s.say(k, v) for k, v in dict(
        DigFree=["Psst! See this crate of sand? It came straight out of ECHO TUNNEL. There's a fossil in every one.", "Your first dig is on the museum. Go on, hands in!"],
        DigAsk=["Another crate? Digging costs ¥3000, and you keep what you find."], DigPoor=["Sand is cheap. My sister's machine isn't. Come back with ¥3000."], DigNo=["The sand will be here. That's what sand does."],
        DigFind=["There's something in here… Something hard… Got it!"], DigDone=["Lovely! Now take it to my sister before she says “fossils” again."]).items()}
    s.code("EventScript_Digger", "lock", "faceplayer", "goto_if_set FLAG_STONEHAVEN_FIRST_DIG, %sPay" % E, box(d["DigFree"]), "goto %sDig" % E)
    s.code("EventScript_Pay", "showmoneybox 0, 0", "msgbox %s, MSGBOX_YESNO" % d["DigAsk"], "goto_if_eq VAR_RESULT, NO, %sDigNo" % E, "checkmoney %d" % DIG_PRICE,
           "goto_if_eq VAR_RESULT, FALSE, %sDigPoor" % E, "removemoney %d" % DIG_PRICE, "updatemoneybox", "playse SE_SHOP", "hidemoneybox", "goto %sDig" % E)
    s.code("EventScript_Dig", box(d["DigFind"]), "random %d" % len(FOSSILS), "switch VAR_RESULT", *["case %d, %sFind%d" % (i, E, i) for i in range(len(FOSSILS))], "release", "end")
    for i, (item, _, _) in enumerate(FOSSILS):
        s.code("EventScript_Find%d" % i, "giveitem ITEM_" + item, "goto %sFound" % E)
    s.code("EventScript_Found", "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "setflag FLAG_STONEHAVEN_FIRST_DIG", box(d["DigDone"]), "release", "end")
    s.code("EventScript_DigPoor", box(d["DigPoor"]), "hidemoneybox", "release", "end")
    s.code("EventScript_DigNo", box(d["DigNo"]), "hidemoneybox", "release", "end")
    objects = [obj(G + "SCIENTIST_2", 13, 4, E + "Professor", DOWN), obj(G + "HIKER", 4, 4, E + "Digger", DOWN)]
    objects += people(s, [("LITTLE_BOY", 9, 8, RIGHT, ["That one had claws! That one had a shell! That one had NO FACE!"]), ("WOMAN_4", 19, 10, UP, ["They lived, they napped, and now they're famous. I should nap more."]),
                          ("PSYCHIC_M", 15, 7, UP, ["If I stare long enough, they stare back."])])
    cases = [((2, 3), "Shells", ["“HELIX and DOME FOSSILS. They shared the same sea and never got along.”"]), ((10, 11), "Wings", ["“OLD AMBER. Something with wings fell asleep near a very sticky tree.”"]),
             ((18, 19), "Roots", ["“ROOT and CLAW FOSSILS. One stayed put. The other one ate it.”"])]
    low = [((6, 7), "Heads", ["“SKULL and ARMOR FOSSILS. An argument that lasted ten million years.”"]), ((14, 15), "Late", ["“JAW and SAIL FOSSILS, COVER and PLUME FOSSILS. New in the collection! Well, not new.”"])]
    bgs = []
    for y, group in ((6, cases), (10, low)):
        for xs, label, lines in group:
            look = s.npc("Case" + label, lines)
            bgs += [sign(x, y, look) for x in xs]
    s.parts = [p.replace("MSGBOX_NPC", "MSGBOX_SIGN") if "EventScript_Case" in p else p for p in s.parts]
    s.write()
    out.append((name, map_json("MAP_STONEHAVEN_MUSEUM_2F", name, layout, "MAPSEC_STONEHAVEN_TOWN", "MUS_LILYCOVE_MUSEUM", "MAP_TYPE_INDOOR", objects=fix(layout, objects),
                               warps=[warp(13, 1, "MAP_STONEHAVEN_MUSEUM_1F", 2)], bgs=bgs, **KW)))
    return out


# --------------------------------------------------------------------------- services
def services(Script, fix):
    from build_maps import map_json, obj, warp
    from lumara_data import ISLANDS
    out = []

    def house(name, map_id, town, back, layout, doors, main, folk):
        s = Script(name)
        objects = [obj(G + g, x, y, script, f) for g, x, y, script, f in main] + people(s, folk)
        s.write()
        music = next((d["town_music"] for d in ISLANDS if d["const"] == town), "MUS_LILYCOVE")
        out.append((name, map_json(map_id, name, layout, "MAPSEC_" + town, music, "MAP_TYPE_INDOOR", objects=fix(layout, objects), warps=[warp(x, y, "MAP_" + town, back) for x, y in doors], **KW)))
    # whoever a script moves has to be the first person of their map, as in Hoenn
    house("DriftwoodCity_DayCare", "MAP_DRIFTWOOD_CITY_DAY_CARE", "DRIFTWOOD_CITY", 8, "LAYOUT_ROUTE117_POKEMON_DAY_CARE", ((2, 8), (3, 8)),
          [("OLD_WOMAN", 2, 2, "Route117_PokemonDayCare_EventScript_DaycareWoman", DOWN), ("OLD_MAN", 5, 5, "Route117_EventScript_DaycareMan", DOWN)],
          [("LITTLE_GIRL", 9, 3, LOOK, ["I work here! I throw the ball. They bring the ball. I throw the ball.", "Talk to Grandpa now and then. Sometimes he finds an EGG!"])])
    house("CoralportCity_NameRater", "MAP_CORALPORT_CITY_NAME_RATER", "CORALPORT_CITY", 8, "LAYOUT_HOUSE_WITH_BED", ((3, 7), (4, 7)),
          [("EXPERT_M", 7, 5, "SlateportCity_NameRatersHouse_EventScript_NameRater", LEFT)],
          [("GIRL_1", 2, 5, UP, ["He renamed our boat four times. It's called BOAT again."])])
    house("EmberfallTown_MoveDeleter", "MAP_EMBERFALL_TOWN_MOVE_DELETER", "EMBERFALL_TOWN", 5, "LAYOUT_SOOTOPOLIS_CITY_HOUSE1", ((3, 6), (4, 6)),
          [("EXPERT_M", 2, 4, "LilycoveCity_MoveDeletersHouse_EventScript_MoveDeleter", DOWN)],
          [("WOMAN_2", 6, 5, LEFT, ["Uncle makes POKéMON forget their moves. Then he forgets which ones."])])
    house("SkyreachTown_MoveReminder", "MAP_SKYREACH_TOWN_MOVE_REMINDER", "SKYREACH_TOWN", 6, "LAYOUT_ROUTE114_LANETTES_HOUSE", ((5, 7), (6, 7)),
          [("FAT_MAN", 5, 4, "FallarborTown_MoveRelearnersHouse_EventScript_MoveRelearner", DOWN)],
          [("POKEFAN_F", 8, 5, LEFT, ["He remembers every move there is, but not where he put his glasses.", "He takes HEART SCALES. The fifth floor of LUMEN CITY's department store sells them."])])
    return out


def maps(Script, fix):
    return store(Script, fix) + corner(Script, fix) + museum(Script, fix) + services(Script, fix)
