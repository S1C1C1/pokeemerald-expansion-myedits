.set STARTER_PETILIL, 0
.set STARTER_CHARCADET, 1
.set STARTER_WISHIWASHI, 2

SeabrightTown_Lab_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SeabrightTown_Lab_OnFrame
	.byte 0

SeabrightTown_Lab_OnFrame:
	map_script_2 VAR_LUMARA_STATE, 1, SeabrightTown_Lab_EventScript_Intro
	.2byte 0

SeabrightTown_Lab_EventScript_Intro::
	lockall
	applymovement OBJ_EVENT_ID_PLAYER, SeabrightTown_Lab_Movement_PlayerToTable
	waitmovement 0
	applymovement LOCALID_SEABRIGHT_LAB_KAI, Common_Movement_FaceLeft
	waitmovement 0
	msgbox SeabrightTown_Lab_Text_KaiHello, MSGBOX_DEFAULT
	textcolor NPC_TEXT_COLOR_MALE
	msgbox SeabrightTown_Lab_Text_MarenIntro, MSGBOX_DEFAULT
	setvar VAR_LUMARA_STATE, 2
	releaseall
	end

SeabrightTown_Lab_Movement_PlayerToTable:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	face_up
	step_end

SeabrightTown_Lab_EventScript_ChooseFirst::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	msgbox SeabrightTown_Lab_Text_ChooseFirst, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, SeabrightTown_Lab_Movement_PushBack
	waitmovement 0
	releaseall
	end

SeabrightTown_Lab_Movement_PushBack:
	walk_up
	step_end

@ Starter balls ---------------------------------------------------------------

SeabrightTown_Lab_EventScript_PetililBall::
	lock
	goto_if_ne VAR_LUMARA_STATE, 2, SeabrightTown_Lab_EventScript_LastBall
	setvar VAR_0x8004, STARTER_PETILIL
	setvar VAR_0x8005, SPECIES_PETILIL
	showmonpic SPECIES_PETILIL, 10, 3
	msgbox SeabrightTown_Lab_Text_ConfirmPetilil, MSGBOX_YESNO
	goto SeabrightTown_Lab_EventScript_AnswerStarter
	end

SeabrightTown_Lab_EventScript_CharcadetBall::
	lock
	goto_if_ne VAR_LUMARA_STATE, 2, SeabrightTown_Lab_EventScript_LastBall
	setvar VAR_0x8004, STARTER_CHARCADET
	setvar VAR_0x8005, SPECIES_CHARCADET
	showmonpic SPECIES_CHARCADET, 10, 3
	msgbox SeabrightTown_Lab_Text_ConfirmCharcadet, MSGBOX_YESNO
	goto SeabrightTown_Lab_EventScript_AnswerStarter
	end

SeabrightTown_Lab_EventScript_WishiwashiBall::
	lock
	goto_if_ne VAR_LUMARA_STATE, 2, SeabrightTown_Lab_EventScript_LastBall
	setvar VAR_0x8004, STARTER_WISHIWASHI
	setvar VAR_0x8005, SPECIES_WISHIWASHI
	showmonpic SPECIES_WISHIWASHI, 10, 3
	msgbox SeabrightTown_Lab_Text_ConfirmWishiwashi, MSGBOX_YESNO
	goto SeabrightTown_Lab_EventScript_AnswerStarter
	end

SeabrightTown_Lab_EventScript_LastBall::
	msgbox SeabrightTown_Lab_Text_LastBall, MSGBOX_DEFAULT
	release
	end

SeabrightTown_Lab_EventScript_AnswerStarter::
	hidemonpic
	goto_if_eq VAR_RESULT, NO, SeabrightTown_Lab_EventScript_DeclinedStarter
	copyvar VAR_LUMARA_STARTER, VAR_0x8004
	removeobject VAR_LAST_TALKED
	call_if_eq VAR_LUMARA_STARTER, STARTER_PETILIL, SeabrightTown_Lab_EventScript_HidePetililBall
	call_if_eq VAR_LUMARA_STARTER, STARTER_CHARCADET, SeabrightTown_Lab_EventScript_HideCharcadetBall
	call_if_eq VAR_LUMARA_STARTER, STARTER_WISHIWASHI, SeabrightTown_Lab_EventScript_HideWishiwashiBall
	givemon VAR_0x8005, 5
	bufferspeciesname STR_VAR_1, VAR_0x8005
	message SeabrightTown_Lab_Text_ReceivedStarter
	waitmessage
	playfanfare MUS_OBTAIN_ITEM
	waitfanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	call_if_eq VAR_RESULT, YES, SeabrightTown_Lab_EventScript_Nickname
	closemessage
	setvar VAR_LUMARA_STATE, 3
	goto SeabrightTown_Lab_EventScript_KaiPicks
	end

SeabrightTown_Lab_EventScript_Nickname::
	setvar VAR_0x8004, 0
	call Common_EventScript_NameReceivedPartyMon
	return

SeabrightTown_Lab_EventScript_DeclinedStarter::
	release
	end

SeabrightTown_Lab_EventScript_HidePetililBall::
	setflag FLAG_HIDE_SEABRIGHT_LAB_PETILIL_BALL
	return

