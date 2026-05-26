from __future__ import annotations

# Palette keys used in item sprites:
# K=black W=white Y=yellow T=tan B=brown X=gray x=dark_gray
# G=green g=dark_green R=red M=light_gray A=gold O=orange r=dark_red
# Space = transparent

# ── Super Mushroom (16x16) ───────────────────────────────────────────
# Red cap with white spots, tan stem

SUPER_MUSHROOM: list[str] = [
    "                ",
    "     RRRRRR     ",
    "    RRRRRRRR    ",
    "   RRRRWWRRRWR  ",
    "   RRWWRRRRRR   ",
    "   RRRRRRRWWR   ",
    "   RWRRRRRRRR   ",
    "   RRWRWWRRRR   ",
    "    RRRRRRRR    ",
    "     TTTTTT     ",
    "     TTTTTT     ",
    "    TTTTTTTT    ",
    "    TTTTTTTT    ",
    "    TT    TT    ",
    "                ",
    "                ",
]

MUSHROOM_FRAME2: list[str] = [
    "                ",
    "     RRRRRR     ",
    "    RRRRRRRR    ",
    "   RRRRWWRRRWR  ",
    "   RRWWRRRRRR   ",
    "   RRRRRRRWWR   ",
    "   RWRRRRRRRR   ",
    "   RRWRWWRRRR   ",
    "    RRRRRRRR    ",
    "     TTTTTT     ",
    "    TTTTTTTT    ",
    "    TTTTTTTT    ",
    "    TTTTTTTT    ",
    "    TT    TT    ",
    "                ",
    "                ",
]


# ── Fire Flower Frame 1 (16x16) ──────────────────────────────────────
# Orange/red flower with green stem

FIRE_FLOWER_1: list[str] = [
    "                ",
    "      OOOO      ",
    "     OOOOOO     ",
    "    OORRRROO    ",
    "    ORRRRRRO    ",
    "     OROOO      ",
    "    GORRRROG    ",
    "     GGGGGG     ",
    "      GGGG      ",
    "      GGGG      ",
    "     GGGGGG     ",
    "     GG  GG     ",
    "     GG  GG     ",
    "      GG GG     ",
    "                ",
    "                ",
]

FIRE_FLOWER_2: list[str] = [
    "                ",
    "      RRRR      ",
    "     RRRRRR     ",
    "    RROOOORR    ",
    "    ROOOOOOR    ",
    "     RORRR      ",
    "    GROOOORG    ",
    "     GGGGGG     ",
    "      GGGG      ",
    "      GGGG      ",
    "     GGGGGG     ",
    "     GG  GG     ",
    "     GG  GG     ",
    "      GG GG     ",
    "                ",
    "                ",
]


# ── Coin Spin Frames (16x16 each) ────────────────────────────────────
# Golden circle in different rotation stages: wide -> narrow -> wide

COIN_SPIN_1: list[str] = [
    "                ",
    "                ",
    "      AAAA      ",
    "     AAAAAA     ",
    "    AAAAAAAA    ",
    "    AA YY AAA   ",
    "   AAA YY AAA   ",
    "   AAA YY AAA   ",
    "   AAA YY AAA   ",
    "   AAA YY AAA   ",
    "    AA YY AAA   ",
    "    AAAAAAAA    ",
    "     AAAAAA     ",
    "      AAAA      ",
    "                ",
    "                ",
]

COIN_SPIN_2: list[str] = [
    "                ",
    "                ",
    "       AA       ",
    "      AAAA      ",
    "      AYAAA     ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "      AYAAA     ",
    "      AAAA      ",
    "       AA       ",
    "                ",
    "                ",
    "                ",
]

COIN_SPIN_3: list[str] = [
    "                ",
    "                ",
    "        A       ",
    "       AAA      ",
    "       AYA      ",
    "       AYA      ",
    "       AYA      ",
    "       AYA      ",
    "       AYA      ",
    "       AYA      ",
    "       AYA      ",
    "       AAA      ",
    "        A       ",
    "                ",
    "                ",
    "                ",
]

