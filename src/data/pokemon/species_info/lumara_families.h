// Original Pokémon of the Lumara Isles.
#ifdef __INTELLISENSE__
const struct SpeciesInfo gSpeciesInfoLumara[] =
{
#endif

    [SPECIES_LUMBRAL] =
    {
        .baseHP        = 105,
        .baseAttack    = 75,
        .baseDefense   = 95,
        .baseSpeed     = 80,
        .baseSpAttack  = 125,
        .baseSpDefense = 100,
        .types = MON_TYPES(TYPE_DARK, TYPE_FIRE),
        .catchRate = 3,
        .expYield = 290,
        .evYield_SpAttack = 3,
        .genderRatio = MON_GENDERLESS,
        .eggCycles = 120,
        .friendship = 0,
        .growthRate = GROWTH_SLOW,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED),
        .abilities = { ABILITY_LIGHT_EATER, ABILITY_NONE, ABILITY_NONE },
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Lumbral"),
        .cryId = CRY_LUMBRAL,
        .natDexNum = NATIONAL_DEX_LUMBRAL,
        .categoryName = _("Lightless"),
        .height = 52,
        .weight = 2100,
        .description = COMPOUND_STRING(
            "It swallowed a falling star and has\n"
            "hungered for light ever since. Sailors of\n"
            "Lumara once lit lamps along the shore\n"
            "to lull it to sleep."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 369,
        .trainerOffset = 7,
        .frontPic = gMonFrontPic_Lumbral,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 45),
            ANIMCMD_FRAME(0, 1),
        ),
        .frontAnimId = ANIM_GLOW_ORANGE,
        .enemyMonElevation = 6,
        .backPic = gMonBackPic_Lumbral,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_NONE,
        .palette = gMonPalette_Lumbral,
        .shinyPalette = gMonShinyPalette_Lumbral,
        .iconSprite = gMonIcon_Lumbral,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 14, SHADOW_SIZE_L)
        FOOTPRINT(Lumbral)
        OVERWORLD(
            sPicTable_Lumbral,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_SLITHER,
            sAnimTable_Following,
            gOverworldPalette_Lumbral,
            gShinyOverworldPalette_Lumbral
        )
        .isRestrictedLegendary = TRUE,
        .isFrontierBanned = TRUE,
        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,
        .levelUpLearnset = sLumbralLevelUpLearnset,
        .teachableLearnset = sLumbralTeachableLearnset,
    },

#ifdef __INTELLISENSE__
};
#endif
