from __future__ import annotations

# Palette keys: B=brown T=tan K=black W=white S=skin G=green g=dark_green
#               R=red Y=yellow X=gray

# ── Goomba (16x16) ───────────────────────────────────────────────────

GOOMBA_WALK1: list[str] = [
    "                ",
    "    BBBBBBBB    ",
    "   BBBBBBBBBB   ",
    "  BB KBBB BKBB  ",
    "  BB KBBB BKBB  ",
    "  BBBWWWWWWBBB  ",
    "  BBBBKBKBBBBB  ",
    "   BBWBBBWB B   ",
    "   BBBBBBBBBB   ",
    "   BB TTTT BB   ",
    "  BBT TTTT TBB  ",
    "  BBB TTTT BBB  ",
    "  BBBTTTTTTBBB  ",
    "   BBBTTTTBBB   ",
    "     BBB  BBB   ",
    "                ",
]

GOOMBA_WALK2: list[str] = [
    "                ",
    "    BBBBBBBB    ",
    "   BBBBBBBBBB   ",
    "  BB KBBB BKBB  ",
    "  BB KBBB BKBB  ",
    "  BBBWWWWWWBBB  ",
    "  BBBBKBKBBBBB  ",
    "   BBWBBBWB B   ",
    "   BBBBBBBBBB   ",
    "   BB TTTT BB   ",
    "  BBT TTTT TBB  ",
    "  BBB TTTT BBB  ",
    "  BBBTTTTTTBBB  ",
    "   BBBTTTTBBB   ",
    "   BBB    BBB   ",
    "                ",
]

GOOMBA_SQUISHED: list[str] = [
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    " BBBBKBBKBBBBB  ",
    "BBBTTTTTTTTTBBB ",
    " BBTTTTTTTTTBB  ",
    "  BBBTTTTTBBB   ",
    "                ",
]

GOOMBA_WALK_FRAMES: list[list[str]] = [GOOMBA_WALK1, GOOMBA_WALK2]


# ── Koopa Troopa (16x24) ─────────────────────────────────────────────

KOOPA_WALK1: list[str] = [
    "                ",
    "     GGGGGG     ",
    "    GGGGGGGG    ",
    "    GG KGG KG   ",
    "    GKKKGGKGG   ",
    "    GGWWWWGGG   ",
    "     GGKYKGG    ",
    "      GGGGGG    ",
    "                ",
    "      GGGGGG    ",
    "     GGGGGGGG   ",
    "    GG GG  GG   ",
    "    GG GG  GG   ",
    "    GG  GG GG   ",
    "     GGGGGGG    ",
    "      GGGGGG    ",
    "       GGGG     ",
    "    GG GG  GG   ",
    "    GG      GG  ",
    "    GG      GG  ",
    "                ",
    "                ",
    "                ",
    "                ",
]

KOOPA_WALK2: list[str] = [
    "                ",
    "     GGGGGG     ",
    "    GGGGGGGG    ",
    "    GG KGG KG   ",
    "    GKKKGGKGG   ",
    "    GGWWWWGGG   ",
    "     GGKYKGG    ",
    "      GGGGGG    ",
    "                ",
    "      GGGGGG    ",
    "     GGGGGGGG   ",
    "    GG  GG GG   ",
    "    GG  GG GG   ",
    "    GG GG  GG   ",
    "     GGGGGGG    ",
    "      GGGGGG    ",
    "       GGGG     ",
    "    GG  GG GG   ",
    "    GG      GG  ",
    "    GG      GG  ",
    "                ",
    "                ",
    "                ",
    "                ",
]

KOOPA_WALK_FRAMES: list[list[str]] = [KOOPA_WALK1, KOOPA_WALK2]

KOOPA_SHELL: list[str] = [
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "      GGGGGG    ",
    "     GGGGGGGG   ",
    "    GGGGGGGGGG  ",
    "    GGGGGGGGGG  ",
    "     GGGGGGGG   ",
    "      GGGGGG    ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
]

KOOPA_SHELL_MOVING: list[str] = [
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "     GGGGGGG    ",
    "    GGGGGGGGG   ",
    "   GGGGGGGGGGG  ",
    "   GGGGGGGGGGG  ",
    "    GGGGGGGGG   ",
    "     GGGGGGG    ",
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
]


# ── Piranha Plant (16x16) ────────────────────────────────────────────

PIRANHA_OPEN: list[str] = [
    "                ",
    "      WRRW      ",
    "     WRWRRWR    ",
    "     WRRRRRW    ",
    "     WRKKRKW    ",
    "     WRKRKRW    ",
    "     WWRRWWW    ",
    "     GGGGGGGG   ",
    "    GGGGGGGGGG  ",
    "    GGgGGGGgGG  ",
    "   GGgGGGGGgGG  ",
    "   GggGGGGGggG  ",
    "   GGgGGGGGgGG  ",
    "    GgGGGGGgG   ",
    "     GGGGGGGG   ",
    "                ",
]

PIRANHA_CLOSED: list[str] = [
    "                ",
    "      WWWW      ",
    "     WWWWWW     ",
    "     WWWWWWW    ",
    "     WWRKRWW    ",
    "     WWKKKWW    ",
    "     WWWWWWW    ",
    "     GGGGGGGG   ",
    "    GGGGGGGGGG  ",
    "    GGgGGGGgGG  ",
    "   GGgGGGGGgGG  ",
    "   GggGGGGGggG  ",
   "   GGgGGGGGgGG  ",
    "    GgGGGGGgG   ",
    "     GGGGGGGG   ",
    "                ",
]

PIRANHA_FRAMES: list[list[str]] = [PIRANHA_OPEN, PIRANHA_CLOSED]
