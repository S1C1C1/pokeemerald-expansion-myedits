"""Champions Hall: gym leader rematches and the Champions Cup in the Battle Dome.

lumara_gen.py calls trainers() and write(). The arena is one map that reuses the Battle Dome's
battle room; VAR_CHAMPIONS_OPPONENT picks who steps out.
"""
import json
import os

ARENA = "BattleFrontier_ChampionsArena"
P = "ChampionsHall_"

# (const, name, class, pic, gender, music, overworld sprite, team, intro, defeat). Levels come from LEVELS.
KANTO = [
    ("BROCK", "BROCK", "Leader Frlg", "Leader Brock Frlg", "Male", "Serious", "BROCK",
     "Golem Kabutops Omastar Steelix Aerodactyl Onix",
     "PEWTER's rock has only grown harder since you left. Let me show you!", "You ground me down to pebbles!"),
    ("MISTY", "MISTY", "Leader Frlg", "Leader Misty Frlg", "Female", "Cute", "MISTY",
     "Golduck Lapras Vaporeon Lanturn Quagsire Starmie",
     "I crossed the sea for this! My water POKéMON want a rematch!", "Ugh! You're still too much!"),
    ("LT_SURGE", "LT. SURGE", "Leader Frlg", "Leader Lt Surge Frlg", "Male", "Serious", "LT_SURGE",
     "Electrode Magneton Electabuzz Jolteon Ampharos Raichu",
     "Hey, kid! You came back for another shock?", "Whoa! You're the real deal, kid!"),
    ("ERIKA", "ERIKA", "Leader Frlg", "Leader Erika Frlg", "Female", "Cute", "ERIKA",
     "Victreebel Tangela Jumpluff Exeggutor Bellossom Vileplume",
     "Oh, hello. I hope I don't doze off this time…", "My! I am wide awake now."),
    ("KOGA", "KOGA", "Leader Frlg", "Leader Koga Frlg", "Male", "Serious", "KOGA",
     "Muk Crobat Venomoth Tentacruel Ariados Weezing",
     "Fwahaha! A ninja never forgets a defeat!", "Humph! My poison did not take hold!"),
    ("SABRINA", "SABRINA", "Leader Frlg", "Leader Sabrina Frlg", "Female", "Cute", "SABRINA",
     "Mr. Mime Slowbro Espeon Jynx Hypno Alakazam",
     "I foresaw our rematch. I did not foresee its result.", "So that was the result."),
    ("BLAINE", "BLAINE", "Leader Frlg", "Leader Blaine Frlg", "Male", "Serious", "BLAINE",
     "Magmar Rapidash Ninetales Flareon Houndoom Arcanine",
     "Hah! Here's a quiz: who brought the BURN HEALS?", "I have burned out completely!"),
    ("GIOVANNI", "GIOVANNI", "Leader Frlg", "Leader Giovanni Frlg", "Male", "Dangerous", "GIOVANNI",
     "Dugtrio Persian Nidoqueen Nidoking Marowak Rhydon",
     "We meet again. TEAM ROCKET is gone, but my pride is not.", "Ha! That was a truly intense fight."),
]
HOENN = [
    ("ROXANNE", "ROXANNE", "Leader", "Leader Roxanne", "Female", "Female", "ROXANNE",
     "Golem Lunatone Solrock Cradily Armaldo Probopass",
     "I have studied our first battle carefully. Please, test me!", "It seems I still have more to learn."),
    ("BRAWLY", "BRAWLY", "Leader", "Leader Brawly", "Male", "Male", "BRAWLY",
     "Hitmonlee Hitmonchan Breloom Machamp Medicham Hariyama",
     "Whoa, big wave coming in! Let's ride it, CHAMPION!", "Wipeout! You made a bigger splash!"),
    ("WATTSON", "WATTSON", "Leader", "Leader Wattson", "Male", "Male", "WATTSON",
     "Electrode Plusle Minun Ampharos Magnezone Manectric",
     "Wahahaha! I rewired my whole team for you!", "Wahahaha! What a thrill!"),
    ("FLANNERY", "FLANNERY", "Leader", "Leader Flannery", "Female", "Female", "FLANNERY",
     "Magcargo Rapidash Houndoom Ninetales Camerupt Torkoal",
     "I found my own style, and it's hotter than ever!", "You put out my fire again!"),
    ("NORMAN", "NORMAN", "Leader", "Leader Norman", "Male", "Male", "NORMAN",
     "Linoone Spinda Kangaskhan Tauros Vigoroth Slaking",
     "Champion of three regions… Come. Show your father what you've learned.",
     "I couldn't be prouder of you."),
    ("WINONA", "WINONA", "Leader", "Leader Winona", "Female", "Female", "WINONA",
     "Swellow Pelipper Noctowl Tropius Skarmory Altaria",
     "We have flown above every sea to meet you here!", "You soar higher than we ever could."),
    ("TATE_AND_LIZA", "TATE&LIZA", "Leader", "Leader Tate And Liza", "Male", "Female", "TATE",
     "Claydol Xatu Grumpig Slowking Lunatone Solrock",
     "TATE: Hehehe! LIZA: Can you beat the two of us together again?", "TATE: Aw! LIZA: They still can!"),
    ("JUAN", "JUAN", "Leader", "Leader Juan", "Male", "Male", "JUAN",
     "Whiscash Luvdisc Walrein Sealeo Crawdaunt Kingdra",
     "Ah, my friend! Let our finest illusions of water begin!", "Ahahaha! Bravo! Simply splendid!"),
]
LUMARA = [
    ("MARLO", "MARLO", "Leader", "Guitarist", "Male", "Male", "ROCKER",
     "Pachirisu Emolga Raichu Lanturn Bellibolt Heliolisk",
     "CORALPORT's loudest is back for an encore! Turn it up!", "What a finale! You rocked the DOME!"),
    ("FEN", "FEN", "Leader", "Pokemon Ranger F", "Female", "Female", "WOMAN_5",
     "Sunflora Whimsicott Shiftry Ludicolo Bellossom Lilligant",
     "Everything I planted has grown. My team too!", "You outgrew us again!"),
    ("BRANN", "BRANN", "Leader", "Expert M", "Male", "Male", "MAN_4",
     "Magcargo Simisear Camerupt Ninetales Armarouge Ceruledge",
     "The volcano woke up, and so did I! Feel the heat!", "Hah! Cooled down like old lava!"),
    ("NERISSA", "NERISSA", "Leader", "Beauty", "Female", "Female", "BEAUTY",
     "Luvdisc Pelipper Huntail Gorebyss Starmie Wishiwashi",
     "The tide always comes back in, darling. Here it comes!", "Washed ashore once more!"),
    ("GARROW", "GARROW", "Leader", "Ruin Maniac", "Male", "Hiker", "HIKER",
     "Sudowoodo Magcargo Golem Steelix Probopass Gigalith",
     "Hmph. I built this team stone by stone. Try to move it.", "Hmph. You moved it."),
    ("MORWEN", "MORWEN", "Leader", "Lady", "Female", "Suspicious", "HEX_MANIAC",
     "Banette Trevenant Gourgeist Polteageist Sinistcha Mismagius",
     "Your shadow grew longer since we met. Mine did too.", "The dark welcomes you as its own."),
    ("ORIN", "ORIN", "Leader", "Psychic M", "Male", "Intense", "PSYCHIC_M",
     "Hypno Xatu Grumpig Exeggutor Alakazam Musharna",
     "I have seen this battle three times now. It ends differently each time.", "Ah. It was this ending."),
    ("TAVIA", "TAVIA", "Leader", "Battle Girl", "Female", "Intense", "COOLTRAINER_F",
     "Flapple Appletun Dragalge Altaria Dragonite Salamence",
     "My dragons flew a week to get here. Don't disappoint them!", "Even dragons bow to you!"),
]
LEADERS = KANTO + HOENN + LUMARA

