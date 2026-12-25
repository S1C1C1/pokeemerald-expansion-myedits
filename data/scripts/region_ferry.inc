@ Ferries between Kanto, Hoenn and the Lumara Isles. They open once the player is Champion of all three regions.
@ Lumara's own sailors (lumara_travel.inc) list Kanto and Hoenn below their islands and jump to the Go scripts here.

.set REGION_FERRY_KANTO, 0
.set REGION_FERRY_HOENN, 1
.set REGION_FERRY_LUMARA, 2
.set REGION_FERRY_FRONTIER, 3

RegionFerry_EventScript_VermilionSailor::
	lock
	faceplayer
	message RegionFerry_Text_WhereTo
	waitmessage
	dynmultipush RegionFerry_Text_Hoenn, REGION_FERRY_HOENN
	dynmultipush RegionFerry_Text_Lumara, REGION_FERRY_LUMARA
	dynmultipush RegionFerry_Text_Frontier, REGION_FERRY_FRONTIER
	goto RegionFerry_EventScript_Choose

RegionFerry_EventScript_LilycoveSailor::
	lock
	faceplayer
	message RegionFerry_Text_WhereTo
	waitmessage
	dynmultipush RegionFerry_Text_Kanto, REGION_FERRY_KANTO
	dynmultipush RegionFerry_Text_Lumara, REGION_FERRY_LUMARA
	dynmultipush RegionFerry_Text_Frontier, REGION_FERRY_FRONTIER
	goto RegionFerry_EventScript_Choose

RegionFerry_EventScript_Choose::
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	copyvar VAR_0x8006, VAR_RESULT
	goto_if_eq VAR_0x8006, MULTI_B_PRESSED, RegionFerry_EventScript_Cancel
	msgbox RegionFerry_Text_AllAboard, MSGBOX_DEFAULT
	closemessage
	switch VAR_0x8006
	case REGION_FERRY_KANTO, RegionFerry_EventScript_GoKanto
	case REGION_FERRY_HOENN, RegionFerry_EventScript_GoHoenn
	case REGION_FERRY_LUMARA, RegionFerry_EventScript_GoLumara
	case REGION_FERRY_FRONTIER, RegionFerry_EventScript_GoFrontier
	release
	end

RegionFerry_EventScript_Cancel::
	msgbox RegionFerry_Text_Cancel, MSGBOX_DEFAULT
	release
	end

@ Each trip also moves the blackout point, so that losing a battle doesn't send the player back across the sea.
RegionFerry_EventScript_GoKanto::
	setrespawn HEAL_LOCATION_VERMILION_CITY
	warp MAP_VERMILION_CITY, 30, 30
	waitstate
	releaseall
	end

RegionFerry_EventScript_GoHoenn::
	setrespawn HEAL_LOCATION_LILYCOVE_CITY
	warp MAP_LILYCOVE_CITY_HARBOR, 5, 13
	waitstate
	releaseall
	end

RegionFerry_EventScript_GoLumara::
	setrespawn HEAL_LOCATION_SEABRIGHT_TOWN
	warp MAP_SEABRIGHT_TOWN, 12, 16
	waitstate
	releaseall
	end

RegionFerry_EventScript_GoFrontier::
	setrespawn HEAL_LOCATION_LILYCOVE_CITY
	warp MAP_BATTLE_FRONTIER_OUTSIDE_WEST, 19, 67
	waitstate
	releaseall
	end

RegionFerry_Text_WhereTo:
	.string "Well, if it isn't the CHAMPION of\n"
	.string "three regions!\p"
	.string "Our ferry sails between them all.\n"
	.string "Where to?$"

RegionFerry_Text_AllAboard:
	.string "All aboard! It's a long way, so\n"
	.string "make yourself comfortable!$"

RegionFerry_Text_Cancel:
	.string "Come back whenever you hear the\n"
	.string "sea calling!$"

RegionFerry_Text_Kanto:
	.string "KANTO$"

RegionFerry_Text_Hoenn:
	.string "HOENN$"

RegionFerry_Text_Lumara:
	.string "LUMARA ISLES$"

RegionFerry_Text_Frontier:
	.string "BATTLE FRONTIER$"
