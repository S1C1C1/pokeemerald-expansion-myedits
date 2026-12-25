CoralportCity_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoralportCity_OnTransition
	.byte 0

CoralportCity_EventScript_ItemSandbank::
	finditem ITEM_BIG_PEARL
	end

CoralportCity_OnTransition:
	setflag FLAG_VISITED_CORALPORT_CITY
	end

CoralportCity_EventScript_Sailor::
	goto_if_set FLAG_LUMARA_BADGE01_GET, Lumara_EventScript_Ferry
	msgbox CoralportCity_Text_Sailor, MSGBOX_NPC
	end

CoralportCity_EventScript_Beauty::
	msgbox CoralportCity_Text_Beauty, MSGBOX_NPC
	end

CoralportCity_EventScript_Boy::
	msgbox CoralportCity_Text_Boy, MSGBOX_NPC
	end

CoralportCity_EventScript_Fisherman::
	msgbox CoralportCity_Text_Fisherman, MSGBOX_NPC
	end

CoralportCity_EventScript_CitySign::
	msgbox CoralportCity_Text_CitySign, MSGBOX_SIGN
	end

CoralportCity_EventScript_GymSign::
	msgbox CoralportCity_Text_GymSign, MSGBOX_SIGN
	end

CoralportCity_Text_Sailor:
	.string "Boats from all over Lumara dock\n"
	.string "in CORALPORT. Busiest port around!\p"
	.string "Earn a badge at the GYM here, and\n"
	.string "I'll sail you to the outer islands!$"

CoralportCity_Text_Beauty:
	.string "When the sun sets, the coral under\n"
	.string "the water glows pink and gold.\l"
	.string "That's how CORALPORT got its name.$"

CoralportCity_Text_Boy:
	.string "MARLO, our GYM LEADER, plays guitar\n"
	.string "at the port every weekend.\p"
	.string "His ELECTRIC POKéMON light up the\n"
	.string "whole stage!$"

CoralportCity_Text_Fisherman:
	.string "Lumara's got POKéMON you'll never\n"
	.string "find in Kanto or Hoenn.\p"
	.string "Keep your eyes open on every\n"
	.string "island you visit!$"

CoralportCity_Text_CitySign:
	.string "CORALPORT CITY\n"
	.string "“The harbor of a hundred lights.”$"

CoralportCity_Text_GymSign:
	.string "CORALPORT CITY POKéMON GYM\n"
	.string "LEADER: MARLO\l"
	.string "“The amped-up island rocker!”$"