# Champions Cup. "variants" are (script condition or None, name suffix, extra fields, ace); the last one is the default.
CUP = [
    ("LANCE", "LANCE", "Champion", "Elite Four Lance Frlg", "Male", "Serious", "LANCE",
     "Gyarados Aerodactyl Dragonair Kingdra Charizard Dragonite",
     "I still lead the ELITE FOUR, and dragons still lead me. Show me your heart!", "Your heart outshines my dragons!"),
    ("KANTO_RIVAL", "TERRY", "Champion Frlg", "Champion Rival Frlg", "Male", "Serious", "BLUE",
     "Pidgeot Rhydon Heracross Exeggutor Alakazam",
     "Hey! You didn't think you'd win a cup without going through me, did you?", "What? Not again! Smell ya later!"),
    ("WALLACE", "WALLACE", "Champion", "Champion Wallace", "Male", "Male", "WALLACE",
     "Wailord Tentacruel Ludicolo Whiscash Gyarados Milotic",
     "Let our battle be the most elegant this DOME has ever seen!", "Beautiful. You remain the true CHAMPION."),
    ("STEVEN", "STEVEN", "Champion", "Steven", "Male", "Male", "STEVEN",
     "Skarmory Claydol Cradily Armaldo Aggron Metagross",
     "I left my cave for this. I wanted to see your bond for myself.", "As brilliant as any stone I've found."),
    ("CALDER", "CALDER", "Champion", "Gentleman", "Male", "Elite Four", "GENTLEMAN",
     "Lanturn Ninetales Bellossom Starmie Clefable Altaria",
     "LUMARA sent its old guard. Twenty years of tricks, CHAMPION!", "Still magnificent!"),
    ("KAI", "KAI", "Rival", "Camper", "Male", "Male", "CAMPER",
     "Delcatty Bellibolt Cinccino Ludicolo Clefable",
     "KAI: {PLAYER}! I trained all year for this! No holding back!", "KAI: Argh! So close! Rematch next year!"),
    ("HOENN_RIVAL", None, "Rival", None, None, None, None,
     "Swellow Ludicolo Pelipper Magcargo Altaria",
     "{RIVAL}: I knew you'd be here, {PLAYER}! Let's give them a show!", "{RIVAL}: Wow! You really are something!"),
]
BRENDAN = dict(name="BRENDAN", pic="Brendan", gender="Male", music="Male")
MAY = dict(name="MAY", pic="May", gender="Female", music="Female")
VARIANTS = {
    "KANTO_RIVAL": [("goto_if_defeated TRAINER_CHAMPION_FIRST_SQUIRTLE,", "SQUIRTLE", {}, "Blastoise"),
                    ("goto_if_defeated TRAINER_CHAMPION_FIRST_BULBASAUR,", "BULBASAUR", {}, "Venusaur"),
                    (None, "CHARMANDER", {}, "Charizard")],
    # 0 Petilil, 1 Charcadet, 2 Wishiwashi: Kai took the one that beats it
    "KAI": [("goto_if_eq VAR_LUMARA_STARTER, 0,", "PETILIL", {}, "Armarouge"),
            ("goto_if_eq VAR_LUMARA_STARTER, 1,", "CHARCADET", {}, "Wishiwashi"),
            (None, "WISHIWASHI", {}, "Lilligant")],
    # 0 Treecko, 1 Torchic, 2 Mudkip slot; VAR_0x8005 is the player's gender
    "HOENN_RIVAL": [("goto_if_eq VAR_0x8007, %d," % (g * 3 + s), "%s_%d" % (who["name"], s), who, ace)
                    for g, who in enumerate((MAY, BRENDAN)) for s, ace in enumerate(("Blaziken", "Swampert", "Sceptile"))],
}
VARIANTS["HOENN_RIVAL"][-1] = (None,) + VARIANTS["HOENN_RIVAL"][-1][1:]


