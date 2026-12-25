SeabrightTown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SeabrightTown_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SeabrightTown_OnFrame
	.byte 0

SeabrightTown_OnTransition:
	setflag FLAG_VISITED_SEABRIGHT_TOWN
	end

SeabrightTown_OnFrame:
	map_script_2 VAR_LUMARA_STATE, 0, SeabrightTown_EventScript_Arrival
	.2byte 0

@ The first Continue after the Hoenn League drops the player here, fresh off the ferry.
SeabrightTown_EventScript_Arrival::
	lockall
	setrespawn HEAL_LOCATION_SEABRIGHT_TOWN
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	applymovement LOCALID_SEABRIGHT_MAREN, SeabrightTown_Movement_MarenApproach
	waitmovement 0
	textcolor NPC_TEXT_COLOR_MALE
	msgbox SeabrightTown_Text_MarenWelcome, MSGBOX_DEFAULT
	msgbox SeabrightTown_Text_MarenVault, MSGBOX_DEFAULT
	msgbox SeabrightTown_Text_MarenComeToLab, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SEABRIGHT_MAREN, SeabrightTown_Movement_MarenToLab
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_SEABRIGHT_MAREN
	setflag FLAG_HIDE_SEABRIGHT_TOWN_MAREN
	setvar VAR_LUMARA_STATE, 1
	releaseall
	end

SeabrightTown_Movement_MarenApproach:
	walk_down
	step_end

SeabrightTown_Movement_MarenToLab:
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
	walk_right
	walk_right
	walk_right
	walk_up
	step_end

SeabrightTown_EventScript_NeedPokemon::
	lockall
	msgbox SeabrightTown_Text_NeedPokemon, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, SeabrightTown_Movement_PushBack
	waitmovement 0
	releaseall
	end

SeabrightTown_Movement_PushBack:
	walk_down
	step_end

SeabrightTown_EventScript_Sailor::
	goto_if_set FLAG_LUMARA_BADGE01_GET, Lumara_EventScript_Ferry
	msgbox SeabrightTown_Text_Sailor, MSGBOX_NPC
	end

SeabrightTown_EventScript_LittleGirl::
	msgbox SeabrightTown_Text_LittleGirl, MSGBOX_NPC
	end

SeabrightTown_EventScript_FatMan::
	msgbox SeabrightTown_Text_FatMan, MSGBOX_NPC
	end

SeabrightTown_EventScript_TownSign::
	msgbox SeabrightTown_Text_TownSign, MSGBOX_SIGN
	end

SeabrightTown_EventScript_DockSign::
	msgbox SeabrightTown_Text_DockSign, MSGBOX_SIGN
	end

SeabrightTown_EventScript_LabSign::
	msgbox SeabrightTown_Text_LabSign, MSGBOX_SIGN
	end

SeabrightTown_EventScript_HouseSign::
	msgbox SeabrightTown_Text_HouseSign, MSGBOX_SIGN
	end

SeabrightTown_Text_MarenWelcome:
	.string "Ahoy there! You must be {PLAYER}!\p"
	.string "I'm MAREN, the POKéMON PROFESSOR\n"
	.string "of the LUMARA ISLES.\p"
	.string "PROF. BIRCH told me Hoenn's new\n"
	.string "CHAMPION was coming our way.\l"
	.string "Welcome to SEABRIGHT TOWN!$"

SeabrightTown_Text_MarenVault:
	.string "Now, about your POKéMON…\p"
	.string "The LUMARA LEAGUE has an old rule:\n"
	.string "every TRAINER starts over here,\l"
	.string "with a partner born on these islands.\p"
	.string "Your POKéMON from Kanto and Hoenn\n"
	.string "are resting safely in the PC vault.\p"
	.string "The vault opens once you've earned\n"
	.string "all eight LUMARA badges.$"

SeabrightTown_Text_MarenComeToLab:
	.string "Come see me at my LAB, the big\n"
	.string "building up the path to the east.\p"
	.string "I've got three POKéMON waiting\n"
	.string "to meet you!$"

SeabrightTown_Text_NeedPokemon:
	.string "The tall grass is full of wild\n"
	.string "POKéMON. You can't go out there\l"
	.string "without a partner!\p"
	.string "PROF. MAREN's LAB is to the east.$"

SeabrightTown_Text_Sailor:
	.string "The ferry only sails between Hoenn\n"
	.string "and Seabright once a season.\p"
	.string "Make yourself at home, CHAMPION!$"

SeabrightTown_Text_LittleGirl:
	.string "On clear nights the whole sea\n"
	.string "glows. That's why it's called\l"
	.string "SEABRIGHT!$"

SeabrightTown_Text_FatMan:
	.string "PROF. MAREN studies how POKéMON\n"
	.string "drift between the islands.\p"
	.string "Some kinds only live on one\n"
	.string "island and nowhere else!$"

SeabrightTown_Text_TownSign:
	.string "SEABRIGHT TOWN\n"
	.string "“Where the tide lights the way.”$"

SeabrightTown_Text_DockSign:
	.string "SEABRIGHT FERRY DOCK\n"
	.string "Hoenn ferry: once a season.$"

SeabrightTown_Text_LabSign:
	.string "PROF. MAREN's POKéMON LAB$"

SeabrightTown_Text_HouseSign:
	.string "ISLA's HOUSE\n"
	.string "Rooms for travellers.$"
