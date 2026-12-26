"""Events (warps, people, trainers, signs) of the Lumara Isles maps. Used by build_maps.py."""
import seas
from build_maps import conn, map_json, obj, sign, trigger, warp

LAYOUTS = {
    "SeabrightTown": "LAYOUT_SEABRIGHT_TOWN",
    "Route201": "LAYOUT_ROUTE201",
    "Route202": "LAYOUT_ROUTE202",
    "CoralportCity": "LAYOUT_CORALPORT_CITY",
}

TOWN = "MAP_TYPE_TOWN"
CITY = "MAP_TYPE_CITY"
ROUTE = "MAP_TYPE_ROUTE"
INDOOR = "MAP_TYPE_INDOOR"
FACE_DOWN = "MOVEMENT_TYPE_FACE_DOWN"
FACE_UP = "MOVEMENT_TYPE_FACE_UP"
FACE_LEFT = "MOVEMENT_TYPE_FACE_LEFT"
FACE_RIGHT = "MOVEMENT_TYPE_FACE_RIGHT"
WANDER = "MOVEMENT_TYPE_WANDER_AROUND"
LOOK = "MOVEMENT_TYPE_LOOK_AROUND"
NORMAL_TRAINER = "TRAINER_TYPE_NORMAL"


def trainer(gfx, x, y, script, facing, sight):
    return obj(gfx, x, y, script, facing, trainer_type=NORMAL_TRAINER, sight=str(sight))