COIN_SPIN_4: list[str] = [
    "                ",
    "                ",
    "       AA       ",
    "      AAAA      ",
    "     AAAYA      ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "     AAYYAA     ",
    "     AAAYA      ",
    "      AAAA      ",
    "       AA       ",
    "                ",
    "                ",
    "                ",
]

COIN_SPARKLE: list[str] = [
    "                ",
    "        W       ",
    "       WAW      ",
    "      AAAAA     ",
    "     AAAAAAA    ",
    "    AAAYYAAAA   ",
    "    AAAYYAAWAA  ",
    "    AAAAYAAAAA  ",
    "    AAAAYAAAAW  ",
    "    AAAYYAAAA   ",
    "     AAYAAAA    ",
    "      AAAAA     ",
    "       WAW      ",
    "        W       ",
    "                ",
    "                ",
]


# ── Star Frames (16x16 each) ─────────────────────────────────────────
# Star shape with color cycling (yellow -> white frames)

STAR_1: list[str] = [
    "                ",
    "        YY      ",
    "        YY      ",
    "       YYYY     ",
    "       YYYY     ",
    "    YYYYYYYYYY  ",
    "     YYYYYYYY   ",
    "      YYYYYY    ",
    "      YYYY YY   ",
    "     YYYY  YY   ",
    "    YYYY   YY   ",
    "   YYYY         ",
    "    YY          ",
    "                ",
    "                ",
    "                ",
]

STAR_2: list[str] = [
    "                ",
    "        WW      ",
    "        WW      ",
    "       WWWW     ",
    "       WWWW     ",
    "    WWWWWWWWWW  ",
    "     WWWWWWWW   ",
    "      WWWWWW    ",
    "      WWWW WW   ",
    "     WWWW  WW   ",
    "    WWWW   WW   ",
    "   WWWW         ",
    "    WW          ",
    "                ",
    "                ",
    "                ",
]


# ── 1-Up Mushroom (16x16) ────────────────────────────────────────────
# Green cap with white spots (same shape as Super Mushroom but green)

ONE_UP_MUSHROOM: list[str] = [
    "                ",
    "     GGGGGG     ",
    "    GGGGGGGG    ",
    "   GGGGWWGGGWG  ",
    "   GGWWGGGGGG   ",
    "   GGGGGGGWWG   ",
    "   GWGGGGGGGG   ",
    "   GGWGWWGGGG   ",
    "    GGGGGGGG    ",
    "     TTTTTT     ",
    "     TTTTTT     ",
    "    TTTTTTTT    ",
    "    TTTTTTTT    ",
    "    TT    TT    ",
    "                ",
    "                ",
]


# ── Fireball Frames (8x8 each) ───────────────────────────────────────
# Small bright orange/red fireball in 4 rotation stages

FIREBALL_1: list[str] = [
    "   OO   ",
    "  OOOO  ",
    " OORROO ",
    "OORRRROO",
    "OORRRROO",
    " OORROO ",
    "  OOOO  ",
    "   OO   ",
]

FIREBALL_2: list[str] = [
    "  OO    ",
    " OORRO  ",
    "OORRRROO",
    "ORRRRRO ",
    " OORRRRO",
    "OORRRRO ",
    " OORROO ",
    "  OO    ",
]

FIREBALL_3: list[str] = [
    "   OO   ",
    "  OROO  ",
    " OORRROO",
    "  ORRRRO",
    "ORRRROO ",
    "OORRRO  ",
    "  OROO  ",
    "   OO   ",
]

FIREBALL_4: list[str] = [
    "    OO  ",
    " OORROO ",
    "OORRRRO ",
    " ORRRROO",
    "  ORRRRO",
    " OORRROO",
    "  OORO  ",
    "   OO   ",
]


# ── Grouped Frame Lists ──────────────────────────────────────────────

COIN_SPIN_FRAMES: list[list[str]] = [COIN_SPIN_1, COIN_SPIN_2, COIN_SPIN_3, COIN_SPIN_4]
STAR_FRAMES: list[list[str]] = [STAR_1, STAR_2]
FIRE_FLOWER_FRAMES: list[list[str]] = [FIRE_FLOWER_1, FIRE_FLOWER_2]
FIREBALL_FRAMES: list[list[str]] = [FIREBALL_1, FIREBALL_2, FIREBALL_3, FIREBALL_4]
