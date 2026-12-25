CoralportCity_Mart_MapScripts::
	.byte 0

CoralportCity_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart CoralportCity_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
CoralportCity_Mart_Pokemart:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

CoralportCity_Mart_EventScript_Woman::
	msgbox CoralportCity_Mart_Text_Woman, MSGBOX_NPC
	end

CoralportCity_Mart_Text_Woman:
	.string "PARALYZE HEAL is a must before you\n"
	.string "go into MARLO's GYM. Trust me!$"