def leader_level(i):
    """Aces: Kanto 58-61, Hoenn 60-63, Lumara 62-65, rising with the gym order."""
    return 58 + 2 * (i // 8) + (i % 8) // 2


CUP_LEVEL = 70


def trainers():
    """Rows for lumara_gen.write_trainers(): const, name, class, pic, gender, music, team, strong, options."""
    rows = []
    for i, (c, name, cls, pic, gender, music, _, team, _, _) in enumerate(LEADERS):
        ace = leader_level(i)
        team = [t.strip() for t in team.replace("Mr. Mime", "Mr.~Mime").split()]
        team = [(t.replace("~", " "), ace - lv) for t, lv in zip(team, (3, 3, 2, 2, 1, 0))]
        rows.append(("REMATCH_" + c, name, cls, pic, gender, music, team, True, dict(iv=24, double=c == "TATE_AND_LIZA")))
    for c, name, cls, pic, gender, music, _, team, _, _ in CUP:
        for _, suffix, who, ace in VARIANTS.get(c, [(None, "", {}, None)]):
            mons = team.split() + ([ace] if ace else [])
            mons = [(t, CUP_LEVEL - lv) for t, lv in zip(mons, (4, 3, 3, 2, 2, 0))]
            rows.append(("CUP_" + c + ("_" + suffix if suffix else ""), who.get("name", name), cls, who.get("pic", pic),
                         who.get("gender", gender), who.get("music", music), mons, True, dict(iv=31, double=False)))
    return rows


def write(root, text, raw_text):
    o = ["@ Generated by tools/lumara/champions.py - edit that file instead.\n"
         "@ Gym leader rematches and the Champions Cup. The host stands in the Battle Dome lobby.\n"
         "@ VAR_CHAMPIONS_ROUND: 0 for a rematch, 1-3 for the Cup's rounds. Nobody can save inside the arena.\n\n"
         "%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n"
         "\tmap_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, %s_OnWarp\n\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, %s_OnFrame\n\t.byte 0\n"
         % ((ARENA,) * 4),
         "%s_OnTransition:\n\tsetflag FLAG_TEMP_HIDE_FOLLOWER\n\tcall %sEventScript_SetOpponentGfx\n\tend\n" % (ARENA, P),
         "%s_OnWarp:\n\tmap_script_2 VAR_TEMP_1, 0, %sEventScript_FaceOpponent\n\t.2byte 0\n" % (ARENA, P),
         "%s_OnFrame:\n\tmap_script_2 VAR_TEMP_0, 0, %sEventScript_EnterArena\n\t.2byte 0\n" % (ARENA, P)]
    E = P + "EventScript_"
    T = P + "Text_"
    first_cup = len(LEADERS)

    def code(label, body):
        lines = [l.strip() for l in body.strip().splitlines()]
        o.append("%s%s::\n%s\n" % (E, label, "\n".join("\t" + l for l in lines).replace("@E@", E).replace("@T@", T)))

    # ---- lobby
    code("Host", """lock
        faceplayer
        goto_if_unset FLAG_LUMARA_CHAMPION, @E@NotYet
        msgbox @T@Welcome, MSGBOX_DEFAULT
        goto @E@MainMenu""")
    code("NotYet", """msgbox @T@NotYet, MSGBOX_DEFAULT
        release
        end""")
    code("MainMenu", """message @T@WhichEvent
        waitmessage
        dynmultipush @T@MenuRematch, 0
        dynmultipush @T@MenuCup, 1
        dynmultipush @T@MenuInfo, 2
        dynmultipush @T@MenuExit, 3
        dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
        switch VAR_RESULT
        case 0, @E@RegionMenu
        case 1, @E@StartCup
        case 2, @E@Info
        goto @E@Cancel""")
    code("Cancel", """msgbox @T@ComeBack, MSGBOX_DEFAULT
        release
        end""")
    code("Info", """msgbox @T@Info, MSGBOX_DEFAULT
        goto @E@MainMenu""")
    code("RegionMenu", """message @T@WhichRegion
        waitmessage
        dynmultipush RegionFerry_Text_Kanto, 0
        dynmultipush RegionFerry_Text_Hoenn, 1
        dynmultipush RegionFerry_Text_Lumara, 2
        dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
        switch VAR_RESULT
        case 0, @E@KantoMenu
        case 1, @E@HoennMenu
        case 2, @E@LumaraMenu
        goto @E@MainMenu""")
    for r, name in enumerate(("Kanto", "Hoenn", "Lumara")):
        code(name + "Menu", "message @T@WhichLeader\nwaitmessage\n" +
             "\n".join("dynmultipush @T@Name_%s, %d" % (LEADERS[i][0], i) for i in range(r * 8, r * 8 + 8)) +
             "\ngoto @E@ChooseLeader")
    twins = next(i for i, l in enumerate(LEADERS) if l[0] == "TATE_AND_LIZA")
    code("ChooseLeader", """dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
        goto_if_eq VAR_RESULT, MULTI_B_PRESSED, @E@RegionMenu
        copyvar VAR_CHAMPIONS_OPPONENT, VAR_RESULT
        setvar VAR_CHAMPIONS_ROUND, 0
        special HealPlayerParty
        goto_if_ne VAR_CHAMPIONS_OPPONENT, %d, @E@GoToArena
        special HasEnoughMonsForDoubleBattle
        goto_if_eq VAR_RESULT, PLAYER_HAS_TWO_USABLE_MONS, @E@GoToArena
        msgbox @T@NeedTwoMons, MSGBOX_DEFAULT
        release
        end""" % twins)
    code("StartCup", """msgbox @T@AskEnterCup, MSGBOX_YESNO
        goto_if_eq VAR_RESULT, NO, @E@Cancel
        setvar VAR_CHAMPIONS_ROUND, 1
        setvar VAR_CHAMPIONS_BEATEN_1, 0
        setvar VAR_CHAMPIONS_BEATEN_2, 0
        call @E@DrawOpponent
        goto @E@GoToArena""")
    code("GoToArena", """msgbox @T@ThisWay, MSGBOX_DEFAULT
        closemessage
        special HealPlayerParty
        warp MAP_BATTLE_FRONTIER_CHAMPIONS_ARENA, 6, 6
        waitstate
        releaseall
        end""")
    o.append("@ Nobody is drawn twice in one Cup.\n")
    code("DrawOpponent", """random %d
        addvar VAR_RESULT, %d
        goto_if_eq VAR_RESULT, VAR_CHAMPIONS_BEATEN_1, @E@DrawOpponent
        goto_if_eq VAR_RESULT, VAR_CHAMPIONS_BEATEN_2, @E@DrawOpponent
        copyvar VAR_CHAMPIONS_OPPONENT, VAR_RESULT
        return""" % (len(CUP), first_cup))

    # ---- arena
    code("FaceOpponent", """setvar VAR_TEMP_1, 1
        turnobject LOCALID_PLAYER, DIR_EAST
        end""")
    everyone = LEADERS + CUP
    code("SetOpponentGfx", "setflag FLAG_TEMP_2\nswitch VAR_CHAMPIONS_OPPONENT\n" +
         "\n".join("case %d, @E@Gfx_%s" % (i, e[0]) for i, e in enumerate(everyone)) + "\nreturn")
    for e in everyone:
        if e[0] == "HOENN_RIVAL":
            code("Gfx_HOENN_RIVAL", """setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_MAY_NORMAL
                checkplayergender
                goto_if_eq VAR_RESULT, MALE, Common_EventScript_NopReturn
                setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_BRENDAN_NORMAL
                return""")
        else:
            code("Gfx_" + e[0], "setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_%s\n%sreturn"
                 % (e[6], "clearflag FLAG_TEMP_2\n" if e[0] == "TATE_AND_LIZA" else ""))
    code("EnterArena", """lockall
        setvar VAR_TEMP_0, 1
        goto @E@StartBattle""")
    code("StartBattle", """switch VAR_CHAMPIONS_ROUND
        case 0, @E@AnnounceRematch
        case 1, @E@AnnounceRound1
        case 2, @E@AnnounceRound2
        case 3, @E@AnnounceRound3""")
    for label in ("Rematch", "Round1", "Round2", "Round3"):
        code("Announce" + label, "msgbox @T@Announce%s, MSGBOX_DEFAULT\ngoto @E@Battle" % label)
    code("Battle", """setflag FLAG_CHAMPIONS_NO_WHITEOUT
        setvar VAR_LAST_TALKED, LOCALID_CHAMPIONS_OPPONENT
        call @E@Fight
        clearflag FLAG_CHAMPIONS_NO_WHITEOUT
        specialvar VAR_RESULT, GetBattleOutcome
        special HealPlayerParty
        goto_if_ne VAR_RESULT, B_OUTCOME_WON, @E@Lost
        goto_if_eq VAR_CHAMPIONS_ROUND, 0, @E@WonRematch
        goto_if_eq VAR_CHAMPIONS_ROUND, 3, @E@WonCup
        goto @E@NextRound""")
    code("Fight", "switch VAR_CHAMPIONS_OPPONENT\n" +
         "\n".join("case %d, @E@Fight_%s" % (i, e[0]) for i, e in enumerate(everyone)) + "\nreturn")
    for i, e in enumerate(everyone):
        c, prefix = e[0], "REMATCH_" if i < first_cup else "CUP_"
        battle = "trainerbattle_no_intro TRAINER_" + prefix + c + "%s, @T@Defeat_" + c + "\nreturn"
        body = "msgbox @T@Intro_%s, MSGBOX_DEFAULT\n" % c
        if c == "HOENN_RIVAL":     # gender * 3 + starter
            body += """checkplayergender
                copyvar VAR_0x8007, VAR_STARTER_MON
                goto_if_eq VAR_RESULT, MALE, @E@Pick_HOENN_RIVAL
                addvar VAR_0x8007, 3
                goto @E@Pick_HOENN_RIVAL"""
            code("Fight_" + c, body)
            body = ""
        vs = VARIANTS.get(c)
        if not vs:
            code("Fight_" + c, body + battle % "")
            continue
        body += "\n".join("%s @E@Fight_%s_%s" % (cond, c, s) for cond, s, _, _ in vs[:-1])
        code(("Pick_" if c == "HOENN_RIVAL" else "Fight_") + c, body + "\ngoto @E@Fight_%s_%s" % (c, vs[-1][1]))
        for _, s, _, _ in vs:
            code("Fight_%s_%s" % (c, s), battle % ("_" + s))
    code("NextRound", """msgbox @T@WonRound, MSGBOX_DEFAULT
        closemessage
        goto_if_eq VAR_CHAMPIONS_ROUND, 2, @E@RememberSecond
        copyvar VAR_CHAMPIONS_BEATEN_1, VAR_CHAMPIONS_OPPONENT
        goto @E@SwapOpponent""")
    code("RememberSecond", """copyvar VAR_CHAMPIONS_BEATEN_2, VAR_CHAMPIONS_OPPONENT
        goto @E@SwapOpponent""")
    code("SwapOpponent", """addvar VAR_CHAMPIONS_ROUND, 1
        fadescreen FADE_TO_BLACK
        playfanfare MUS_HEAL
        waitfanfare
        removeobject LOCALID_CHAMPIONS_OPPONENT
        call @E@DrawOpponent
        call @E@SetOpponentGfx
        addobject LOCALID_CHAMPIONS_OPPONENT
        fadescreen FADE_FROM_BLACK
        goto @E@StartBattle""")
    code("Lost", """goto_if_ne VAR_CHAMPIONS_ROUND, 0, @E@LostCup
        msgbox @T@LostRematch, MSGBOX_DEFAULT
        goto @E@LeaveArena""")
    code("LostCup", """msgbox @T@LostCup, MSGBOX_DEFAULT
        goto @E@LeaveArena""")
    code("WonRematch", """msgbox @T@WonRematch, MSGBOX_DEFAULT
        setvar VAR_0x8004, 3
        special GiveFrontierBattlePoints
        msgbox @T@Obtained3, MSGBOX_GETPOINTS
        goto_if_set FLAG_CHAMPIONS_ALL_LEADERS, @E@LeaveArena
""" + "\n".join("goto_if_not_defeated TRAINER_REMATCH_%s, @E@LeaveArena" % l[0] for l in LEADERS) + """
        msgbox @T@AllLeaders, MSGBOX_DEFAULT
        setvar VAR_0x8004, 50
        special GiveFrontierBattlePoints
        msgbox @T@Obtained50, MSGBOX_GETPOINTS
        setflag FLAG_CHAMPIONS_ALL_LEADERS
        goto @E@LeaveArena""")
    code("WonCup", """playfanfare MUS_OBTAIN_SYMBOL
        message @T@WonCup
        waitfanfare
        waitmessage
        waitbuttonpress
        setvar VAR_0x8004, 15
        special GiveFrontierBattlePoints
        msgbox @T@Obtained15, MSGBOX_GETPOINTS
        goto_if_set FLAG_CHAMPIONS_CUP_PRIZE, @E@LeaveArena
        msgbox @T@CupPrize, MSGBOX_DEFAULT
        giveitem ITEM_LUCKY_EGG
        goto_if_eq VAR_RESULT, FALSE, @E@NoRoomForPrize
        setflag FLAG_CHAMPIONS_CUP_PRIZE
        goto @E@LeaveArena""")
    code("NoRoomForPrize", """msgbox @T@NoRoomForPrize, MSGBOX_DEFAULT
        goto @E@LeaveArena""")
    code("LeaveArena", """closemessage
        warp MAP_BATTLE_FRONTIER_BATTLE_DOME_LOBBY, 9, 12
        waitstate
        releaseall
        end""")

    # ---- text
    o.append(raw_text(T + "MenuRematch", "LEADER REMATCH$"))
    o.append(raw_text(T + "MenuCup", "CHAMPIONS CUP$"))
    o.append(raw_text(T + "MenuInfo", "INFO$"))
    o.append(raw_text(T + "MenuExit", "EXIT$"))
    for label, paras in (
            ("NotYet", ["The CHAMPIONS HALL is for CHAMPIONs of KANTO, HOENN and LUMARA.",
                        "Come back when you hold all three titles!"]),
            ("Welcome", ["{PLAYER}! CHAMPION of three regions! Welcome to the CHAMPIONS HALL!"]),
            ("WhichEvent", ["What will it be today?"]),
            ("WhichRegion", ["A rematch! LEADERS from which region?"]),
            ("WhichLeader", ["And which LEADER will you face?"]),
            ("Info", ["In a LEADER REMATCH, you face any GYM LEADER you've beaten, at full strength.",
                      "The CHAMPIONS CUP is three battles in a row against the best of all three regions.",
                      "Your POKéMON are healed between battles. If you lose, you simply come back here.",
                      "Winners earn BATTLE POINTS to spend at the EXCHANGE CORNER."]),
            ("AskEnterCup", ["The CHAMPIONS CUP! Three battles, one winner. Will you enter?"]),
            ("NeedTwoMons", ["TATE and LIZA battle as a pair. Please bring at least two POKéMON."]),
            ("ThisWay", ["Splendid! Your POKéMON are ready. This way to the arena!"]),
            ("ComeBack", ["The crowd will be waiting for you!"]),
            ("AnnounceRematch", ["ANNOUNCER: A LEADER has returned for a rematch! Trainers, ready? Begin!"]),
            ("AnnounceRound1", ["ANNOUNCER: Welcome to the CHAMPIONS CUP! The first round starts now!"]),
            ("AnnounceRound2", ["ANNOUNCER: It's time for the semifinal! Who will go on?"]),
            ("AnnounceRound3", ["ANNOUNCER: This is it! The final of the CHAMPIONS CUP!"]),
            ("WonRound", ["ANNOUNCER: {PLAYER} wins the round!", "We'll heal your POKéMON while the next trainer gets ready."]),
            ("LostRematch", ["ANNOUNCER: The LEADER takes this one!", "Your POKéMON are healed. Come back any time!"]),
            ("LostCup", ["ANNOUNCER: {PLAYER}'s run ends here! What a battle!",
                         "Your POKéMON are healed. The CUP will be waiting for you!"]),
            ("WonRematch", ["ANNOUNCER: {PLAYER} wins the rematch!"]),
            ("AllLeaders", ["ANNOUNCER: Incredible! That's all twenty-four LEADERS of three regions!", "This calls for a bonus!"]),
            ("WonCup", ["ANNOUNCER: {PLAYER} wins the CHAMPIONS CUP!"]),
            ("CupPrize", ["ANNOUNCER: And for a first CUP victory, a special prize!"]),
            ("NoRoomForPrize", ["ANNOUNCER: Oh, your BAG is full! Win again when you have room for it."]),
            ("Obtained3", ["{PLAYER} obtained 3 BATTLE POINTS."]),
            ("Obtained15", ["{PLAYER} obtained 15 BATTLE POINTS."]),
            ("Obtained50", ["{PLAYER} obtained 50 BATTLE POINTS."])):
        o.append(text(T + label, paras))
    for e in LEADERS:
        o.append(raw_text(T + "Name_" + e[0], e[1] + "$"))
    for e in everyone:
        o.append(text(T + "Intro_" + e[0], [e[8]]))
        o.append(text(T + "Defeat_" + e[0], [e[9]]))
    d = os.path.join(root, "data/maps", ARENA)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "scripts.inc"), "w").write("\n".join(o))

    def ob(gfx, x, y, facing="DOWN", local_id=None, flag="0"):
        r = {"local_id": local_id} if local_id else {}
        r.update(graphics_id="OBJ_EVENT_GFX_" + gfx, x=x, y=y, elevation=0, movement_type="MOVEMENT_TYPE_FACE_" + facing,
                 movement_range_x=0, movement_range_y=0, trainer_type="TRAINER_TYPE_NONE",
                 trainer_sight_or_berry_tree_id="0", script="0x0", flag=flag)
        return r
    m = json.load(open(os.path.join(root, "data/maps/BattleFrontier_BattleDomeBattleRoom/map.json")))
    m.pop("write_specialvar_iseffect", None)
    m.update(id="MAP_BATTLE_FRONTIER_CHAMPIONS_ARENA", name=ARENA, warp_events=[], coord_events=[], bg_events=[], object_events=[
        ob("VAR_0", 11, 6, "LEFT", "LOCALID_CHAMPIONS_OPPONENT"), ob("LIZA", 11, 7, "LEFT", flag="FLAG_TEMP_2"),
        ob("REPORTER_M", 8, 4), ob("TWIN", 7, 2), ob("BOY_1", 9, 2), ob("BOY_2", 11, 2), ob("MAN_1", 4, 2),
        ob("CAMPER", 8, 1), ob("FAT_MAN", 12, 1), ob("WOMAN_3", 2, 2)])
    dump = lambda p, x: open(p, "w").write(json.dumps(x, indent=2, ensure_ascii=False) + "\n")
    dump(os.path.join(d, "map.json"), m)
    p = os.path.join(root, "data/maps/map_groups.json")
    g = json.load(open(p))
    if ARENA not in g["gMapGroup_SpecialArea"]:
        g["gMapGroup_SpecialArea"].append(ARENA)
        dump(p, g)
    p = os.path.join(root, "data/maps/BattleFrontier_BattleDomeLobby/map.json")
    g = json.load(open(p))
    if not any(x["script"] == E + "Host" for x in g["object_events"]):
        h = ob("GENTLEMAN", 9, 11, local_id="LOCALID_CHAMPIONS_HOST")
        h["script"] = E + "Host"
        g["object_events"].append(h)
        dump(p, g)
