"""More doors to knock on: shops with their own building, market stalls and extra homes in Lumara's towns.

Used by lumara_gen.py for islands 2-8 and by lumara_maps.py for Coralport City.
"""
import re

DOWN, UP, LEFT, RIGHT = ("MOVEMENT_TYPE_FACE_" + d for d in ("DOWN", "UP", "LEFT", "RIGHT"))
LOOK, WANDER = "MOVEMENT_TYPE_LOOK_AROUND", "MOVEMENT_TYPE_WANDER_AROUND"
G = "OBJ_EVENT_GFX_"

ROOMS = {   # layout, the two door tiles, where people stand
    "parlor": ("LAYOUT_HOUSE1", ((3, 8), (4, 8)), [(6, 4, DOWN), (2, 6, UP), (8, 6, LEFT)]),
    "kitchen": ("LAYOUT_HOUSE2", ((3, 7), (4, 7)), [(8, 4, DOWN), (2, 4, RIGHT), (8, 6, LEFT)]),
    "tatami": ("LAYOUT_HOUSE3", ((3, 7), (4, 7)), [(7, 4, DOWN), (2, 4, RIGHT), (8, 5, LEFT)]),
    "study": ("LAYOUT_HOUSE4", ((3, 8), (4, 8)), [(5, 6, DOWN), (2, 4, RIGHT), (8, 6, LEFT)]),
    "bedroom": ("LAYOUT_HOUSE_WITH_BED", ((4, 7), (3, 7)), [(5, 4, DOWN), (2, 5, UP), (6, 3, DOWN)]),
    "cabin": ("LAYOUT_PACIFIDLOG_TOWN_HOUSE1", ((4, 8), (5, 8)), [(5, 6, DOWN), (2, 4, RIGHT), (7, 6, LEFT)]),
    "hall": ("LAYOUT_RUSTBORO_CITY_HOUSE", ((5, 8), (6, 8)), [(5, 6, DOWN), (9, 4, LEFT), (2, 5, RIGHT)]),
    "herbs": ("LAYOUT_LAVARIDGE_TOWN_HERB_SHOP", ((3, 7), (4, 7)), [(7, 4, DOWN), (9, 4, LEFT), (5, 5, RIGHT)]),
    "club": ("LAYOUT_DEWFORD_TOWN_HALL", ((5, 8), (6, 8)), [(6, 3, DOWN), (8, 6, LEFT), (14, 7, LEFT), (2, 3, RIGHT)]),
    "flat": ("LAYOUT_RUSTBORO_CITY_FLAT1_1F", ((6, 7), (7, 7)), [(5, 4, DOWN), (9, 6, RIGHT), (10, 3, DOWN)]),
}

