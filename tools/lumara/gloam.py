"""Team Gloam and Lumbral: the story that runs through Lumara. Used by lumara_gen.py.

  Route 204   a grunt looks for the light-eater's resting place
  Route 207   admin Vesper on the road to Duskmoor
  Route 208   the hideout under the old lamp store; Orin is held there, so Lumen Gym stays shut until it is cleared
  Summit Isle the shrine: Vesper, the leader Selwyn and Lumbral. The League stays shut until Lumbral is calm
              After the League the relit shrine also draws Necrozma there, as an extra battle

Scenes are remembered through the trainers' own defeat flags. In every map VAR_TEMP_2 arms the scene's
triggers and FLAG_TEMP_2 hides Team Gloam once it is over.
"""
FLAGS = ["FLAG_LUMBRAL_CALMED", "FLAG_RECEIVED_LUMBRAL_GIFT", "FLAG_ITEM_GLOAM_HIDEOUT_RARE_CANDY",
         "FLAG_ITEM_LUMARA_SHRINE_MAX_REVIVE", "FLAG_CAUGHT_LUMARA_NECROZMA", "FLAG_CAUGHT_LUMBRAL"]

GRUNT_M = ("GRUNT", "Team Gloam", "Gloam Grunt M", "Male", "Magma")
GRUNT_F = ("GRUNT", "Team Gloam", "Gloam Grunt F", "Female", "Magma")
VESPER = ("VESPER", "Gloam Admin", "Gloam Admin F", "Female", "Magma")
CORVIN = ("CORVIN", "Gloam Admin", "Gloam Admin M", "Male", "Magma")
SELWYN = ("SELWYN", "Gloam Leader", "Gloam Leader", "Male", "Magma")
STRONG = dict(iv=12)
TRAINERS = [
    ("GLOAM_GRUNT_1",) + GRUNT_M + ([("Zubat", 18), ("Poochyena", 19)], False, {}),
    ("GLOAM_GRUNT_2",) + GRUNT_F + ([("Shuppet", 31), ("Golbat", 31)], False, {}),
    ("VESPER_1",) + VESPER + ([("Golbat", 33), ("Misdreavus", 33), ("Mightyena", 35)], True, STRONG),
    ("GLOAM_GRUNT_3",) + GRUNT_M + ([("Grimer", 36), ("Duskull", 36)], False, {}),
    ("GLOAM_GRUNT_4",) + GRUNT_F + ([("Murkrow", 37), ("Houndour", 37)], False, {}),
    ("CORVIN",) + CORVIN + ([("Muk", 39), ("Sableye", 39), ("Houndoom", 41)], True, STRONG),
    ("GLOAM_GRUNT_5",) + GRUNT_F + ([("Golbat", 46), ("Mightyena", 46)], False, {}),
    ("GLOAM_GRUNT_6",) + GRUNT_M + ([("Haunter", 47), ("Murkrow", 47)], False, {}),
    ("VESPER_2",) + VESPER + ([("Crobat", 48), ("Liepard", 48), ("Mismagius", 50)], True, STRONG),
    ("SELWYN",) + SELWYN + ([("Crobat", 50), ("Honchkrow", 50), ("Dusclops", 51), ("Absol", 51), ("Chandelure", 52)], True, STRONG),
]
LUMBRAL_LEVEL = 50
NECROZMA_LEVEL = 60
LEADER_GFX, M_GFX, F_GFX = "OBJ_EVENT_GFX_GLOAM_LEADER", "OBJ_EVENT_GFX_GLOAM_MEMBER_M", "OBJ_EVENT_GFX_GLOAM_MEMBER_F"
CORVIN_GFX, VESPER_GFX = "OBJ_EVENT_GFX_GLOAM_ADMIN_M", "OBJ_EVENT_GFX_GLOAM_ADMIN_F"

# Places on generated routes: stamp name, corner
BUILDINGS = {208: ("small_house", 10, 27), 210: ("cave_mound", 18, 19)}


def trainers():
    return [("LUMARA_" + t[0],) + t[1:] for t in TRAINERS]


def stamp(n, m):
    if n in BUILDINGS:
        m.spots["gloam"] = m.stamp(*BUILDINGS[n])


