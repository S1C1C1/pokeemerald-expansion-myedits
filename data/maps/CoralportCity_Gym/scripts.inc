CoralportCity_Gym_MapScripts::
	.byte 0

CoralportCity_Gym_EventScript_Marlo::
	trainerbattle_single TRAINER_MARLO_1, CoralportCity_Gym_Text_MarloIntro, CoralportCity_Gym_Text_MarloDefeat, CoralportCity_Gym_EventScript_MarloDefeated, NO_MUSIC
	goto_if_unset FLAG_RECEIVED_TM_CORALPORT_GYM, CoralportCity_Gym_EventScript_GiveTM
	msgbox CoralportCity_Gym_Text_MarloPostBattle, MSGBOX_DEFAULT
	release
	end

CoralportCity_Gym_EventScript_MarloDefeated::
	message CoralportCity_Gym_Text_ReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_LUMARA_BADGE01_GET
	settrainerflag TRAINER_JIN
	settrainerflag TRAINER_SORA
	msgbox CoralportCity_Gym_Text_ExplainBadge, MSGBOX_DEFAULT
	goto CoralportCity_Gym_EventScript_GiveTM
	end

CoralportCity_Gym_EventScript_GiveTM::
	giveitem ITEM_TM_SHOCK_WAVE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_CORALPORT_GYM
	msgbox CoralportCity_Gym_Text_ExplainTM, MSGBOX_DEFAULT
	release
	end

CoralportCity_Gym_EventScript_Jin::
	trainerbattle_single TRAINER_JIN, CoralportCity_Gym_Text_JinIntro, CoralportCity_Gym_Text_JinDefeat
	msgbox CoralportCity_Gym_Text_JinPostBattle, MSGBOX_AUTOCLOSE
	end

CoralportCity_Gym_EventScript_Sora::
	trainerbattle_single TRAINER_SORA, CoralportCity_Gym_Text_SoraIntro, CoralportCity_Gym_Text_SoraDefeat
	msgbox CoralportCity_Gym_Text_SoraPostBattle, MSGBOX_AUTOCLOSE
	end

CoralportCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_LUMARA_BADGE01_GET, CoralportCity_Gym_EventScript_GymGuideAfter
	msgbox CoralportCity_Gym_Text_GymGuide, MSGBOX_DEFAULT
	release
	end

CoralportCity_Gym_EventScript_GymGuideAfter::
	msgbox CoralportCity_Gym_Text_GymGuideAfter, MSGBOX_DEFAULT
	release
	end

CoralportCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_LUMARA_BADGE01_GET, CoralportCity_Gym_EventScript_GymStatueCertified
	msgbox CoralportCity_Gym_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

CoralportCity_Gym_EventScript_GymStatueCertified::
	msgbox CoralportCity_Gym_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end

CoralportCity_Gym_Text_MarloIntro:
	.string "Yo! Welcome to the loudest GYM\n"
	.string "in the LUMARA ISLES!\p"
	.string "I'm MARLO! I heard a Hoenn CHAMPION\n"
	.string "washed up in Seabright.\p"
	.string "New partner, new region… Let's see\n"
	.string "if you can keep up with the beat!$"

CoralportCity_Gym_Text_MarloDefeat:
	.string "Whoa! That was one electric\n"
	.string "performance! You win!$"

CoralportCity_Gym_Text_ReceivedBadge:
	.string "{PLAYER} received the SPARK BADGE\n"
	.string "from MARLO.$"

CoralportCity_Gym_Text_ExplainBadge:
	.string "The SPARK BADGE is your first step\n"
	.string "toward the LUMARA LEAGUE.\p"
	.string "And here's a little encore\n"
	.string "for you!$"

CoralportCity_Gym_Text_ExplainTM:
	.string "That's SHOCK WAVE! It zaps the foe\n"
	.string "and never, ever misses.\p"
	.string "The next GYM is on another island.\n"
	.string "Keep rockin', {PLAYER}!$"

CoralportCity_Gym_Text_MarloPostBattle:
	.string "Seven more badges to go!\n"
	.string "The islands are calling, {PLAYER}!$"

CoralportCity_Gym_Text_JinIntro:
	.string "Feel the riff! My POKéMON are\n"
	.string "charged and ready!$"

CoralportCity_Gym_Text_JinDefeat:
	.string "My strings… snapped!$"

CoralportCity_Gym_Text_JinPostBattle:
	.string "MARLO is way louder than me.\n"
	.string "Brace yourself!$"

CoralportCity_Gym_Text_SoraIntro:
	.string "Only the best crowd gets to see\n"
	.string "MARLO up close!$"

CoralportCity_Gym_Text_SoraDefeat:
	.string "Okay, okay, you can go on stage.$"

CoralportCity_Gym_Text_SoraPostBattle:
	.string "MARLO's last POKéMON hits hard.\n"
	.string "Don't let your guard down!$"

CoralportCity_Gym_Text_GymGuide:
	.string "Hey, future LUMARA CHAMPION!\p"
	.string "MARLO plays ELECTRIC types.\p"
	.string "GRASS types don't take much from\n"
	.string "ELECTRIC moves, and GROUND types\l"
	.string "don't take any!\p"
	.string "Stock up on PARALYZE HEALs, too.\n"
	.string "Rock on!$"

CoralportCity_Gym_Text_GymGuideAfter:
	.string "Whoa! What a show!\n"
	.string "The crowd went wild!$"

CoralportCity_Gym_Text_GymStatue:
	.string "CORALPORT CITY POKéMON GYM$"

CoralportCity_Gym_Text_GymStatueCertified:
	.string "CORALPORT CITY POKéMON GYM\p"
	.string "MARLO'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"
