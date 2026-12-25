Route201_MapScripts::
	.byte 0

Route201_EventScript_ItemSandbank::
	finditem ITEM_HEART_SCALE
	end

Route201_EventScript_Tobi::
	trainerbattle_single TRAINER_TOBI, Route201_Text_TobiIntro, Route201_Text_TobiDefeat
	msgbox Route201_Text_TobiPostBattle, MSGBOX_AUTOCLOSE
	end

Route201_EventScript_Boy::
	msgbox Route201_Text_Boy, MSGBOX_NPC
	end

Route201_EventScript_ItemPotion::
	finditem ITEM_POTION
	end

Route201_EventScript_RouteSign::
	msgbox Route201_Text_RouteSign, MSGBOX_SIGN
	end

Route201_Text_TobiIntro:
	.string "You're new here, right? Everybody\n"
	.string "on Seabright knows my POKéMON!$"

Route201_Text_TobiDefeat:
	.string "Huh?! I lost to a newcomer?$"

Route201_Text_TobiPostBattle:
	.string "Wait, you're the Hoenn CHAMPION?\n"
	.string "No wonder!$"

Route201_Text_Boy:
	.string "Wild POKéMON love the tall grass\n"
	.string "around the pond.\p"
	.string "If your POKéMON gets hurt, head\n"
	.string "back to Seabright and rest!$"

Route201_Text_RouteSign:
	.string "ROUTE 201\n"
	.string "{DOWN_ARROW} SEABRIGHT TOWN$"