def maps(built):
    sb = built["SeabrightTown"].door_ids
    cp = built["CoralportCity"].door_ids
    out = []

    # ------------------------------------------------------------------ Seabright Town
    mapsec = "MAPSEC_SEABRIGHT_TOWN"
    out.append(("SeabrightTown", map_json(
        "MAP_SEABRIGHT_TOWN", "SeabrightTown", "LAYOUT_SEABRIGHT_TOWN", mapsec, "MUS_DEWFORD", TOWN,
        connections=[conn("MAP_ROUTE201", "up")],
        objects=[
            obj("OBJ_EVENT_GFX_SCIENTIST_1", 12, 14, "0", FACE_DOWN, local_id="LOCALID_SEABRIGHT_MAREN",
                flag="FLAG_HIDE_SEABRIGHT_TOWN_MAREN"),
            obj("OBJ_EVENT_GFX_SAILOR", 15, 16, "SeabrightTown_EventScript_Sailor", FACE_DOWN),
            obj("OBJ_EVENT_GFX_LITTLE_GIRL", 8, 9, "SeabrightTown_EventScript_LittleGirl", WANDER, rx=2, ry=1),
            obj("OBJ_EVENT_GFX_FAT_MAN", 17, 12, "SeabrightTown_EventScript_FatMan", LOOK),
        ],
        warps=[warp(*sb["aunt"], "MAP_SEABRIGHT_TOWN_PLAYERS_HOUSE", 0),
               warp(*sb["lab"], "MAP_SEABRIGHT_TOWN_LAB", 0),
               warp(*sb["house"], "MAP_SEABRIGHT_TOWN_HOUSE", 0)],
        coords=[trigger(11, 2, "VAR_LUMARA_STATE", 1, "SeabrightTown_EventScript_NeedPokemon"),
                trigger(12, 2, "VAR_LUMARA_STATE", 1, "SeabrightTown_EventScript_NeedPokemon")],
        bgs=[sign(9, 9, "SeabrightTown_EventScript_TownSign"),
             sign(13, 14, "SeabrightTown_EventScript_DockSign"),
             sign(sb["lab"][0] - 1, sb["lab"][1], "SeabrightTown_EventScript_LabSign", "BG_EVENT_PLAYER_FACING_NORTH"),
             sign(sb["aunt"][0] - 1, sb["aunt"][1], "SeabrightTown_EventScript_HouseSign", "BG_EVENT_PLAYER_FACING_NORTH")],
    )))
    out.append(("SeabrightTown_PlayersHouse", map_json(
        "MAP_SEABRIGHT_TOWN_PLAYERS_HOUSE", "SeabrightTown_PlayersHouse", "LAYOUT_HOUSE1", mapsec, "MUS_DEWFORD", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_WOMAN_2", 6, 4, "SeabrightTown_PlayersHouse_EventScript_Isla", FACE_DOWN,
                     local_id="LOCALID_PLAYERS_HOUSE_1F_MOM")],
        warps=[warp(3, 8, "MAP_SEABRIGHT_TOWN", 0), warp(4, 8, "MAP_SEABRIGHT_TOWN", 0)],
        show_name=False, cycling=False,
    )))
    out.append(("SeabrightTown_Lab", map_json(
        "MAP_SEABRIGHT_TOWN_LAB", "SeabrightTown_Lab", "LAYOUT_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB_WITH_TABLE", mapsec,
        "MUS_BIRCH_LAB", INDOOR,
        objects=[
            obj("OBJ_EVENT_GFX_SCIENTIST_1", 9, 3, "SeabrightTown_Lab_EventScript_Maren", FACE_DOWN,
                local_id="LOCALID_SEABRIGHT_LAB_MAREN"),
            obj("OBJ_EVENT_GFX_CAMPER", 11, 5, "SeabrightTown_Lab_EventScript_Kai", FACE_LEFT,
                local_id="LOCALID_SEABRIGHT_LAB_KAI", flag="FLAG_HIDE_SEABRIGHT_LAB_RIVAL"),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 8, 4, "SeabrightTown_Lab_EventScript_PetililBall", FACE_DOWN,
                local_id="LOCALID_SEABRIGHT_LAB_PETILIL_BALL", flag="FLAG_HIDE_SEABRIGHT_LAB_PETILIL_BALL"),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 9, 4, "SeabrightTown_Lab_EventScript_CharcadetBall", FACE_DOWN,
                local_id="LOCALID_SEABRIGHT_LAB_CHARCADET_BALL", flag="FLAG_HIDE_SEABRIGHT_LAB_CHARCADET_BALL"),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 10, 4, "SeabrightTown_Lab_EventScript_WishiwashiBall", FACE_DOWN,
                local_id="LOCALID_SEABRIGHT_LAB_WISHIWASHI_BALL", flag="FLAG_HIDE_SEABRIGHT_LAB_WISHIWASHI_BALL"),
            obj("OBJ_EVENT_GFX_SCIENTIST_2", 2, 9, "SeabrightTown_Lab_EventScript_Aide", WANDER, rx=1, ry=1),
        ],
        warps=[warp(6, 12, "MAP_SEABRIGHT_TOWN", 1), warp(7, 12, "MAP_SEABRIGHT_TOWN", 1)],
        coords=[trigger(6, 11, "VAR_LUMARA_STATE", 2, "SeabrightTown_Lab_EventScript_ChooseFirst"),
                trigger(7, 11, "VAR_LUMARA_STATE", 2, "SeabrightTown_Lab_EventScript_ChooseFirst")],
        bgs=[sign(1, 1, "SeabrightTown_Lab_EventScript_Bookshelf"),
             sign(0, 7, "SeabrightTown_Lab_EventScript_Bookshelf"),
             sign(1, 7, "SeabrightTown_Lab_EventScript_Bookshelf"),
             sign(2, 7, "SeabrightTown_Lab_EventScript_Bookshelf"),
             sign(3, 7, "SeabrightTown_Lab_EventScript_Bookshelf")],
        show_name=False, cycling=False,
    )))
    out.append(("SeabrightTown_House", map_json(
        "MAP_SEABRIGHT_TOWN_HOUSE", "SeabrightTown_House", "LAYOUT_HOUSE_WITH_BED", mapsec, "MUS_DEWFORD", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_OLD_MAN", 6, 3, "SeabrightTown_House_EventScript_OldMan", FACE_DOWN)],
        warps=[warp(3, 7, "MAP_SEABRIGHT_TOWN", 2), warp(4, 7, "MAP_SEABRIGHT_TOWN", 2)],
        show_name=False, cycling=False,
    )))

    # ------------------------------------------------------------------ Routes
    out.append(("Route201", map_json(
        "MAP_ROUTE201", "Route201", "LAYOUT_ROUTE201", "MAPSEC_ROUTE_201", "MUS_ROUTE104", ROUTE,
        connections=[conn("MAP_SEABRIGHT_TOWN", "down"), conn("MAP_ROUTE202", "up")],
        objects=[
            trainer("OBJ_EVENT_GFX_YOUNGSTER", 16, 19, "Route201_EventScript_Tobi", FACE_LEFT, 4),
            obj("OBJ_EVENT_GFX_BOY_1", 10, 30, "Route201_EventScript_Boy", FACE_RIGHT),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 4, 25, "Route201_EventScript_ItemPotion", FACE_DOWN,
                flag="FLAG_ITEM_ROUTE_201_POTION"),
        ],
        bgs=[sign(13, 35, "Route201_EventScript_RouteSign")],
    )))
    out.append(("Route202", map_json(
        "MAP_ROUTE202", "Route202", "LAYOUT_ROUTE202", "MAPSEC_ROUTE_202", "MUS_ROUTE110", ROUTE,
        connections=[conn("MAP_ROUTE201", "down"), conn("MAP_CORALPORT_CITY", "right")],
        objects=[
            trainer("OBJ_EVENT_GFX_LASS", 24, 8, "Route202_EventScript_Nia", FACE_DOWN, 3),
            trainer("OBJ_EVENT_GFX_FISHERMAN", 38, 12, "Route202_EventScript_Reo", FACE_UP, 3),
            obj("OBJ_EVENT_GFX_TUBER_F", 30, 13, "Route202_EventScript_Tuber", WANDER, rx=2, ry=0),
            obj("OBJ_EVENT_GFX_ITEM_BALL", 5, 5, "Route202_EventScript_ItemPokeBalls", FACE_DOWN,
                flag="FLAG_ITEM_ROUTE_202_POKE_BALL"),
        ],
        bgs=[sign(13, 10, "Route202_EventScript_RouteSign")],
    )))

    # ------------------------------------------------------------------ Coralport City
    mapsec = "MAPSEC_CORALPORT_CITY"
    pcx, pcy = cp["pc"]
    mx, my = cp["mart"]
    out.append(("CoralportCity", map_json(
        "MAP_CORALPORT_CITY", "CoralportCity", "LAYOUT_CORALPORT_CITY", mapsec, "MUS_LILYCOVE", CITY,
        connections=[conn("MAP_ROUTE202", "left")],
        objects=[
            obj("OBJ_EVENT_GFX_SAILOR", 14, 18, "CoralportCity_EventScript_Sailor", LOOK),
            obj("OBJ_EVENT_GFX_BEAUTY", 22, 15, "CoralportCity_EventScript_Beauty", FACE_RIGHT),
            obj("OBJ_EVENT_GFX_BOY_1", 9, 9, "CoralportCity_EventScript_Boy", WANDER, rx=3, ry=1),
            obj("OBJ_EVENT_GFX_FISHERMAN", 4, 18, "CoralportCity_EventScript_Fisherman", FACE_DOWN),
        ],
        warps=[warp(pcx, pcy, "MAP_CORALPORT_CITY_POKEMON_CENTER_1F", 0),
               warp(mx, my, "MAP_CORALPORT_CITY_MART", 0),
               warp(*cp["gym"], "MAP_CORALPORT_CITY_GYM", 0),
               warp(*cp["house1"], "MAP_CORALPORT_CITY_HOUSE1", 0),
               warp(*cp["house2"], "MAP_CORALPORT_CITY_HOUSE2", 0),
               *[warp(*cp["house%d" % i], "MAP_CORALPORT_CITY_HOUSE%d" % i, 0) for i in (3, 4, 5)],
               warp(*cp["rater"], "MAP_CORALPORT_CITY_NAME_RATER", 0)],
        bgs=[sign(3, 10, "CoralportCity_EventScript_CitySign"),
             sign(25, 7, "CoralportCity_EventScript_GymSign"),
             sign(pcx + 1, pcy, "Common_EventScript_ShowPokemonCenterSign", "BG_EVENT_PLAYER_FACING_NORTH"),
             sign(pcx + 2, pcy, "Common_EventScript_ShowPokemonCenterSign", "BG_EVENT_PLAYER_FACING_NORTH"),
             sign(mx + 1, my, "Common_EventScript_ShowPokemartSign", "BG_EVENT_PLAYER_FACING_NORTH"),
             sign(mx + 2, my, "Common_EventScript_ShowPokemartSign", "BG_EVENT_PLAYER_FACING_NORTH")],
    )))
    out.append(("CoralportCity_PokemonCenter_1F", map_json(
        "MAP_CORALPORT_CITY_POKEMON_CENTER_1F", "CoralportCity_PokemonCenter_1F", "LAYOUT_POKEMON_CENTER_1F", mapsec,
        "MUS_POKE_CENTER", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_NURSE", 7, 2, "CoralportCity_PokemonCenter_1F_EventScript_Nurse", FACE_DOWN,
                     local_id="LOCALID_CORALPORT_NURSE"),
                 obj("OBJ_EVENT_GFX_GENTLEMAN", 10, 6, "CoralportCity_PokemonCenter_1F_EventScript_Gentleman", FACE_LEFT),
                 obj("OBJ_EVENT_GFX_GIRL_3", 3, 7, "CoralportCity_PokemonCenter_1F_EventScript_Girl", WANDER, rx=1, ry=1)],
        warps=[warp(7, 8, "MAP_CORALPORT_CITY", 0), warp(6, 8, "MAP_CORALPORT_CITY", 0),
               warp(1, 6, "MAP_CORALPORT_CITY_POKEMON_CENTER_2F", 0)],
        show_name=False, cycling=False,
    )))
    out.append(("CoralportCity_PokemonCenter_2F", map_json(
        "MAP_CORALPORT_CITY_POKEMON_CENTER_2F", "CoralportCity_PokemonCenter_2F", "LAYOUT_POKEMON_CENTER_2F", mapsec,
        "MUS_POKE_CENTER", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_TEALA", 6, 2, "Common_EventScript_UnionRoomAttendant", FACE_DOWN),
                 obj("OBJ_EVENT_GFX_TEALA", 2, 2, "Common_EventScript_WirelessClubAttendant", FACE_DOWN),
                 obj("OBJ_EVENT_GFX_TEALA", 10, 2, "Common_EventScript_DirectCornerAttendant", FACE_DOWN),
                 obj("OBJ_EVENT_GFX_MYSTERY_GIFT_MAN", 1, 2, "CableClub_EventScript_MysteryGiftMan", FACE_DOWN)],
        warps=[warp(1, 6, "MAP_CORALPORT_CITY_POKEMON_CENTER_1F", 2), warp(5, 1, "MAP_UNION_ROOM", 0),
               warp(9, 1, "MAP_TRADE_CENTER", 0)],
        show_name=False, cycling=False,
    )))
    out.append(("CoralportCity_Mart", map_json(
        "MAP_CORALPORT_CITY_MART", "CoralportCity_Mart", "LAYOUT_MART", mapsec, "MUS_POKE_MART", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_MART_EMPLOYEE", 1, 3, "CoralportCity_Mart_EventScript_Clerk", FACE_RIGHT),
                 obj("OBJ_EVENT_GFX_WOMAN_5", 6, 5, "CoralportCity_Mart_EventScript_Woman", FACE_UP)],
        warps=[warp(3, 7, "MAP_CORALPORT_CITY", 1), warp(4, 7, "MAP_CORALPORT_CITY", 1)],
        show_name=False, cycling=False,
    )))
    out.append(("CoralportCity_Gym", map_json(
        "MAP_CORALPORT_CITY_GYM", "CoralportCity_Gym", "LAYOUT_CORALPORT_CITY_GYM", mapsec, "MUS_GYM", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_ROCKER", 5, 2, "CoralportCity_Gym_EventScript_Marlo", FACE_DOWN),
                 trainer("OBJ_EVENT_GFX_MAN_5", 7, 11, "CoralportCity_Gym_EventScript_Jin", FACE_LEFT, 3),
                 trainer("OBJ_EVENT_GFX_MAN_5", 4, 8, "CoralportCity_Gym_EventScript_Sora", FACE_DOWN, 2),
                 obj("OBJ_EVENT_GFX_MAN_2", 7, 20, "CoralportCity_Gym_EventScript_GymGuide", FACE_LEFT)],
        warps=[warp(4, 20, "MAP_CORALPORT_CITY", 2), warp(5, 20, "MAP_CORALPORT_CITY", 2)],
        bgs=[sign(3, 18, "CoralportCity_Gym_EventScript_GymStatue", "BG_EVENT_PLAYER_FACING_NORTH"),
             sign(6, 18, "CoralportCity_Gym_EventScript_GymStatue", "BG_EVENT_PLAYER_FACING_NORTH")],
        show_name=False, cycling=False,
    )))
    out.append(("CoralportCity_House1", map_json(
        "MAP_CORALPORT_CITY_HOUSE1", "CoralportCity_House1", "LAYOUT_HOUSE1", mapsec, "MUS_LILYCOVE", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_POKEFAN_F", 6, 4, "CoralportCity_House1_EventScript_PokefanF", FACE_DOWN)],
        warps=[warp(3, 8, "MAP_CORALPORT_CITY", 3), warp(4, 8, "MAP_CORALPORT_CITY", 3)],
        show_name=False, cycling=False,
    )))
    out.append(("CoralportCity_House2", map_json(
        "MAP_CORALPORT_CITY_HOUSE2", "CoralportCity_House2", "LAYOUT_HOUSE3", mapsec, "MUS_LILYCOVE", INDOOR,
        objects=[obj("OBJ_EVENT_GFX_EXPERT_M", 5, 3, "CoralportCity_House2_EventScript_ExpertM", FACE_DOWN)],
        warps=[warp(3, 7, "MAP_CORALPORT_CITY", 4), warp(4, 7, "MAP_CORALPORT_CITY", 4)],
        show_name=False, cycling=False,
    )))
    import homes
    import lumara_gen
    homes.coralport(lumara_gen.Script, built["CoralportCity"], dict(out)["CoralportCity"]["object_events"])
    for name, data in out:      # sandbanks to surf to
        const = data["id"][4:]
        if const in seas.LANDINGS:
            seas.landing_item(const, name, None, data["object_events"])
    import wilds
    wilds.first_maps(out)
    return out