# town constant -> homes: room, gift (item, before, after) from the first person, then everybody else
HOMES = {
    "MOSSGROVE_TOWN": [
        ("cabin", G + "OLD_WOMAN", ("SITRUS_BERRY", ["Sit, sit! Nobody leaves my house with an empty bag.", "Here. The forest dropped it, so it's yours."],
                                    ["The roof leaks a little when it rains. The forest likes to visit."]),
         [(G + "BOY_1", ["Grandma knows the name of every tree.", "Most of them are called Greg."])]),
    ],
    "EMBERFALL_TOWN": [
        ("herbs", G + "EXPERT_F", ("RED_CARD", ["Hot tea? Hot soup? Hot towel? No?", "Then take this. It's red, so it matches the town."],
                                   ["Everything here is served hot. We don't have a choice."]),
         [(G + "WOMAN_2", ["I came for the hot spring and stayed for eleven years."])]),
    ],
    "DRIFTWOOD_CITY": [
        ("tatami", G + "FISHERMAN", ("SHOAL_SALT", ["Know what's better than one house by the canal? This one.", "Have some salt from the lagoon. I've got sacks of it."],
                                     ["You can hear the water under the floor. That's how I know it's still there."]),
         [(G + "WOMAN_1", ["The bridges are made from the old ferry. She still creaks when the tide turns."])]),
        ("cabin", G + "SAILOR", ("NET_BALL", ["I built this place out of three shipwrecks and a piano.", "This was inside the piano."],
                                 ["The stairs play a little tune. Shame there's nothing upstairs."]),
         [(G + "TUBER_F", ["Uncle's house has portholes! I counted eight!"])]),
        ("study", G + "POKEFAN_M", ("LUCK_INCENSE", ["Welcome to the PALM CLUB! We sit under palms.", "New members get this. You're a member now. Congratulations."],
                                    ["The next meeting is today. So was the last one."]),
         [(G + "POKEFAN_F", ["We used to meet outside, until the coconuts got big."]), (G + "BOY_2", ["I'm the club's treasurer. We have one coconut."])]),
        ("bedroom", G + "WOMAN_4", ("REVIVE", ["Shh! My husband's asleep. He works the night market.", "Take this and tiptoe, please."],
                                    ["He says the night market is busy. I've never seen it. It's always night."]), []),
    ],
    "STONEHAVEN_TOWN": [
        ("hall", G + "BLACK_BELT", ("PROTEIN", ["This table is one stone. So is the chair. So was breakfast.", "Here! Get strong!"],
                                    ["I haven't moved the furniture in years. I've tried."]),
         [(G + "LITTLE_BOY", ["Dad fell off the ledge yesterday. He says he jumped."])]),
        ("study", G + "SCIENTIST_1", ("KINGS_ROCK", ["I study the cliffs. They're four million years old and still very quiet.", "This one's a duplicate. Please, take it."],
                                      ["Every layer of rock is a page. I'm on page two."]),
         [(G + "EXPERT_M", ["The houses at the top get the view. The houses at the bottom get the mail."])]),
    ],
    "DUSKMOOR_TOWN": [
        ("bedroom", G + "GIRL_2", ("SPOOKY_PLATE", ["You're real! I bet my sister you'd be real!", "She owes me this, so now it's yours."],
                                   ["I leave my curtains open. It's always a good time to go to bed."]),
         [(G + "TWIN", ["I lost the bet. I thought you'd float."])]),
        ("cabin", G + "OLD_MAN", ("NUGGET", ["I kept the lighthouse before SELWYN did. Forty winters.", "My last pay was this. I never found anything to buy."],
                                  ["When the lamp was lit, you could read a book on the dock at midnight."]),
         [(G + "MANIAC", ["He tells the lighthouse story every night. The ending keeps changing."])]),
    ],
    "LUMEN_CITY": [
        ("flat", G + "MAN_3", ("BIG_NUGGET", ["LUMEN TOWER, ground floor! The lift is out until TADBULB feels better.", "You came all this way to visit? Here, from all of us!"],
                               ["The stairs go up to the fifth floor. After that, it's the lift or a very long rope."]),
         [(G + "WOMAN_5", ["I live on the thirty-eighth floor. I've lived down here since Tuesday."]),
          (G + "SCHOOL_KID_M", ["No lift, no school! It's on the twelfth floor."])]),
        ("kitchen", G + "RICH_BOY", ("AMULET_COIN", ["Do you like money? I like money. We should be friends.", "Friends give each other things. I'll go first."],
                                     ["Your turn next time. I'll remember."]),
         [(G + "GENTLEMAN", ["My son will run the city one day. I'm thinking of moving."])]),
        ("study", G + "SCIENTIST_2", ("MAGNET", ["Careful! Everything in here is plugged into everything else.", "Except this. I don't know what this is for."],
                                      ["If the lights go out, count to three. If they come back, that wasn't me."]), []),
        ("club", G + "BEAUTY", ("WIDE_LENS", ["Welcome to the LUMEN PHOTO CLUB! Everyone's a star here.", "Try this lens on somebody."],
                                ["We only take pictures at night. The city does the rest."]),
         [(G + "CAMERAMAN", ["I've photographed all thousand lights. Number 612 blinked."]), (G + "ROCKER", ["Is my hair in the picture? Get my hair in the picture."]),
          (G + "LASS", ["Last week we had a MUNNA in the studio. Every picture came out dreamy."])]),
        ("hall", G + "PSYCHIC_M", ("PP_UP", ["You'll open the door, say hello, and take this from me.", "See? Works every time."],
                                   ["You'll leave now. Mind the lamp post. The other one."]),
         [(G + "WOMAN_4", ["He tells me how every film ends. During the film."])]),
    ],
    "SKYREACH_TOWN": [
        ("bedroom", G + "WOMAN_2", ("NEVER_MELT_ICE", ["Shut the door! You're letting the warm out!", "This came down the chimney. It hasn't melted since."],
                                    ["We heat the house with one candle and a lot of blankets."]),
         [(G + "LITTLE_GIRL", ["Snow is just rain that dressed up."])]),
        ("parlor", G + "HIKER", ("RARE_CANDY", ["Cocoa? I make it for everyone who climbed the whole road.", "You earned something stronger, too."],
                                 ["The first cup's free. So are the others. I'm bad at this."]),
         [(G + "PICNICKER", ["Four cups! I can feel my toes again!"]), (G + "CAMPER", ["Six cups! I can hear colors!"])]),
    ],
    "CORALPORT_CITY": [
        ("club", G + "POKEFAN_M", ("SILK_SCARF", ["The CORALPORT PORT HOUSE! Sailors, songs and very old biscuits.", "You're new to the isles? You'll want this. It gets windy."],
                                   ["Every ship that ever docked here has its name on that wall."]),
         [(G + "SAILOR", ["I'll sail again tomorrow. I said that yesterday, too."]), (G + "BLACK_BELT", ["I load the ships. This arm's called Port. That one's Starboard."]),
          (G + "GIRL_3", ["Someone sings here every night. Tonight it's me. Sorry in advance."])]),
        ("kitchen", G + "WOMAN_1", ("QUICK_CLAW", ["My MEOWTH steals from the market and hides it here.", "This isn't mine. It's not yours, either. It is now."],
                                    ["If you see a stall owner, you were never here."]),
         [(G + "LITTLE_BOY", ["The market has berries! And shouting!"])]),
        ("tatami", G + "OLD_MAN", ("EVERSTONE", ["I sorted pebbles on this beach for thirty years.", "Here's the best one. It never changes. I like that about it."],
                                   ["The sea makes new pebbles faster than I can sort them."]), []),
    ],
}

