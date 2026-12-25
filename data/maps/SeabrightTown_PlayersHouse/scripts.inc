SeabrightTown_PlayersHouse_MapScripts::
	.byte 0

SeabrightTown_PlayersHouse_EventScript_Isla::
	lock
	faceplayer
	goto_if_ge VAR_LUMARA_STATE, 3, SeabrightTown_PlayersHouse_EventScript_IslaHeal
	msgbox SeabrightTown_PlayersHouse_Text_IslaWelcome, MSGBOX_DEFAULT
	release
	end

SeabrightTown_PlayersHouse_EventScript_IslaHeal::
	msgbox SeabrightTown_PlayersHouse_Text_IslaRest, MSGBOX_DEFAULT
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox SeabrightTown_PlayersHouse_Text_IslaGoodLuck, MSGBOX_DEFAULT
	release
	end

SeabrightTown_PlayersHouse_Text_IslaWelcome:
	.string "You must be {PLAYER}! I'm ISLA.\p"
	.string "PROF. MAREN asked me to give you\n"
	.string "a room while you're in Lumara.\p"
	.string "Go say hello to the PROFESSOR\n"
	.string "first. The LAB is just next door!$"

SeabrightTown_PlayersHouse_Text_IslaRest:
	.string "Welcome back, {PLAYER}!\n"
	.string "You and your POKéMON look tired.\l"
	.string "Take a rest.$"

SeabrightTown_PlayersHouse_Text_IslaGoodLuck:
	.string "There! Good as new.\n"
	.string "Good luck out there!$"