def once(s, name, trainer):
    """Transition lines that arm the scene until its last trainer is beaten."""
    s.code("EventScript_HideGloam", "setvar VAR_TEMP_2, 0", "setflag FLAG_TEMP_2", "return")
    return ["setvar VAR_TEMP_2, 1", "checktrainerflag TRAINER_LUMARA_" + trainer,
            "call_if TRUE, %s_EventScript_HideGloam" % name]


def route(n, name, s, sp, objects, coords, transition):
    """Adds the story's parts to a generated route. Returns extra warps as (x, y, map)."""
    from build_maps import obj, trigger
    LEFT, DOWN = "MOVEMENT_TYPE_FACE_LEFT", "MOVEMENT_TYPE_FACE_DOWN"
    if n in (204, 207):
        kx, ky = sp["kai"]
        ids = ["LOCALID_ROUTE%d_GLOAM_%d" % (n, i) for i in (1, 2)][:1 if n == 204 else 2]
        for i, lid in enumerate(ids):
            objects.append(obj(M_GFX if n == 204 else (F_GFX, VESPER_GFX)[i], kx + i, ky, "%s_EventScript_Gloam" % name, DOWN,
                               local_id=lid, flag="FLAG_TEMP_2"))
        coords += [trigger(x, ky + 1, "VAR_TEMP_2", 1, "%s_EventScript_Gloam" % name) for x in (kx, kx + 1)]
        transition += once(s, name, "GLOAM_GRUNT_1" if n == 204 else "VESPER_1")
        leave = []
        for lid in ids:
            leave.append("applymovement %s, %s_Movement_GloamLeave" % (lid, name))
        leave += ["waitmovement 0"] + ["removeobject " + lid for lid in ids]
        start = ["lockall", "playbgm MUS_ENCOUNTER_MAGMA, FALSE", "applymovement %s, Common_Movement_ExclamationMark" % ids[0],
                 "waitmovement 0", "applymovement %s, Common_Movement_Delay48" % ids[0], "waitmovement 0"]
        if n == 204:
            a = s.say("GloamIntro", ["Hold it! This road is closed by order of TEAM GLOAM!",
                                     "You haven't heard of us? Good. We like the dark.",
                                     "We're looking for the place where the light-eater sleeps.",
                                     "And we don't like witnesses!"])
            b = s.say("GloamDefeat", ["Lights out for me…"])
            c = s.say("GloamAfter", ["Fine! It isn't on this island anyway. Just a hot rock.",
                                     "Enjoy the sunshine while you can. LUMARA won't have it for long!"])
            fight = ["msgbox %s, MSGBOX_DEFAULT" % a, "trainerbattle_no_intro TRAINER_LUMARA_GLOAM_GRUNT_1, %s" % b]
        else:
            a = s.say("GloamIntro", ["GRUNT: ADMIN VESPER! It's that trainer from EMBERFALL!",
                                     "VESPER: The one who sends my people home crying? How sweet.",
                                     "GRUNT: Let me handle this!"])
            b = s.say("GloamDefeat", ["Not again!"])
            a2 = s.say("VesperIntro", ["VESPER: Tsk. Must I do everything myself?",
                                       "I'm VESPER, ADMIN of TEAM GLOAM.",
                                       "Long ago, a great eel rose from the sea around these islands. It swallowed a falling star, and then it wanted more.",
                                       "LUMBRAL. We're going to wake it up. Now step aside!"])
            b2 = s.say("VesperDefeat", ["VESPER: You shine far too brightly."])
            c = s.say("GloamAfter", ["VESPER: No matter. We already know who can find it for us.",
                                     "A certain mind reader in LUMEN CITY. He'll see where LUMBRAL sleeps.",
                                     "Good night, little light."])
            fight = ["msgbox %s, MSGBOX_DEFAULT" % a, "trainerbattle_no_intro TRAINER_LUMARA_GLOAM_GRUNT_2, %s" % b,
                     "msgbox %s, MSGBOX_DEFAULT" % a2, "trainerbattle_no_intro TRAINER_LUMARA_VESPER_1, %s" % b2]
        s.code("EventScript_Gloam", *start, *fight, "msgbox %s, MSGBOX_DEFAULT" % c, "closemessage", *leave,
               "setvar VAR_TEMP_2, 0", "fadedefaultbgm", "releaseall", "end")
        s.parts.append("%s_Movement_GloamLeave:\n%s\tstep_end\n" % (name, "\twalk_up\n" * 4))
        return []
    if n == 208:
        return [sp["gloam"] + ("MAP_GLOAM_HIDEOUT",)]
    if n == 210:
        x, y = sp["league"]
        s.code("EventScript_HideGloam", "setflag FLAG_TEMP_2", "return")
        s.code("EventScript_Dark", "goto_if_set FLAG_LUMARA_CHAMPION, %s_EventScript_HideGloam" % name,
               "setweather WEATHER_SHADE", "return")
        transition += ["call_if_set FLAG_LUMBRAL_CALMED, %s_EventScript_HideGloam" % name,
                       "call_if_unset FLAG_LUMBRAL_CALMED, %s_EventScript_Dark" % name]
        guard = s.npc("LeagueGuard", ["Every light on SUMMIT ISLE just went out! Even the doors of the LEAGUE won't open.",
                                      "People in tall pointed hats went into the old shrine, the rocky hill south of here.",
                                      "Prof. MAREN went after them. Could you help?"])
        objects.append(obj("OBJ_EVENT_GFX_MAN_3", x, y + 1, guard, DOWN, flag="FLAG_TEMP_2"))
        return [sp["gloam"] + ("MAP_LUMARA_SHRINE",)]
    return []