# towns with a shop of their own; everywhere else the Pokémon Center has a counter. Somebody is always browsing.
SHOPPERS = {
    "EMBERFALL_TOWN": (G + "HIKER", ["BURN HEAL. All of it. You'll see why."]),
    "DRIFTWOOD_CITY": (G + "TUBER_M", ["Do they sell sand here? …Why not?"]),
    "STONEHAVEN_TOWN": (G + "MAN_2", ["Even the shelves are stone. Good shelves."]),
    "LUMEN_CITY": (G + "WOMAN_5", ["The vendors in the square have things you won't find in here. TMs, even!"]),
    "SKYREACH_TOWN": (G + "COOLTRAINER_F", ["FULL RESTORES! The LEAGUE eats them like candy. So will you."]),
}
VENDORS = {     # spot -> look, greeting, goods
    "DRIFTWOOD_CITY": [("vendor", G + "FISHERMAN", "Fresh off the boat! BALLS for things that swim!", ["NET_BALL", "DIVE_BALL", "QUICK_BALL", "FRESH_WATER", "MYSTIC_WATER"])],
    "LUMEN_CITY": [("vendor", G + "SCHOOL_KID_M", "TMs! Used once, good as new!", ["TM_THUNDERBOLT", "TM_ICE_BEAM", "TM_FLAMETHROWER", "TM_PSYCHIC", "TM_SLUDGE_BOMB", "TM_SHADOW_BALL"]),
                   ("vendor2", G + "WOMAN_3", "Vitamins! Bright lights need strong POKéMON!", ["HP_UP", "PROTEIN", "IRON", "CALCIUM", "ZINC", "CARBOS"])],
    "CORALPORT_CITY": [("vendor", G + "WOMAN_2", "Berries! Picked this morning, sold by noon!", ["ORAN_BERRY", "PECHA_BERRY", "CHERI_BERRY", "CHESTO_BERRY", "RAWST_BERRY", "PERSIM_BERRY"]),
                       ("vendor2", G + "MAN_1", "Everything a new trainer forgets to pack!", ["REPEL", "POKE_DOLL", "X_ATTACK", "X_DEFENSE", "X_SPEED", "GUARD_SPEC"])],
}
NPCS = {    # island -> people for the spots npc3 and up
    2: [(G + "BUG_CATCHER", ["There's a whole clearing in the woods with nobody in it! I'm nobody, so I went."])],
    3: [(G + "MAN_4", ["The grass is grey, the trees are orange and the water is hot.", "Home, sweet home."])],
    4: [(G + "TUBER_M", ["This is the exact middle of DRIFTWOOD CITY! I measured with my feet."]),
        (G + "WOMAN_4", ["East side for the GYM and the harbor. West side for the shops and the gossip."]),
        (G + "OLD_MAN", ["The canal was here first. We just built around it."])],
    5: [(G + "WOMAN_1", ["The GYM is on the top step, of course. LEADER GARROW likes to look down on people. Kindly."])],
    6: [(G + "BOY_1", ["Our house faces the trees. The trees face our house. Nobody blinks."])],
    7: [(G + "BEAUTY", ["Meet me at the fountain, they said. They didn't say when."]),
        (G + "MAN_3", ["The shops are up here, the homes are down there, and the lights are everywhere."]),
        (G + "LASS", ["ROUTE 208's garden starts right behind those trees. I go every day."]),
        (G + "WOMAN_2", ["Five floors of shopping and a roof! My feet have filed a complaint."]),
        (G + "ROCKER", ["The GAME CORNER gives you a COIN CASE on your first visit. That's how they get you."]),
        (G + "OLD_MAN", ["Two fountains. That's how you know it's a real city."])],
    8: [(G + "HIKER", ["This is as high as LUMARA gets. After this, it's just weather."])],
}


