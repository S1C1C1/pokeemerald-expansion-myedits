"""Side stories on the islands, and the epilogue at the Duskmoor lighthouse. Used by lumara_gen.py.

  Mossgrove   a girl's SKITTY wandered off; it sits on Route 203
  Driftwood   a letter in a bottle on Route 205, for the woman who collects bottles, from ANSEL in Stonehaven
  Duskmoor    three lost PHANTUMP on Route 207
  Lumen       a tired TADBULB waits for berries from Mossgrove
  Route 207   once the player is CHAMPION, SELWYN relights the lighthouse; VESPER and CORVIN offer rematches

New objects are added after a map's older ones, because saves remember objects by their position.
FLAG_TEMP_5 to FLAG_TEMP_7 hide whoever isn't there yet.
"""
FLAGS = ["FLAG_DUSKMOOR_LAMP_LIT", "FLAG_RECEIVED_LAMP_GIFT",
         "FLAG_SKITTY_ASKED", "FLAG_SKITTY_FOUND", "FLAG_RECEIVED_SKITTY_THANKS",
         "FLAG_FOUND_LETTER_BOTTLE", "FLAG_LETTER_READ", "FLAG_RECEIVED_LETTER_THANKS",
         "FLAG_PHANTUMP_ASKED", "FLAG_PHANTUMP_HOME_1", "FLAG_PHANTUMP_HOME_2", "FLAG_PHANTUMP_HOME_3", "FLAG_RECEIVED_PHANTUMP_THANKS",
         "FLAG_TADBULB_ASKED", "FLAG_GOT_BERRY_CRATE", "FLAG_RECEIVED_TADBULB_THANKS"]

RETIRED = dict(iv=24)
TRAINERS = [    # Team Gloam is gone, so they no longer carry its class
    ("VESPER_3", "VESPER", "Cooltrainer", "Gloam Admin F", "Female", "Magma",
     [("Crobat", 48), ("Liepard", 48), ("Mightyena", 49), ("Mismagius", 51)], True, RETIRED),
    ("CORVIN_2", "CORVIN", "Cooltrainer", "Gloam Admin M", "Male", "Magma",
     [("Muk", 46), ("Sableye", 46), ("Houndoom", 48), ("Malamar", 49)], True, RETIRED),
]
DOWN, LEFT, RIGHT, LOOK = "MOVEMENT_TYPE_FACE_DOWN", "MOVEMENT_TYPE_FACE_LEFT", "MOVEMENT_TYPE_FACE_RIGHT", "MOVEMENT_TYPE_LOOK_AROUND"


def trainers():
    return [("LUMARA_" + t[0],) + t[1:] for t in TRAINERS]


def stamp(n, m):
    if n == 207:
        x, y = m.spots["lighthouse"]     # the tile its door stands on
        m.stamp("lighthouse_base", x - 1, y - 1)


def box(text):
    return "msgbox %s, MSGBOX_DEFAULT" % text


def thanks(item, flag):
    """Gives a reward once; a full bag leaves it for later."""
    return ["closemessage", "giveitem ITEM_" + item, "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull", "setflag " + flag]


def show_if(s, name, tag, flag, temp):
    """Transition lines: whoever hides behind `temp` is only there once `flag` is set."""
    s.code("EventScript_Show" + tag, "clearflag " + temp, "return")
    return ["setflag " + temp, "call_if_set %s, %s_EventScript_Show%s" % (flag, name, tag)]


