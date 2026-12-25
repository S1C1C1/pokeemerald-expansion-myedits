CoralportCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoralportCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

CoralportCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_CORALPORT_CITY
	end

CoralportCity_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_CORALPORT_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

CoralportCity_PokemonCenter_1F_EventScript_Gentleman::
	msgbox CoralportCity_PokemonCenter_1F_Text_Gentleman, MSGBOX_NPC
	end

CoralportCity_PokemonCenter_1F_EventScript_Girl::
	msgbox CoralportCity_PokemonCenter_1F_Text_Girl, MSGBOX_NPC
	end

CoralportCity_PokemonCenter_1F_Text_Gentleman:
	.string "I hear trainers from other regions\n"
	.string "have to leave their POKéMON in the\l"
	.string "PC vault when they come here.\p"
	.string "Only someone with all eight LUMARA\n"
	.string "badges can open it again!$"

CoralportCity_PokemonCenter_1F_Text_Girl:
	.string "MARLO's ELECTRIC POKéMON are tough.\n"
	.string "GRASS types don't mind getting\l"
	.string "zapped, though!$"