def flags():
    return ["FLAG_RECEIVED_%s_HOME_%d_GIFT" % (c, i) for c, hs in HOMES.items() for i in range(2, len(hs) + 2)]


def camel(const):
    return "".join(p.capitalize() for p in const.split("_"))


def price(item):
    """False for things a shop would give away. The Escape Rope is a free key item on purpose (I_KEY_ESCAPE_ROPE)."""
    from mapdata import ROOT
    entry = re.search(r"\n    \[ITEM_%s\] =.*?\.price = (.*?),\n" % item, open(ROOT + "/src/data/items.h").read(), re.S).group(1)
    return item == "ESCAPE_ROPE" or entry != "0" and not re.search(r"\? 0\b", entry)


def shop(s, label, goods, greeting=None):
    """A counter: the shared greeting indoors, a vendor's own cry outdoors."""
    for item in goods:
        assert price(item), "%s is free" % item
    t = "message %s" % s.say(label + "Greeting", [greeting]) if greeting else "message gText_HowMayIServeYou"
    s.code("EventScript_" + label, "lock", "faceplayer", t, "waitmessage", "pokemart %s_%sGoods" % (s.name, label),
           "msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT", "release", "end")
    s.parts.append("\t.align 2\n%s_%sGoods:\n%s\tpokemartlistend\n" % (s.name, label, "".join("\t.2byte ITEM_%s\n" % i for i in goods)))
    return "%s_EventScript_%s" % (s.name, label)