def route(n, name, s, sp, objects, transition):
    from build_maps import obj
    E = name + "_EventScript_"
    if n == 203:
        s.code("EventScript_ShowSkitty", "goto_if_set FLAG_SKITTY_FOUND, %sNoSkitty" % E, "clearflag FLAG_TEMP_5", "return")
        s.code("EventScript_NoSkitty", "return")
        transition += ["setflag FLAG_TEMP_5", "call_if_set FLAG_SKITTY_ASKED, %sShowSkitty" % E]
        a = s.say("SkittyFound", ["SKITTY is chasing its own tail. It hasn't noticed how far from home it is.",
                                  "You tell it that someone in MOSSGROVE TOWN is waiting."])
        b = s.say("SkittyLeaves", ["SKITTY's ears went up. It ran off toward the town!"])
        s.code("EventScript_Skitty", "lock", "faceplayer", "playmoncry SPECIES_SKITTY, CRY_MODE_NORMAL", box(a), "closemessage", "waitmoncry",
               "applymovement LOCALID_ROUTE203_SKITTY, Common_Movement_ExclamationMark", "waitmovement 0", "delay 20", box(b), "closemessage",
               "fadescreen FADE_TO_BLACK", "setflag FLAG_SKITTY_FOUND", "removeobject LOCALID_ROUTE203_SKITTY", "playse SE_EXIT", "delay 20",
               "fadescreen FADE_FROM_BLACK", "release", "end")
        objects.append(obj("OBJ_EVENT_GFX_SPECIES(SKITTY)", *sp["skitty"], E + "Skitty", LOOK, local_id="LOCALID_ROUTE203_SKITTY", flag="FLAG_TEMP_5"))
    if n == 205:
        a = s.say("Bottle", ["A glass bottle has washed ashore. There's a letter inside!",
                             "“To the girl in DRIFTWOOD who collects bottles.”",
                             "The ink is very old."])
        got = s.say("GotBottle", ["{PLAYER} picked up the bottle with the letter."])
        s.code("EventScript_Bottle", "lock", box(a), "closemessage", "setflag FLAG_FOUND_LETTER_BOTTLE", "removeobject VAR_LAST_TALKED",
               "playfanfare MUS_OBTAIN_ITEM", "message " + got, "waitmessage", "waitfanfare", "closemessage", "release", "end")
        objects.append(obj("OBJ_EVENT_GFX_LETTER_BOTTLE", *sp["bottle"], E + "Bottle", DOWN, flag="FLAG_FOUND_LETTER_BOTTLE"))
    if n == 207:
        phantump(name, s, sp["phantump"], objects)
        lighthouse(name, s, sp["lighthouse"], objects, transition)


def phantump(name, s, places, objects):
    from build_maps import obj
    E = name + "_EventScript_"
    lost = s.say("PhantumpLost", ["PHANTUMP is sniffling. It looks lost."])
    more = s.say("PhantumpHome", ["You point PHANTUMP toward the lanterns of DUSKMOOR TOWN.", "It wiped its eyes and floated away!"])
    last = s.say("PhantumpAll", ["That was the last one. All three are on their way home!"])
    s.code("EventScript_PhantumpLost", box(lost), "release", "end")
    for i, (x, y) in enumerate(places, 1):
        s.code("EventScript_Phantump%d" % i, "lock", "faceplayer", "playmoncry SPECIES_PHANTUMP, CRY_MODE_NORMAL", "waitmoncry",
               "goto_if_unset FLAG_PHANTUMP_ASKED, %sPhantumpLost" % E, box(more), "closemessage", "setflag FLAG_PHANTUMP_HOME_%d" % i,
               "playse SE_M_MOONLIGHT", "removeobject VAR_LAST_TALKED", "goto %sPhantumpCount" % E)
        objects.append(obj("OBJ_EVENT_GFX_SPECIES(PHANTUMP)", x, y, E + "Phantump%d" % i, LOOK, flag="FLAG_PHANTUMP_HOME_%d" % i))
    s.code("EventScript_PhantumpCount", *["goto_if_unset FLAG_PHANTUMP_HOME_%d, %sPhantumpMore" % (i, E) for i in (1, 2, 3)],
           box(last), "release", "end")
    s.code("EventScript_PhantumpMore", "release", "end")