SeabrightTown_Lab_EventScript_HideCharcadetBall::
	setflag FLAG_HIDE_SEABRIGHT_LAB_CHARCADET_BALL
	return

SeabrightTown_Lab_EventScript_HideWishiwashiBall::
	setflag FLAG_HIDE_SEABRIGHT_LAB_WISHIWASHI_BALL
	return

@ Kai takes the starter strong against the player's, then battles -----------------

SeabrightTown_Lab_EventScript_KaiPicks::
	applymovement LOCALID_SEABRIGHT_LAB_KAI, Common_Movement_FaceLeft
	waitmovement 0
	msgbox SeabrightTown_Lab_Text_KaiPicks, MSGBOX_DEFAULT
	closemessage
	playse SE_BALL_OPEN
	switch VAR_LUMARA_STARTER
	case STARTER_PETILIL, SeabrightTown_Lab_EventScript_KaiTakesCharcadet
	case STARTER_CHARCADET, SeabrightTown_Lab_EventScript_KaiTakesWishiwashi
	case STARTER_WISHIWASHI, SeabrightTown_Lab_EventScript_KaiTakesPetilil
	end

SeabrightTown_Lab_EventScript_KaiTakesCharcadet::
	removeobject LOCALID_SEABRIGHT_LAB_CHARCADET_BALL
	setflag FLAG_HIDE_SEABRIGHT_LAB_CHARCADET_BALL
	bufferspeciesname STR_VAR_1, SPECIES_CHARCADET
	msgbox SeabrightTown_Lab_Text_KaiTook, MSGBOX_DEFAULT
	trainerbattle_earlyrival TRAINER_KAI_LAB_PETILIL, RIVAL_BATTLE_HEAL_AFTER, SeabrightTown_Lab_Text_KaiDefeat, SeabrightTown_Lab_Text_KaiVictory
	goto SeabrightTown_Lab_EventScript_AfterBattle
	end

SeabrightTown_Lab_EventScript_KaiTakesWishiwashi::
	removeobject LOCALID_SEABRIGHT_LAB_WISHIWASHI_BALL
	setflag FLAG_HIDE_SEABRIGHT_LAB_WISHIWASHI_BALL
	bufferspeciesname STR_VAR_1, SPECIES_WISHIWASHI
	msgbox SeabrightTown_Lab_Text_KaiTook, MSGBOX_DEFAULT
	trainerbattle_earlyrival TRAINER_KAI_LAB_CHARCADET, RIVAL_BATTLE_HEAL_AFTER, SeabrightTown_Lab_Text_KaiDefeat, SeabrightTown_Lab_Text_KaiVictory
	goto SeabrightTown_Lab_EventScript_AfterBattle
	end

SeabrightTown_Lab_EventScript_KaiTakesPetilil::
	removeobject LOCALID_SEABRIGHT_LAB_PETILIL_BALL
	setflag FLAG_HIDE_SEABRIGHT_LAB_PETILIL_BALL
	bufferspeciesname STR_VAR_1, SPECIES_PETILIL
	msgbox SeabrightTown_Lab_Text_KaiTook, MSGBOX_DEFAULT
	trainerbattle_earlyrival TRAINER_KAI_LAB_WISHIWASHI, RIVAL_BATTLE_HEAL_AFTER, SeabrightTown_Lab_Text_KaiDefeat, SeabrightTown_Lab_Text_KaiVictory
	goto SeabrightTown_Lab_EventScript_AfterBattle
	end

SeabrightTown_Lab_EventScript_AfterBattle::
	special HealPlayerParty
	msgbox SeabrightTown_Lab_Text_KaiAfterBattle, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_SEABRIGHT_LAB_KAI
	setflag FLAG_HIDE_SEABRIGHT_LAB_RIVAL
	playse SE_EXIT
	fadescreen FADE_FROM_BLACK
	textcolor NPC_TEXT_COLOR_MALE
	msgbox SeabrightTown_Lab_Text_MarenGiveBalls, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 5
	msgbox SeabrightTown_Lab_Text_MarenSendOff, MSGBOX_DEFAULT
	release
	end

@ People -------------------------------------------------------------------------

SeabrightTown_Lab_EventScript_Maren::
	lock
	faceplayer
	goto_if_eq VAR_LUMARA_STATE, 2, SeabrightTown_Lab_EventScript_MarenChoose
	goto_if_set FLAG_LUMARA_CHAMPION, SeabrightTown_Lab_EventScript_MarenChampion
	goto_if_set FLAG_LUMARA_BADGE01_GET, SeabrightTown_Lab_EventScript_MarenBadge
	msgbox SeabrightTown_Lab_Text_MarenSendOff, MSGBOX_DEFAULT
	release
	end

SeabrightTown_Lab_EventScript_MarenChoose::
	msgbox SeabrightTown_Lab_Text_ChooseFirst, MSGBOX_DEFAULT
	release
	end

SeabrightTown_Lab_EventScript_MarenChampion::
	msgbox SeabrightTown_Lab_Text_MarenChampion, MSGBOX_DEFAULT
	release
	end