def town(n, name, s, doors, objects):
    """Lumen City: Orin is gone, so somebody waits in front of the gym. Returns transition lines."""
    if n != 7:
        return []
    from build_maps import obj
    x, y = doors["gym"]
    s.code("EventScript_HideGloam", "setflag FLAG_TEMP_2", "return")
    who = s.npc("GymShut", ["The GYM is shut. LEADER ORIN is gone!",
                            "People in tall pointed hats took him away. TEAM GLOAM, they called themselves.",
                            "I saw them go into the old lamp store on ROUTE 208, just south of the city."])
    objects.append(obj("OBJ_EVENT_GFX_PSYCHIC_M", x, y + 1, who, "MOVEMENT_TYPE_FACE_DOWN", flag="FLAG_TEMP_2"))
    return ["checktrainerflag TRAINER_LUMARA_CORVIN", "call_if TRUE, %s_EventScript_HideGloam" % name,
            "call_if_set FLAG_LUMARA_BADGE07_GET, %s_EventScript_HideGloam" % name]


def maps(Script, fix_elevation):
    from build_maps import map_json, obj, trigger, warp
    D, U, L, R = ("MOVEMENT_TYPE_FACE_" + d for d in ("DOWN", "UP", "LEFT", "RIGHT"))
    kw = dict(show_name=False, cycling=False, weather="WEATHER_NONE")
    out = []

    def foe(gfx, x, y, script, facing, sight):
        return obj(gfx, x, y, script, facing, trainer_type="TRAINER_TYPE_NORMAL", sight=str(sight), flag="FLAG_TEMP_2")

    # ---- the hideout
    name, layout = "GloamHideout", "LAYOUT_MAGMA_HIDEOUT_3F_2R"
    E = name + "_EventScript_"
    s = Script(name)
    s.on("ON_TRANSITION", "OnTransition", *once(s, name, "CORVIN"), "end")
    g1 = s.trainer("GLOAM_GRUNT_3", ["Hey! How did you find the stairs?"], ["I should've locked the door…"],
                   ["The mind reader won't talk. He just says he knew we'd ask."])
    g2 = s.trainer("GLOAM_GRUNT_4", ["Nobody disturbs ADMIN CORVIN's experiment!"], ["Consider him disturbed."],
                   ["The dark is restful. You'd like it if you tried it."])
    a = s.say("CorvinIntro", ["CORVIN: Shh. I'm listening to a mind.",
                              "I'm CORVIN, ADMIN of TEAM GLOAM. This machine draws out what ORIN sees.",
                              "A shrine under SUMMIT ISLE… and something asleep in it.",
                              "You're noise. I'll turn you off."])
    b = s.say("CorvinDefeat", ["CORVIN: The signal… is lost."])
    c = s.say("CorvinAfter", ["CORVIN: It doesn't matter. I heard enough.",
                              "SELWYN is on his way to SUMMIT ISLE. Soon it will be quiet everywhere."])
    s.code("EventScript_Corvin", "lockall", "playbgm MUS_ENCOUNTER_MAGMA, FALSE", "applymovement LOCALID_GLOAM_CORVIN, Common_Movement_FacePlayer",
           "waitmovement 0", "msgbox %s, MSGBOX_DEFAULT" % a, "trainerbattle_no_intro TRAINER_LUMARA_CORVIN, %s" % b,
           "msgbox %s, MSGBOX_DEFAULT" % c, "closemessage", "fadescreen FADE_TO_BLACK", "setflag FLAG_TEMP_2",
           "removeobject LOCALID_GLOAM_CORVIN", "removeobject LOCALID_GLOAM_HIDEOUT_1", "removeobject LOCALID_GLOAM_HIDEOUT_2",
           "playse SE_EXIT", "delay 30", "fadescreen FADE_FROM_BLACK", "fadedefaultbgm", "goto %sOrinFree" % E)
    t1 = s.say("OrinHeld", ["ORIN: I knew you would come. I also knew you'd talk to me first.",
                            "CORVIN has to be beaten before I can leave this chair."])
    t2 = s.say("OrinFree", ["ORIN: Thank you. I saw this rescue. I didn't see you being so quick.",
                            "They want to wake LUMBRAL, the light-eater. In the old days our people shared their light with it, and it slept.",
                            "TEAM GLOAM's leader, SELWYN, kept the lighthouse of DUSKMOOR for forty years.",
                            "One night nobody needed it anymore. Now he wants every light in LUMARA to go out.",
                            "Get stronger. Come to my GYM. You will need all eight badges to reach SUMMIT ISLE."])
    s.code("EventScript_Orin", "lockall", "checktrainerflag TRAINER_LUMARA_CORVIN", "goto_if TRUE, %sOrinFree" % E,
           "msgbox %s, MSGBOX_DEFAULT" % t1, "releaseall", "end")
    s.code("EventScript_OrinFree", "msgbox %s, MSGBOX_DEFAULT" % t2, "closemessage", "fadescreen FADE_TO_BLACK", "setflag FLAG_TEMP_3",
           "removeobject LOCALID_GLOAM_ORIN", "playse SE_EXIT", "delay 30", "fadescreen FADE_FROM_BLACK", "releaseall", "end")
    s.map_scripts.sort()
    s.code("EventScript_ItemRareCandy", "finditem ITEM_RARE_CANDY", "end")
    s.write()
    orin = obj("OBJ_EVENT_GFX_PSYCHIC_M", 16, 5, E + "Orin", D, local_id="LOCALID_GLOAM_ORIN", flag="FLAG_TEMP_2")
    out.append((name, map_json(
        "MAP_GLOAM_HIDEOUT", name, layout, "MAPSEC_ROUTE_208", "MUS_AQUA_MAGMA_HIDEOUT", "MAP_TYPE_UNDERGROUND",
        objects=fix_elevation(layout, [
            obj(CORVIN_GFX, 13, 5, E + "Corvin", D, local_id="LOCALID_GLOAM_CORVIN", flag="FLAG_TEMP_2"), orin,
            dict(foe(M_GFX, 8, 9, g1, D, 3), local_id="LOCALID_GLOAM_HIDEOUT_1"),
            dict(foe(F_GFX, 18, 8, g2, D, 3), local_id="LOCALID_GLOAM_HIDEOUT_2"),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 3, 11, E + "ItemRareCandy", flag="FLAG_ITEM_GLOAM_HIDEOUT_RARE_CANDY")]),
        warps=[warp(12, 15, "MAP_ROUTE208", 0)], **kw)))

    # ---- the shrine
    name, layout = "LumaraShrine", "LAYOUT_CAVE_OF_ORIGIN_ENTRANCE"
    E = name + "_EventScript_"
    s = Script(name)
    s.code("EventScript_HideMaren", "setflag FLAG_TEMP_3", "return")
    s.on("ON_TRANSITION", "OnTransition", *once(s, name, "VESPER_2"),
         "call_if_set FLAG_LUMBRAL_CALMED, %sHideMaren" % E, "end")
    t = s.say("Maren", ["MAREN: {PLAYER}! Thank goodness you're here!",
                        "TEAM GLOAM went down there. The whole island went dark a moment later!",
                        "The old stories say LUMBRAL isn't evil. It's starving. It swallowed a star once, and nothing has filled it since.",
                        "Someone has to calm it down. Here, let me look after your POKéMON first."])
    t2 = s.say("MarenHealed", ["MAREN: There. All better. You can come back to me as often as you need.",
                               "And {PLAYER}? If it trusts you, it may even come with you. Bring plenty of POKé BALLS."])
    s.code("EventScript_Maren", "lock", "faceplayer", "msgbox %s, MSGBOX_DEFAULT" % t, "closemessage", "fadescreen FADE_TO_BLACK",
           "special HealPlayerParty", "playfanfare MUS_HEAL", "waitfanfare", "fadescreen FADE_FROM_BLACK",
           "msgbox %s, MSGBOX_DEFAULT" % t2, "release", "end")
    g1 = s.trainer("GLOAM_GRUNT_5", ["Dark, isn't it? Get used to it!"], ["I can't see a way to win…"], ["I miss breakfast in the sun. Don't tell SELWYN."])
    g2 = s.trainer("GLOAM_GRUNT_6", ["Turn back! It's already waking up!"], ["You're not afraid at all!"], ["That thing down there… it's so hungry."])
    a = s.say("VesperIntro", ["VESPER: Little light. You followed us all the way here.",
                              "SELWYN is with LUMBRAL now. Do you feel it? The air is getting colder.",
                              "I will not let you spoil this!"])
    b = s.say("VesperDefeat", ["VESPER: So bright… it hurts."])
    c = s.say("VesperAfter", ["VESPER: Why are my hands shaking? This is what we wanted.",
                              "…Go. Go and see. Maybe you can still stop him."])
    s.code("EventScript_Vesper", "lockall", "playbgm MUS_ENCOUNTER_MAGMA, FALSE",
           "applymovement LOCALID_SHRINE_VESPER, Common_Movement_ExclamationMark", "waitmovement 0",
           "msgbox %s, MSGBOX_DEFAULT" % a, "trainerbattle_no_intro TRAINER_LUMARA_VESPER_2, %s" % b,
           "msgbox %s, MSGBOX_DEFAULT" % c, "closemessage", "fadescreen FADE_TO_BLACK", "setflag FLAG_TEMP_2", "setvar VAR_TEMP_2, 0",
           "removeobject LOCALID_SHRINE_VESPER", "removeobject LOCALID_SHRINE_GRUNT_1", "removeobject LOCALID_SHRINE_GRUNT_2",
           "delay 30", "fadescreen FADE_FROM_BLACK", "fadedefaultbgm", "releaseall", "end")
    s.code("EventScript_ItemMaxRevive", "finditem ITEM_MAX_REVIVE", "end")
    s.write()
    out.append((name, map_json(
        "MAP_LUMARA_SHRINE", name, layout, "MAPSEC_ROUTE_210", "MUS_CAVE_OF_ORIGIN", "MAP_TYPE_UNDERGROUND",
        objects=fix_elevation(layout, [
            obj("OBJ_EVENT_GFX_SCIENTIST_1", 7, 18, E + "Maren", R, local_id="LOCALID_SHRINE_MAREN", flag="FLAG_TEMP_3"),
            dict(foe(F_GFX, 7, 15, g1, R, 4), local_id="LOCALID_SHRINE_GRUNT_1"),
            dict(foe(M_GFX, 11, 12, g2, L, 4), local_id="LOCALID_SHRINE_GRUNT_2"),
            obj(VESPER_GFX, 9, 7, E + "Vesper", D, local_id="LOCALID_SHRINE_VESPER", flag="FLAG_TEMP_2"),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 11, 6, E + "ItemMaxRevive", flag="FLAG_ITEM_LUMARA_SHRINE_MAX_REVIVE")]),
        warps=[warp(9, 20, "MAP_ROUTE210", 1), warp(9, 5, "MAP_LUMARA_SHRINE_CHAMBER", 0)],
        coords=[trigger(x, 8, "VAR_TEMP_2", 1, E + "Vesper") for x in range(7, 12)], **kw)))

    # ---- Lumbral
    name, layout = "LumaraShrine_Chamber", "LAYOUT_SEALED_CHAMBER_INNER_ROOM"
    E = name + "_EventScript_"
    s = Script(name)
    s.code("EventScript_SelwynBeaten", "setvar VAR_TEMP_2, 0", "setobjectxyperm LOCALID_CHAMBER_SELWYN, 8, 10",
           "setobjectmovementtype LOCALID_CHAMBER_SELWYN, " + R, "return")
    s.code("EventScript_Calmed", "setvar VAR_TEMP_2, 0", "setflag FLAG_TEMP_2", "return")
    s.on("ON_TRANSITION", "OnTransition", "setvar VAR_TEMP_2, 1", "setflag FLAG_TEMP_4", "setflag FLAG_TEMP_5",
         "call_if_set FLAG_LUMARA_CHAMPION, %sShowNecrozma" % E, "call_if_set FLAG_CAUGHT_LUMBRAL, %sLeftGift" % E,
         "checktrainerflag TRAINER_LUMARA_SELWYN", "call_if TRUE, %sSelwynBeaten" % E,
         "call_if_set FLAG_LUMBRAL_CALMED, %sCalmed" % E, "end")
    a = s.say("SelwynIntro", ["SELWYN: Forty years I lit the lamp at DUSKMOOR. Forty years, every night.",
                              "Then the ships stopped looking for it. The islands had grown so bright that nobody saw it.",
                              "Nobody sees the stars anymore, either.",
                              "LUMBRAL will drink it all. And LUMARA will finally have a true night again.",
                              "I am SELWYN of TEAM GLOAM. Let me put out one last light!"])
    b = s.say("SelwynDefeat", ["SELWYN: The lamp… won't go out."])
    c = s.say("Wakes", ["SELWYN: It's too late. Look. It's awake!",
                        "…What is it doing? It's drinking the torches. The crystals. Even the warmth!",
                        "No. No! The stars, too? I never wanted that!",
                        "Please, trainer. I lit lamps to keep people safe. Don't let this be the last thing I do!"])
    s.code("EventScript_Selwyn", "lockall", "playbgm MUS_ENCOUNTER_MAGMA, FALSE", "msgbox %s, MSGBOX_DEFAULT" % a,
           "trainerbattle_no_intro TRAINER_LUMARA_SELWYN, %s" % b, "setvar VAR_TEMP_2, 0", "playse SE_THUNDERSTORM",
           "setvar VAR_0x8004, 0", "setvar VAR_0x8005, 3", "setvar VAR_0x8006, 8", "setvar VAR_0x8007, 5", "special ShakeCamera",
           "playmoncry SPECIES_LUMBRAL, CRY_MODE_ENCOUNTER", "waitmoncry", "msgbox %s, MSGBOX_DEFAULT" % c, "closemessage",
           "applymovement LOCALID_CHAMBER_SELWYN, %s_Movement_StepAside" % name, "waitmovement 0",
           "setobjectxyperm LOCALID_CHAMBER_SELWYN, 8, 10", "setobjectmovementtype LOCALID_CHAMBER_SELWYN, " + R,
           "fadedefaultbgm", "releaseall", "end")
    s.parts.append("%s_Movement_StepAside:\n\twalk_left\n\twalk_left\n\twalk_in_place_faster_right\n\tstep_end\n" % name)
    s.npc("SelwynWaits", ["SELWYN: It's starving. Show it a light that doesn't go out. Please!"])
    n1 = s.say("Hungry", ["LUMBRAL turned toward you!"])
    n2 = s.say("StillHungry", ["LUMBRAL went back to drinking the light…"])
    n3 = s.say("Calm", ["LUMBRAL looks at your team. Every one of them is shining.",
                        "One by one, your POKéMON share a little of their light.",
                        "The star inside its coils begins to burn again."])
    n4 = s.say("LightReturns", ["The light came back to LUMARA!"])
    n5 = s.say("SelwynSorry", ["SELWYN: They gave it freely… and they're no dimmer for it.",
                               "Forty years with a lamp, and I never understood that.",
                               "TEAM GLOAM is finished. I'll go home and light the lamp at DUSKMOOR. One small light. That's enough.",
                               "Thank you, {PLAYER}. The LEAGUE's doors will be open now. Go on."])
    n6 = s.say("Gift", ["LUMBRAL holds something out to you. It's warm."])
    n7 = s.say("Rests", ["LUMBRAL is resting. It glows softly, like a lamp in a window."])
    n9 = s.say("Caught", ["LUMBRAL's BALL glows softly in your hand. It isn't hungry anymore."])
    n10 = s.say("Dropped", ["LUMBRAL left something behind. It's warm."])
    n11 = s.say("Again", ["LUMBRAL is resting. It opens one eye and looks at you.", "Battle LUMBRAL?"])
    n12 = s.say("RestsAgain", ["LUMBRAL settled down to rest again."])
    n8 = s.say("GiftLater", ["Your BAG is full! LUMBRAL keeps it safe for you."])
    battle = ["setwildbattle SPECIES_LUMBRAL, %d" % LUMBRAL_LEVEL, "special BattleSetup_StartLegendaryBattle", "waitstate",
              "specialvar VAR_RESULT, GetBattleOutcome"]
    s.code("EventScript_Lumbral", "lockall", "goto_if_set FLAG_LUMBRAL_CALMED, %sRests" % E,
           "playmoncry SPECIES_LUMBRAL, CRY_MODE_ENCOUNTER", "waitmoncry", "msgbox %s, MSGBOX_DEFAULT" % n1, "closemessage",
           *battle, "goto_if_eq VAR_RESULT, B_OUTCOME_WON, %sCalm" % E, "goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %sCaught" % E,
           "msgbox %s, MSGBOX_DEFAULT" % n2, "releaseall", "end")
    s.code("EventScript_Calm", "msgbox %s, MSGBOX_DEFAULT" % n3, "closemessage", "special HealPlayerParty",
           "call %sLightReturns" % E, "goto %sGift" % E)
    s.code("EventScript_Caught", "setflag FLAG_CAUGHT_LUMBRAL", "removeobject LOCALID_CHAMBER_LUMBRAL",
           "msgbox %s, MSGBOX_DEFAULT" % n9, "closemessage", "special HealPlayerParty", "call %sLightReturns" % E,
           "clearflag FLAG_TEMP_4", "addobject LOCALID_CHAMBER_GIFT", "msgbox %s, MSGBOX_DEFAULT" % n10, "releaseall", "end")
    s.code("EventScript_LeftGift", "goto_if_set FLAG_RECEIVED_LUMBRAL_GIFT, %sNoGift" % E, "clearflag FLAG_TEMP_4", "return")
    s.code("EventScript_NoGift", "return")
    s.code("EventScript_PickUpGift", "lockall", "giveitem ITEM_LIFE_ORB", "goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull",
           "setflag FLAG_RECEIVED_LUMBRAL_GIFT", "removeobject LOCALID_CHAMBER_GIFT", "releaseall", "end")
    s.code("EventScript_LightReturns", "fadescreen FADE_TO_WHITE", "setflag FLAG_LUMBRAL_CALMED", "playfanfare MUS_HEAL", "waitfanfare", "fadescreen FADE_FROM_WHITE",
           "msgbox %s, MSGBOX_DEFAULT" % n4,
           "msgbox %s, MSGBOX_DEFAULT" % n5, "closemessage", "fadescreen FADE_TO_BLACK", "setflag FLAG_TEMP_2",
           "removeobject LOCALID_CHAMBER_SELWYN", "playse SE_EXIT", "delay 30", "fadescreen FADE_FROM_BLACK", "return")
    s.code("EventScript_Gift", "msgbox %s, MSGBOX_DEFAULT" % n6, "giveitem ITEM_LIFE_ORB",
           "goto_if_eq VAR_RESULT, FALSE, %sGiftLater" % E, "setflag FLAG_RECEIVED_LUMBRAL_GIFT", "releaseall", "end")
    s.code("EventScript_GiftLater", "msgbox %s, MSGBOX_DEFAULT" % n8, "releaseall", "end")
    s.code("EventScript_Rests", "goto_if_unset FLAG_RECEIVED_LUMBRAL_GIFT, %sGift" % E,
           "playmoncry SPECIES_LUMBRAL, CRY_MODE_NORMAL", "msgbox %s, MSGBOX_YESNO" % n11, "goto_if_eq VAR_RESULT, NO, %sLetRest" % E,
           "closemessage", *battle, "goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %sCaughtLater" % E, "msgbox %s, MSGBOX_DEFAULT" % n12, "releaseall", "end")
    s.code("EventScript_LetRest", "msgbox %s, MSGBOX_DEFAULT" % n7, "releaseall", "end")
    s.code("EventScript_CaughtLater", "setflag FLAG_CAUGHT_LUMBRAL", "removeobject LOCALID_CHAMBER_LUMBRAL",
           "msgbox %s, MSGBOX_DEFAULT" % n9, "releaseall", "end")
    # after the League: Necrozma, drawn by the light
    s.code("EventScript_ShowNecrozma", "goto_if_set FLAG_CAUGHT_LUMARA_NECROZMA, %sNoNecrozma" % E, "clearflag FLAG_TEMP_5", "return")
    s.code("EventScript_NoNecrozma", "return")
    m1 = s.say("NecrozmaWatches", ["A creature of black crystal stands in the glow of the shrine.",
                                   "It must have followed the light down from the sky.", "Battle NECROZMA?"])
    m2 = s.say("NecrozmaStays", ["NECROZMA went back to watching the light."])
    m3 = s.say("NecrozmaCaught", ["The crystal shadow is gone from the shrine. NECROZMA is with you now."])
    s.code("EventScript_Necrozma", "lockall", "playmoncry SPECIES_NECROZMA, CRY_MODE_ENCOUNTER", "waitmoncry",
           "msgbox %s, MSGBOX_YESNO" % m1, "goto_if_eq VAR_RESULT, NO, %sNecrozmaStays" % E, "closemessage",
           "setwildbattle SPECIES_NECROZMA, %d" % NECROZMA_LEVEL, "special BattleSetup_StartLegendaryBattle", "waitstate",
           "specialvar VAR_RESULT, GetBattleOutcome", "goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %sNecrozmaCaught" % E,
           "goto %sNecrozmaStays" % E)
    s.code("EventScript_NecrozmaStays", "msgbox %s, MSGBOX_DEFAULT" % m2, "releaseall", "end")
    s.code("EventScript_NecrozmaCaught", "setflag FLAG_CAUGHT_LUMARA_NECROZMA", "removeobject LOCALID_CHAMBER_NECROZMA",
           "msgbox %s, MSGBOX_DEFAULT" % m3, "releaseall", "end")
    s.write()
    out.append((name, map_json(
        "MAP_LUMARA_SHRINE_CHAMBER", name, layout, "MAPSEC_ROUTE_210", "MUS_SEALED_CHAMBER", "MAP_TYPE_UNDERGROUND",
        objects=fix_elevation(layout, [
            obj("OBJ_EVENT_GFX_SPECIES(LUMBRAL)", 10, 8, E + "Lumbral", D, local_id="LOCALID_CHAMBER_LUMBRAL", flag="FLAG_CAUGHT_LUMBRAL"),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 10, 8, E + "PickUpGift", local_id="LOCALID_CHAMBER_GIFT", flag="FLAG_TEMP_4"),
            obj(LEADER_GFX, 10, 10, E + "SelwynWaits", D, local_id="LOCALID_CHAMBER_SELWYN", flag="FLAG_TEMP_2"),
            obj("OBJ_EVENT_GFX_SPECIES(NECROZMA)", 12, 9, E + "Necrozma", L, local_id="LOCALID_CHAMBER_NECROZMA", flag="FLAG_TEMP_5")]),
        warps=[warp(10, 19, "MAP_LUMARA_SHRINE", 1)],
        coords=[trigger(x, 12, "VAR_TEMP_2", 1, E + "Selwyn") for x in range(6, 15)], **kw)))
    return out