def lighthouse(name, s, place, objects, transition):
    from build_maps import obj
    from gloam import CORVIN_GFX, LEADER_GFX, VESPER_GFX
    E = name + "_EventScript_"
    x, y = place
    transition += show_if(s, name, "Keepers", "FLAG_LUMARA_CHAMPION", "FLAG_TEMP_5") + ["clearflag FLAG_TEMP_6"]
    transition += show_if(s, name, "LitLamp", "FLAG_DUSKMOOR_LAMP_LIT", "FLAG_TEMP_7") + ["call_if_set FLAG_DUSKMOOR_LAMP_LIT, %sHideDarkLamp" % E]
    s.code("EventScript_HideDarkLamp", "setflag FLAG_TEMP_6", "return")
    dark = s.npc("LighthouseDark", ["DUSKMOOR LIGHTHOUSE.", "The lamp is dark. A note on the door says “Gone. Nobody needed it.”"])
    lit = s.npc("LighthouseLit", ["DUSKMOOR LIGHTHOUSE.", "The lamp turns slowly. You can hear someone humming upstairs."])

    a = s.say("SelwynIntro", ["SELWYN: {PLAYER}! The new CHAMPION. Even out here we heard the cheering.",
                              "I've cleaned the glass, trimmed the wick and oiled the hinges. The lamp has been ready for days.",
                              "I kept finding reasons to wait. I think I wanted you to be here."])
    v = s.say("VesperCounts", ["VESPER: He polished the lens nine times. I counted."])
    c = s.say("CorvinCounts", ["CORVIN: Eleven. You slept through two."])
    g = s.say("SelwynReady", ["SELWYN: Hmph. All right, then. One small light."])
    h = s.say("Horn", ["Far out on the dark water, a ship's horn answered."])
    f = s.say("SelwynSeen", ["SELWYN: …Somebody saw it.",
                             "Forty years I thought a light was only worth something while it was needed.",
                             "But nobody needed yours either, {PLAYER}, and you shared it with LUMBRAL anyway."])
    gift = s.say("SelwynGift", ["SELWYN: Take this. It's the dust I swept off the old lens. It still catches the light."])
    after = s.say("SelwynAfter", ["SELWYN: Ships go by every night now. Some of them don't even need to. They just like to say hello."])
    s.code("EventScript_Selwyn", "lock", "faceplayer", "goto_if_set FLAG_DUSKMOOR_LAMP_LIT, %sSelwynLit" % E, box(a), box(v), box(c), box(g),
           "closemessage", "applymovement LOCALID_ROUTE207_SELWYN, Common_Movement_FaceUp", "waitmovement 0", "fadescreen FADE_TO_BLACK",
           "setflag FLAG_DUSKMOOR_LAMP_LIT", "delay 30", "playse SE_SWITCH", "removeobject LOCALID_ROUTE207_LAMP_DARK", "clearflag FLAG_TEMP_7",
           "addobject LOCALID_ROUTE207_LAMP_LIT", "delay 30", "fadescreen FADE_FROM_BLACK", "delay 60", "playse SE_SHIP", "delay 40", box(h),
           "closemessage", "delay 20", "faceplayer", box(f), "goto %sLampGift" % E)
    s.code("EventScript_LampGift", box(gift), *thanks("BRIGHT_POWDER", "FLAG_RECEIVED_LAMP_GIFT"), "goto %sSelwynAfter" % E)
    s.code("EventScript_SelwynLit", "goto_if_unset FLAG_RECEIVED_LAMP_GIFT, %sLampGift" % E, "goto %sSelwynAfter" % E)
    s.code("EventScript_SelwynAfter", box(after), "release", "end")

    people = [("Vesper", "VESPER_3",
               ["VESPER: When TEAM GLOAM ended, I had nowhere to go. He said the lighthouse had a spare room.",
                "It has a very big window. I pretended to hate that."],
               ["VESPER: I sleep with the curtains open now. Don't tell anyone.", "I still dream about beating you, though, little light."],
               ["VESPER: Still so bright. I don't mind it anymore."],
               ["VESPER: Come back any night. I'll leave the lamp on."]),
              ("Corvin", "CORVIN_2",
               ["CORVIN: I built a new machine. It listens to ships instead of minds.", "ORIN came to see it. He said he knew he would."],
               ["CORVIN: Shh. I'm listening to the sea. It's louder than any mind, and much calmer.",
                "You, on the other hand, sound like a battle."],
               ["CORVIN: Loud and clear."],
               ["CORVIN: The signal is always open. Come back whenever you like."])]
    for who, trainer, before, ask, defeat, post in people:
        tb, ta = s.say(who + "Before", before), s.say(who + "Ask", ask + ["Battle %s?" % who.upper()])
        td, tp = s.say(who + "RematchDefeat", defeat), s.say(who + "Post", post)
        s.code("EventScript_" + who, "lock", "faceplayer", "goto_if_unset FLAG_DUSKMOOR_LAMP_LIT, %s%sBefore" % (E, who),
               "msgbox %s, MSGBOX_YESNO" % ta, "goto_if_eq VAR_RESULT, NO, %s%sPost" % (E, who), "closemessage",
               "playbgm MUS_ENCOUNTER_MAGMA, FALSE", "trainerbattle_no_intro TRAINER_LUMARA_%s, %s" % (trainer, td), "fadedefaultbgm",
               "goto %s%sPost" % (E, who))
        s.code("EventScript_%sBefore" % who, box(tb), "release", "end")
        s.code("EventScript_%sPost" % who, box(tp), "release", "end")
    objects += [obj("OBJ_EVENT_GFX_LIGHTHOUSE_DARK", x, y, dark, DOWN, local_id="LOCALID_ROUTE207_LAMP_DARK", flag="FLAG_TEMP_6"),
                obj("OBJ_EVENT_GFX_LIGHTHOUSE_LIT", x, y, lit, DOWN, local_id="LOCALID_ROUTE207_LAMP_LIT", flag="FLAG_TEMP_7"),
                obj(LEADER_GFX, x, y + 1, E + "Selwyn", DOWN, local_id="LOCALID_ROUTE207_SELWYN", flag="FLAG_TEMP_5"),
                obj(VESPER_GFX, x - 2, y + 1, E + "Vesper", DOWN, flag="FLAG_TEMP_5"),
                obj(CORVIN_GFX, x + 2, y + 1, E + "Corvin", DOWN, flag="FLAG_TEMP_5")]