SeabrightTown_Lab_EventScript_MarenBadge::
	msgbox SeabrightTown_Lab_Text_MarenBadge, MSGBOX_DEFAULT
	release
	end

SeabrightTown_Lab_EventScript_Kai::
	msgbox SeabrightTown_Lab_Text_KaiHurry, MSGBOX_NPC
	end

SeabrightTown_Lab_EventScript_Aide::
	msgbox SeabrightTown_Lab_Text_Aide, MSGBOX_NPC
	end

SeabrightTown_Lab_EventScript_Bookshelf::
	msgbox SeabrightTown_Lab_Text_Bookshelf, MSGBOX_SIGN
	end

@ Text ---------------------------------------------------------------------------

SeabrightTown_Lab_Text_KaiHello:
	.string "KAI: Whoa, you're the CHAMPION\n"
	.string "from Hoenn? I'm KAI!\p"
	.string "The PROFESSOR said I could pick\n"
	.string "a POKéMON today too. After you!$"

SeabrightTown_Lab_Text_MarenIntro:
	.string "MAREN: These three POKéMON were\n"
	.string "all born right here in Lumara.\p"
	.string "PETILIL, the GRASS type.\n"
	.string "CHARCADET, the FIRE type.\l"
	.string "WISHIWASHI, the WATER type.\p"
	.string "Go on, {PLAYER}. Pick the partner\n"
	.string "you'll start this journey with!$"

SeabrightTown_Lab_Text_ChooseFirst:
	.string "MAREN: Don't be shy! Choose one of\n"
	.string "the POKéMON on the table.$"

SeabrightTown_Lab_Text_ConfirmPetilil:
	.string "The GRASS POKéMON PETILIL.\n"
	.string "Will you take PETILIL?$"

SeabrightTown_Lab_Text_ConfirmCharcadet:
	.string "The FIRE POKéMON CHARCADET.\n"
	.string "Will you take CHARCADET?$"

SeabrightTown_Lab_Text_ConfirmWishiwashi:
	.string "The WATER POKéMON WISHIWASHI.\n"
	.string "Will you take WISHIWASHI?$"

SeabrightTown_Lab_Text_LastBall:
	.string "It's the last POKéMON PROF. MAREN\n"
	.string "is looking after.$"

SeabrightTown_Lab_Text_ReceivedStarter:
	.string "{PLAYER} received {STR_VAR_1}\n"
	.string "from PROF. MAREN!$"

SeabrightTown_Lab_Text_KaiPicks:
	.string "KAI: Great choice! Then I'll take\n"
	.string "the one that beats it!$"

SeabrightTown_Lab_Text_KaiTook:
	.string "KAI received {STR_VAR_1}!\p"
	.string "KAI: Let's see what a CHAMPION\n"
	.string "can do with a brand-new partner!$"

SeabrightTown_Lab_Text_KaiDefeat:
	.string "Aww, man!\n"
	.string "You really are a CHAMPION!$"

SeabrightTown_Lab_Text_KaiVictory:
	.string "Yes! I won!\n"
	.string "Even CHAMPIONS start from zero, huh?$"

SeabrightTown_Lab_Text_KaiAfterBattle:
	.string "KAI: That was awesome!\p"
	.string "I'm heading for CORALPORT CITY\n"
	.string "to take on the GYM there.\l"
	.string "See you on the road, {PLAYER}!$"

SeabrightTown_Lab_Text_MarenGiveBalls:
	.string "MAREN: Ha! What a first battle!\p"
	.string "Take these, {PLAYER}. You'll want\n"
	.string "to meet more Lumara POKéMON.$"

SeabrightTown_Lab_Text_MarenSendOff:
	.string "MAREN: ROUTE 201 starts at the\n"
	.string "north end of town and leads to\l"
	.string "CORALPORT CITY.\p"
	.string "Its GYM LEADER, MARLO, is the first\n"
	.string "step toward the LUMARA LEAGUE.\p"
	.string "And ISLA next door will rest your\n"
	.string "POKéMON whenever you need it.$"

SeabrightTown_Lab_Text_MarenBadge:
	.string "MAREN: You beat MARLO already?\n"
	.string "The other islands await, {PLAYER}!$"

SeabrightTown_Lab_Text_KaiHurry:
	.string "KAI: Go on, pick one!$"

SeabrightTown_Lab_Text_Aide:
	.string "The PROFESSOR tracks which POKéMON\n"
	.string "live on which island.\p"
	.string "We've only charted a few of the\n"
	.string "LUMARA ISLES so far!$"

SeabrightTown_Lab_Text_Bookshelf:
	.string "It's crammed with sea charts and\n"
	.string "notes about island POKéMON.$"

SeabrightTown_Lab_Text_MarenChampion:
	.string "MAREN: CHAMPION of LUMARA!\n"
	.string "I knew it from the first day.\p"
	.string "Three regions, {PLAYER}, and your\n"
	.string "partners were there for all of it.\p"
	.string "Your old friends are free to leave\n"
	.string "the PC vault, too. Go say hello!\p"
	.string "And talk to any sailor. The ferries\n"
	.string "now run to KANTO and HOENN!$"
