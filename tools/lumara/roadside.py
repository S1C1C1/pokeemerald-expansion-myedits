"""The trainers who fill the longer roads of islands 2-8 and Summit Isle: spots t3 and up on every route."""

B, C, L, F = "OBJ_EVENT_GFX_BUG_CATCHER", "OBJ_EVENT_GFX_CAMPER", "OBJ_EVENT_GFX_LASS", "OBJ_EVENT_GFX_FISHERMAN"
# route -> (key, class, pic, gender, music, team, look, before, beaten, after)
TRAINERS = {
    203: [
        ("MOSS", "Youngster", "Youngster", "Male", "Male", [("Seedot", 16), ("Lotad", 17)], "OBJ_EVENT_GFX_YOUNGSTER",
         ["This pond is mine! I found it first!"], ["Fine, we can share it."], ["LOTAD floats. SEEDOT rolls. It's a good pond."]),
        ("HAZEL", "Picnicker", "Picnicker", "Female", "Female", [("Zigzagoon", 16), ("Lillipup", 17)], "OBJ_EVENT_GFX_PICNICKER",
         ["I'm lost, and I'm not letting you leave first!"], ["Now I'm lost AND beaten."], ["Every tree looks the same. Follow the sand path. That's what I should have done."]),
        ("ALDER", "Camper", "Camper", "Male", "Male", [("Snom", 17), ("Nymble", 17), ("Skwovet", 18)], C,
         ["Rule one of camping: always battle whoever walks by!"], ["Rule two: know when to pack up."], ["There's a quiet clearing out west. Nobody goes there."]),
        ("FERNA", "Lass", "Lass", "Female", "Female", [("Milcery", 17), ("Fletchling", 18)], L,
         ["Town's just up ahead. You're not getting there for free!"], ["Free passage, then!"], ["LEADER FEN says the forest picks who gets through."]),
    ],
    204: [
        ("PYRA", "Kindler", "Kindler", "Male", "Hiker", [("Magby", 23), ("Charmeleon", 24)], "OBJ_EVENT_GFX_MAN_4",
         ["You're standing in ash. That used to be a mountain!"], ["Now I'm the ash."], ["Shake out your shoes before you go into town."]),
        ("GRITT", "Ruin Maniac", "Ruin Maniac", "Male", "Hiker", [("Dreepy", 23), ("Yamask", 24)], "OBJ_EVENT_GFX_MANIAC",
         ["There's a city under this ash! Probably! Help me dig, or battle me!"], ["Dug my own grave!"], ["So far I've found a spoon."]),
        ("SORREL", "Picnicker", "Picnicker", "Female", "Female", [("Yungoos", 23), ("Dunsparce", 24)], "OBJ_EVENT_GFX_PICNICKER",
         ["Orange leaves all year round! Isn't it pretty?"], ["Pretty embarrassing…"], ["The trees here turned orange and stayed that way. They like the heat."]),
        ("KILN", "Hiker", "Hiker", "Male", "Hiker", [("Rockruff", 24), ("Bonsly", 25)], "OBJ_EVENT_GFX_HIKER",
         ["Left, right, left, right! This road never goes straight!"], ["Straight to the POKéMON CENTER for me."], ["Rocks on the left, rocks on the right, town in front."]),
    ],
    205: [
        ("SANDY", "Tuber F", "Tuber F", "Female", "Girl", [("Mareanie", 26), ("Binacle", 27)], "OBJ_EVENT_GFX_TUBER_F",
         ["You walked on my sand POKéMON! Battle!"], ["You flattened it twice!"], ["It was a STARYU. Now it's a pancake."]),
        ("PALMER", "Camper", "Camper", "Male", "Male", [("Exeggcute", 26), ("Farfetchd", 27)], C,
         ["See these palms? EXEGGCUTE thinks they're its big brothers!"], ["Shaken out of the tree!"], ["Don't nap under the palms. Trust me."]),
        ("SHELLY", "Swimmer F", "Swimmer F", "Female", "Swimmer", [("Ducklett", 26), ("Chinchou", 27)], "OBJ_EVENT_GFX_SWIMMER_F",
         ["The lagoon is warm, and I'm just warming up!"], ["Cold water!"], ["There's a sandbank in the lagoon. You'd need SURF to reach it."]),
        ("ROWAN", "Fisherman", "Fisherman", "Male", "Hiker", [("Arrokuda", 27), ("Horsea", 27), ("Corphish", 28)], F,
         ["Quiet beach, calm sea… and a trainer! Finally, a bite!"], ["The one that got away."], ["DRIFTWOOD CITY's market sells good bait. And good BALLS."]),
    ],
    206: [
        ("BASIL", "Camper", "Camper", "Male", "Male", [("Audino", 32), ("Bouffalant", 33)], C,
         ["Up the stairs, across, up the stairs, across! My legs!"], ["I need to sit down."], ["Going back is quicker. Just hop off the ledges."]),
        ("SIERRA", "Picnicker", "Picnicker", "Female", "Female", [("Pachirisu", 32), ("Pincurchin", 33)], "OBJ_EVENT_GFX_PICNICKER",
         ["I came to paint the cliffs. Hold still, you're in my picture!"], ["You smudged it!"], ["I'll call this one “Trainer, Winning”."]),
        ("MASON", "Black Belt", "Black Belt", "Male", "Intense", [("Clobbopus", 32), ("Gurdurr", 33)], "OBJ_EVENT_GFX_BLACK_BELT",
         ["I carried these stairs up here on my back! Some of them! One!"], ["My back!"], ["STONEHAVEN's walls have stood for three hundred years."]),
        ("CLIFFORD", "Hiker", "Hiker", "Male", "Hiker", [("Silicobra", 32), ("Shieldon", 32), ("Nosepass", 33)], "OBJ_EVENT_GFX_HIKER",
         ["CLIFFORD of the cliffs, they call me! Well, I call me that!"], ["Off the edge!"], ["NOSEPASS always points north. That's how I found my way up."]),
    ],
    207: [
        ("NETTLE", "Hex Maniac", "Hex Maniac", "Female", "Suspicious", [("Honedge", 35), ("Frillish", 35), ("Spiritomb", 36)], "OBJ_EVENT_GFX_HEX_MANIAC",
         ["You walked past me twice and never saw me. Hee hee!"], ["I should have stayed hidden."], ["Some paths here go nowhere. That's where the good things are."]),
        ("ELDER", "Expert", "Expert M", "Male", "Intense", [("Frigibax", 35), ("Spoink", 35), ("Lairon", 36)], "OBJ_EVENT_GFX_EXPERT_M",
         ["In my day the lighthouse lit this whole wood. Now I need glasses!"], ["Didn't see that move coming, either."], ["The trees grew tall when the light went out. They're looking for it."]),
        ("CROW", "Bird Keeper", "Bird Keeper", "Male", "Cool", [("Butterfree", 35), ("Fearow", 35), ("Dodrio", 36)], "OBJ_EVENT_GFX_MAN_5",
         ["My birds see fine in the dark. Do yours?"], ["Feathers everywhere…"], ["If a branch blinks at you, it isn't a branch."]),
        ("TWILA", "Lass", "Lass", "Female", "Female", [("Sinistea", 36), ("Snover", 36), ("Watchog", 37)], L,
         ["Tea time in the haunted woods! You're the guest!"], ["You spilled everything!"], ["SINISTEA says you have lovely manners. For a winner."]),
    ],
    208: [
        ("PRIMROSE", "Aroma Lady", "Aroma Lady", "Female", "Female", [("Shiinotic", 40), ("Ribombee", 40), ("Bellossom", 41)], "OBJ_EVENT_GFX_WOMAN_3",
         ["I planted every flower on this road! Admire them, or battle me!"], ["At least you didn't step on any."], ["The hedges make you walk past every single bed. I'm quite proud of that."]),
        ("FLORIAN", "Rich Boy", "Rich Boy", "Male", "Rich", [("Noctowl", 40), ("Lopunny", 40), ("Heliolisk", 41)], "OBJ_EVENT_GFX_RICH_BOY",
         ["Father bought me this garden. Kindly get out of it!"], ["Father will hear of this!"], ["Father says the garden is for everyone. How awful."]),
        ("BLOOM", "Beauty", "Beauty", "Female", "Female", [("Heatmor", 40), ("Rapidash", 40), ("Beartic", 41)], "OBJ_EVENT_GFX_BEAUTY",
         ["The blossoms never fall here. Neither do I!"], ["Down I go…"], ["Pink trees, pink POKéMON. I live my dream."]),
        ("CLIPPER", "Gentleman", "Gentleman", "Male", "Rich", [("Persian", 40), ("Purugly", 40), ("Raichu", 41)], "OBJ_EVENT_GFX_GENTLEMAN",
         ["I trim these hedges with a ruler. Do you battle as neatly?"], ["Neatly done."], ["LUMEN CITY's shops are worth the walk. Try the ones outdoors."]),
    ],
    209: [
        ("FROST", "Camper", "Camper", "Male", "Male", [("Cetoddle", 45), ("Pinsir", 45), ("Shuckle", 46)], C,
         ["My tent froze shut! Battling keeps me warm!"], ["Brrr…"], ["My sleeping bag is a CETODDLE. Don't tell the others."]),
        ("ALPINE", "Hiker", "Hiker", "Male", "Hiker", [("Mudsdale", 45), ("Excadrill", 45), ("Aerodactyl", 46)], "OBJ_EVENT_GFX_HIKER",
         ["Snow up top, snow below, and me in the middle!"], ["Avalanche!"], ["Seven flights of stairs from the beach. I counted. Twice."]),
        ("GALE", "Bird Keeper", "Bird Keeper", "Male", "Cool", [("Swellow", 45), ("Ninjask", 45), ("Yanmega", 46)], "OBJ_EVENT_GFX_MAN_5",
         ["The higher you go, the harder they fly!"], ["Crash landing!"], ["On a clear day you can see SUMMIT ISLE from up here."]),
        ("SNOWDROP", "Picnicker", "Picnicker", "Female", "Female", [("Eelektrik", 45), ("Kilowattrel", 45), ("Pyroar", 46)], "OBJ_EVENT_GFX_PICNICKER",
         ["A snowball fight or a POKéMON battle! You pick! I picked battle!"], ["Should've picked snowballs."], ["SKYREACH TOWN has hot cocoa. Go, go, go!"]),
    ],
    210: [
        ("VALOR", "Cooltrainer", "Cooltrainer M", "Male", "Cool", [("Dragalge", 47), ("Overqwil", 47), ("Avalugg", 47), ("Gardevoir", 48)], "OBJ_EVENT_GFX_COOLTRAINER_M",
         ["Gold leaves, gold road. Only one of us gets the gold!"], ["Silver suits me."], ["The rocky hill up there is older than the LEAGUE."]),
        ("LIBERTY", "Cooltrainer", "Cooltrainer F", "Female", "Cool", [("Parasect", 47), ("Hatterene", 47), ("Cryogonal", 47), ("Porygon2", 48)], "OBJ_EVENT_GFX_COOLTRAINER_F",
         ["I've watched a hundred challengers climb these stairs!"], ["A hundred and one."], ["The ones who win all look like you. Tired, and still walking."]),
        ("HONOR", "Dragon Tamer", "Dragon Tamer", "Male", "Intense", [("Arctibax", 47), ("Appletun", 47), ("Dragalge", 47), ("Flygon", 48)], "OBJ_EVENT_GFX_MAN_5",
         ["Last road, last test! My dragons decide who passes!"], ["Pass, champion-to-be."], ["The light of the LEAGUE is just around the bend."]),
    ],
}

ITEMS = {203: "EXP_CANDY_S", 204: "PP_UP", 205: "PEARL", 206: "HARD_STONE", 207: "MAX_ETHER", 208: "MAX_REVIVE", 209: "PP_UP", 210: "PP_MAX"}


def flags():
    return ["FLAG_ITEM_ROUTE_%d_%s" % i for i in ITEMS.items()]


def trainers():
    return [("LUMARA_" + t[0], t[0]) + t[1:6] + (False, {}) for ts in TRAINERS.values() for t in ts]


def on_route(n):
    """In the shape of route_trainers: look, key, before, beaten, after."""
    return [(t[6], t[0], t[7], t[8], t[9]) for t in TRAINERS.get(n, [])]