def asker(s, name, who, asked, found, done, ask, wait, back, item, after, extra=()):
    """Somebody with a problem: asks once, waits, then gives a reward. `found` lists the flags that solve it."""
    E = name + "_EventScript_"
    t = [s.say(who + k, v) for k, v in (("Ask", ask), ("Wait", wait), ("Back", back), ("After", after))]
    s.code("EventScript_" + who, "lock", "faceplayer", "goto_if_set %s, %s%sAfter" % (done, E, who),
           *["goto_if_unset %s, %s%sWaiting" % (f, E, who) for f in found], *extra, box(t[2]), *thanks(item, done), "goto %s%sAfter" % (E, who))
    s.code("EventScript_%sWaiting" % who, "goto_if_set %s, %s%sStill" % (asked, E, who), box(t[0]), "setflag " + asked, "release", "end")
    s.code("EventScript_%sStill" % who, box(t[1]), "release", "end")
    s.code("EventScript_%sAfter" % who, box(t[3]), "release", "end")
    return E + who


def pet(s, name, species, lines):
    label = species.capitalize()
    t = s.say(label, lines)
    s.code("EventScript_" + label, "lock", "faceplayer", "playmoncry SPECIES_%s, CRY_MODE_NORMAL" % species, box(t), "waitmoncry", "release", "end")
    return "%s_EventScript_%s" % (name, label)