CORALPORT = [    # spot, look, lines
    ("npc1", G + "SAILOR", ["This stall's mine. I sell nothing. I just like the shade."]),
    ("npc2", G + "GIRL_1", ["Fresh lemonade! Sold out! I drank it!"]),
    ("npc3", G + "RICH_BOY", ["CORALPORT is the first big city most trainers see. DRIFTWOOD CITY and LUMEN CITY are bigger still!"]),
    ("npc4", G + "OLD_WOMAN", ["The market used to be one man with one berry. Look at it now."])]


def coralport(Script, m=None, objects=None):
    """The market's scripts, or with a map the people who stand there."""
    s = Script("CoralportMarket")
    for i, (spot, gfx, cry, goods) in enumerate(VENDORS["CORALPORT_CITY"], 1):
        label = shop(s, "Vendor%d" % i, goods, cry)
        if m:
            objects.append(obj_at(gfx, m, spot, label))
    for spot, gfx, lines in CORALPORT:
        label = s.npc(spot.capitalize(), lines)
        if m:
            objects.append(obj_at(gfx, m, spot, label))
    return s


def obj_at(gfx, m, spot, label):
    from build_maps import obj
    return obj(gfx, *m.spots[spot], label, DOWN)


def home_name(const, i):
    return camel(const) + ("_House%d" % (i + 1 if const == "CORALPORT_CITY" else i))


def home_id(const, i):
    return "MAP_%s_HOUSE%d" % (const, i + 1 if const == "CORALPORT_CITY" else i)


def maps(Script, const, sec, music, first_warp, mart=None):
    """The indoor maps behind a town's extra doors. first_warp: the warp number of the first of them outside."""
    from build_maps import map_json, obj, warp
    out, w = [], first_warp
    kw = dict(show_name=False, cycling=False)
    if mart:
        name = camel(const) + "_Mart"
        s = Script(name)
        clerk = shop(s, "Clerk", mart)
        gfx, lines = SHOPPERS[const]
        out.append((name, map_json("MAP_%s_MART" % const, name, "LAYOUT_MART", sec, "MUS_POKE_MART", "MAP_TYPE_INDOOR",
                                   objects=[obj(G + "MART_EMPLOYEE", 1, 3, clerk, RIGHT), obj(gfx, 5, 5, s.npc("Shopper", lines), LOOK)],
                                   warps=[warp(x, 7, "MAP_" + const, w) for x in (3, 4)], **kw)))
        s.write()
        w += 1
    for i, (room, gfx, (item, before, after), others) in enumerate(HOMES[const], 2):
        layout, doors, spots = ROOMS[room]
        name, flag = home_name(const, i), "FLAG_RECEIVED_%s_HOME_%d_GIFT" % (const, i)
        s = Script(name)
        E = name + "_EventScript_"
        s.code("EventScript_Host", "lock", "faceplayer", "goto_if_set %s, %sAfter" % (flag, E), "msgbox %s, MSGBOX_DEFAULT" % s.say("Gift", before),
               "giveitem ITEM_" + item, "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "setflag " + flag, "goto %sAfter" % E)
        s.code("EventScript_After", "msgbox %s, MSGBOX_DEFAULT" % s.say("After", after), "release", "end")
        objects = [obj(gfx, *spots[0][:2], E + "Host", spots[0][2])]
        for k, ((g, lines), (x, y, f)) in enumerate(zip(others, spots[1:]), 1):
            objects.append(obj(g, x, y, s.npc("Guest%d" % k, lines), f))
        s.write()
        out.append((name, map_json(home_id(const, i), name, layout, sec, music, "MAP_TYPE_INDOOR", objects=objects,
                                   warps=[warp(x, y, "MAP_" + const, w) for x, y in doors]
                                   + ([warp(2, 1, "MAP_LUMEN_TOWER_2F", 0)] if (const, i) == ("LUMEN_CITY", 2) else []), **kw)))
        w += 1
    return out
