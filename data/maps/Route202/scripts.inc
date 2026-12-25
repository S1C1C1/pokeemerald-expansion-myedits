Route202_MapScripts::
	.byte 0

Route202_EventScript_ItemSandbank::
	finditem ITEM_PEARL
	end

Route202_EventScript_Nia::
	trainerbattle_single TRAINER_NIA, Route202_Text_NiaIntro, Route202_Text_NiaDefeat
	msgbox Route202_Text_NiaPostBattle, MSGBOX_AUTOCLOSE
	end

Route202_EventScript_Reo::
	trainerbattle_single TRAINER_REO, Route202_Text_ReoIntro, Route202_Text_ReoDefeat
	msgbox Route202_Text_ReoPostBattle, MSGBOX_AUTOCLOSE
	end

Route202_EventScript_Tuber::
	msgbox Route202_Text_Tuber, MSGBOX_NPC
	end

Route202_EventScript_ItemPokeBalls::
	finditem ITEM_POKE_BALL, 3
	end

Route202_EventScript_RouteSign::
	msgbox Route202_Text_RouteSign, MSGBOX_SIGN
	end

Route202_Text_NiaIntro:
	.string "The sea breeze makes my POKéMON\n"
	.string "so fluffy! Want to see?$"

Route202_Text_NiaDefeat:
	.string "Oh no, they got all ruffled!$"

Route202_Text_NiaPostBattle:
	.string "CORALPORT is just down the beach.\n"
	.string "Its MART sells GREAT BALLS!$"

Route202_Text_ReoIntro:
	.string "Shh! You'll scare the fish!\n"
	.string "…Too late. Battle me, then!$"

Route202_Text_ReoDefeat:
	.string "Well, that's the one that\n"
	.string "got away…$"

Route202_Text_ReoPostBattle:
	.string "Lumara's waters are full of\n"
	.string "WISHIWASHI. Alone they're tiny,\l"
	.string "but watch out for a whole school!$"

Route202_Text_Tuber:
	.string "The water here is so warm!\n"
	.string "I could swim all day!$"

Route202_Text_RouteSign:
	.string "ROUTE 202\n"
	.string "{RIGHT_ARROW} CORALPORT CITY\l"
	.string "{DOWN_ARROW} SEABRIGHT TOWN$"