def town(n, name, s, sp, objects):
    """Adds the people with a story to a town. Returns transition lines."""
    from build_maps import obj
    E = name + "_EventScript_"
    if n == 2:
        girl = asker(s, name, "SkittyGirl", "FLAG_SKITTY_ASKED", ["FLAG_SKITTY_FOUND"], "FLAG_RECEIVED_SKITTY_THANKS",
                     ["My SKITTY followed a leaf out of town, and she never came back!",
                      "She likes quiet grass, far away from the beach. Could you look for her on ROUTE 203?"],
                     ["SKITTY likes quiet grass, far away from the beach. She must be somewhere on ROUTE 203."],
                     ["She came running home all by herself! Well, no. You found her, didn't you?", "This was her bell. She's too fast for it now."],
                     "SOOTHE_BELL", ["We only chase leaves inside the town now."])
        objects += [obj("OBJ_EVENT_GFX_GIRL_1", *sp["quest"][0], girl, DOWN),
                    obj("OBJ_EVENT_GFX_SPECIES(SKITTY)", *sp["quest"][1], pet(s, name, "SKITTY", ["SKITTY pounced on your shoelaces!"]), LOOK, flag="FLAG_TEMP_5")]
        return show_if(s, name, "Skitty", "FLAG_SKITTY_FOUND", "FLAG_TEMP_5")
    if n == 5:
        a = s.say("AnselBefore", ["I'm ANSEL. I threw a letter into the sea once. I was ten years old.", "Sixty years ago! I suppose the fish read it."])
        b = s.say("AnselReply", ["For me? From DRIFTWOOD?",
                                 "“The letter came. It took the long way around. I still collect bottles, and I have room on the shelf for a friend.”",
                                 "She kept looking for bottles… all this time?"])
        c = s.say("AnselGift", ["Take this. I carried it sixty years in case she ever wrote back.", "Now, when's the next ferry?"])
        s.code("EventScript_Ansel", "lock", "faceplayer", "goto_if_set FLAG_LETTER_READ, %sAnselReply" % E, box(a), "release", "end")
        s.code("EventScript_AnselReply", box(b), box(c), *thanks("SHELL_BELL", "FLAG_RECEIVED_LETTER_THANKS"), "closemessage", "fadescreen FADE_TO_BLACK",
               "removeobject LOCALID_STONEHAVEN_ANSEL", "playse SE_EXIT", "delay 20", "fadescreen FADE_FROM_BLACK", "release", "end")
        objects.append(obj("OBJ_EVENT_GFX_OLD_MAN", *sp["quest"][0], E + "Ansel", DOWN, local_id="LOCALID_STONEHAVEN_ANSEL", flag="FLAG_RECEIVED_LETTER_THANKS"))
    if n == 6:
        who = asker(s, name, "GhostSitter", "FLAG_PHANTUMP_ASKED", ["FLAG_PHANTUMP_HOME_%d" % i for i in (1, 2, 3)], "FLAG_RECEIVED_PHANTUMP_THANKS",
                    ["Every evening I count the little PHANTUMP that sleep in our trees. Tonight, three are missing!",
                     "They used to find their way by the lighthouse. Without it they wander off along ROUTE 207.",
                     "If you see them, point them toward our lanterns, will you?"],
                    ["The lost PHANTUMP are still out on ROUTE 207. Look away from the road. They hide when they're scared."],
                    ["Three little lights in the trees. All home!", "They left this on my doorstep. I believe it's meant for you."],
                    "LEFTOVERS", ["Listen… They're humming. They only do that when they're happy."])
        objects += [obj("OBJ_EVENT_GFX_EXPERT_F", *sp["quest"][0], who, DOWN),
                    obj("OBJ_EVENT_GFX_SPECIES(PHANTUMP)", *sp["quest"][1], pet(s, name, "PHANTUMP", ["PHANTUMP hums a little tune."]), LOOK, flag="FLAG_TEMP_5")]
        s.code("EventScript_ShowPhantump", *["goto_if_unset FLAG_PHANTUMP_HOME_%d, %sNoPhantump" % (i, E) for i in (1, 2, 3)], "clearflag FLAG_TEMP_5", "return")
        s.code("EventScript_NoPhantump", "return")
        return ["setflag FLAG_TEMP_5", "call %sShowPhantump" % E]
    if n == 7:
        eats = s.say("TadbulbEats", ["You open the crate. TADBULB dives in headfirst!"])
        who = asker(s, name, "Engineer", "FLAG_TADBULB_ASKED", ["FLAG_GOT_BERRY_CRATE"], "FLAG_RECEIVED_TADBULB_THANKS",
                    ["Half the lights on this street are out, and it's all because of lunch!",
                     "TADBULB won't shine on an empty stomach, and the berries from MOSSGROVE TOWN never came.",
                     "There's a woman with a garden there. Could you ask her what happened?"],
                    ["Any news from the garden in MOSSGROVE TOWN? TADBULB is chewing on my toolbox."],
                    ["Look at that! Bright as noon! The street is saved.", "One of my best bulbs. You've earned it."],
                    "LIGHT_BALL", ["LUMEN CITY: a thousand lights, and every one of them wants a snack."],
                    extra=[box(eats), "closemessage", "playmoncry SPECIES_TADBULB, CRY_MODE_NORMAL", "fadescreen FADE_TO_WHITE", "waitmoncry",
                           "fadescreen FADE_FROM_WHITE"])
        s.code("EventScript_TadbulbShines", "msgbox %s, MSGBOX_DEFAULT" % s.say("TadbulbShines", ["TADBULB is glowing from cheek to cheek!"]), "waitmoncry", "release", "end")
        t = s.say("Tadbulb", ["TADBULB's belly rumbled. Its light flickered and went out."])
        s.code("EventScript_Tadbulb", "lock", "faceplayer", "playmoncry SPECIES_TADBULB, CRY_MODE_NORMAL",
               "goto_if_set FLAG_RECEIVED_TADBULB_THANKS, %sTadbulbShines" % E, box(t), "waitmoncry", "release", "end")
        objects += [obj("OBJ_EVENT_GFX_MAN_3", *sp["quest"][0], who, DOWN), obj("OBJ_EVENT_GFX_SPECIES(TADBULB)", *sp["quest"][1], E + "Tadbulb", DOWN)]
    return []


def house(n, name, s, objects):
    """Gives a house's host more to say. Returns the lines that run before the usual goodbye."""
    from build_maps import obj
    E = name + "_EventScript_"
    if n == 2:
        a = s.say("Crate", ["Berries for LUMEN CITY? Oh no! The crate is still by the door!", "Would you take it to that poor TADBULB for me?"])
        b = s.say("GotCrate", ["{PLAYER} received a crate of berries!"])
        s.code("EventScript_CheckCrate", "goto_if_set FLAG_GOT_BERRY_CRATE, %sNoCrate" % E, box(a), "setflag FLAG_GOT_BERRY_CRATE",
               "playfanfare MUS_OBTAIN_ITEM", "message " + b, "waitmessage", "waitfanfare", "release", "end")
        s.code("EventScript_NoCrate", "return")
        return ["call_if_set FLAG_TADBULB_ASKED, %sCheckCrate" % E]
    if n == 4:
        a = s.say("ReadLetter", ["A bottle… with a letter? After sixty years?",
                                 "“My name is ANSEL. I'm ten and I live in STONEHAVEN. They say you collect bottles, so here's one more. Will you be my friend?”",
                                 "Oh, my. I was nine. He must think I never answered!",
                                 "Would you take him my reply? My old legs don't like ferries."])
        b = s.say("GotReply", ["{PLAYER} received a letter for ANSEL!"])
        c = s.say("WaitReply", ["ANSEL lives in STONEHAVEN TOWN. I do hope he's still there."])
        d = s.say("Together", ["Sixty years of bottles, and the last one was the best."])
        s.code("EventScript_CheckLetter", "goto_if_set FLAG_RECEIVED_LETTER_THANKS, %sTogether" % E, "goto_if_set FLAG_LETTER_READ, %sWaitReply" % E,
               box(a), "setflag FLAG_LETTER_READ", "playfanfare MUS_OBTAIN_ITEM", "message " + b, "waitmessage", "waitfanfare", "release", "end")
        s.code("EventScript_Together", box(d), "release", "end")
        s.code("EventScript_WaitReply", box(c), "release", "end")
        s.on("ON_TRANSITION", "OnTransition", *show_if(s, name, "Ansel", "FLAG_RECEIVED_LETTER_THANKS", "FLAG_TEMP_5"), "end")
        ansel = s.npc("Ansel", ["She's teaching me to tell the bottles apart. This one's green!", "I should have taken that ferry sixty years ago."])
        objects.append(obj("OBJ_EVENT_GFX_OLD_MAN", 6, 4, ansel, DOWN, flag="FLAG_TEMP_5"))
        return ["call_if_set FLAG_FOUND_LETTER_BOTTLE, %sCheckLetter" % E]
    return []
