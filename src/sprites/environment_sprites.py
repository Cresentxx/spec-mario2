from __future__ import annotations

# Palette keys used in environment sprites:
# K=black W=white R=red S=skin B=brown T=tan G=green g=dark_green
# L=light_green Y=yellow O=orange A=gold X=gray x=dark_gray
# M=light_gray b=dark_brown s=dark_skin r=dark_red
# Space = transparent

# ── Small Cloud (24x16) ─────────────────────────────────────────────
# White fluffy cloud, NES style — three bumps

CLOUD_SMALL: list[str] = [
    "                        ",
    "                        ",
    "      WWWWWWWW          ",
    "    WWWWWWWWWWWW        ",
    "   WWWWWWWWWWWWWWW      ",
    "  WWWWWWWWWWWWWWWWWW    ",
    " WWWWWWWWWWWWWWWWWWWW   ",
    " WWWWWWWWWWWWWWWWWWWWW  ",
    " WWWWWWWWWWWWWWWWWWWWW  ",
    " WWWWWWWWWWWWWWWWWWWWW  ",
    "  WWWWWWWWWWWWWWWWWWWW  ",
    "   WWWWWWWWWWWWWWWWWWW  ",
    "    WWWWWWWWWWWWWWWW    ",
    "      WWWWWWWWWWWW      ",
    "                        ",
    "                        ",
]

# ── Medium Cloud (32x16) ────────────────────────────────────────────
# Wider white fluffy cloud — four bumps

CLOUD_MEDIUM: list[str] = [
    "                                ",
    "                                ",
    "      WWWWWWWW          WW      ",
    "    WWWWWWWWWWWW      WWWW      ",
    "   WWWWWWWWWWWWWWW  WWWWWW      ",
    "  WWWWWWWWWWWWWWWWWWWWWWWWW     ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWW   ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    "  WWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    "   WWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    "    WWWWWWWWWWWWWWWWWWWWWWWWW   ",
    "      WWWWWWWWWWWWWWWWWWWWWW    ",
    "                                ",
    "                                ",
]

# ── Large Cloud (48x16) ─────────────────────────────────────────────
# Widest white fluffy cloud — six bumps spanning full width

CLOUD_LARGE: list[str] = [
    "                                                ",
    "                                                ",
    "      WWWWWWWW          WW          WW          ",
    "    WWWWWWWWWWWW      WWWW      WWWWWW          ",
    "   WWWWWWWWWWWWWWW  WWWWWW  WWWWWWWWWW          ",
    "  WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW    ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW     ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    " WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    "  WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW ",
    "   WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW ",
    "    WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW  ",
    "      WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW   ",
    "                                                ",
    "                                                ",
]

# ── Small Bush (24x16) ──────────────────────────────────────────────
# Green bush, same silhouette as cloud but green

BUSH_SMALL: list[str] = [
    "                        ",
    "                        ",
    "      GGGGGGGG          ",
    "    GGGGGGGGGGGG        ",
    "   GGGGGGGGGGGGGGG      ",
    "  GGGGGGGGGGGGGGGGGG    ",
    " GGGGGGGGGGGGGGGGGGGG   ",
    " GGGGGGGGGGGGGGGGGGGGG  ",
    " GGGGGGGGGGGGGGGGGGGGG  ",
    " GGGGGGGGGGGGGGGGGGGGG  ",
    "  GGGGGGGGGGGGGGGGGGGG  ",
    "   GGGGGGGGGGGGGGGGGGG  ",
    "    GGGGGGGGGGGGGGGG    ",
    "      GGGGGGGGGGGG      ",
    "                        ",
    "                        ",
]

# ── Medium Bush (32x16) ─────────────────────────────────────────────
# Wider green bush — four bumps

BUSH_MEDIUM: list[str] = [
    "                                ",
    "                                ",
    "      GGGGGGGG          GG      ",
    "    GGGGGGGGGGGG      GGGG      ",
    "   GGGGGGGGGGGGGGG  GGGGGG      ",
    "  GGGGGGGGGGGGGGGGGGGGGGGGG     ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGG   ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    "  GGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    "   GGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    "    GGGGGGGGGGGGGGGGGGGGGGGGG   ",
    "      GGGGGGGGGGGGGGGGGGGGGG    ",
    "                                ",
    "                                ",
]

# ── Large Bush (48x16) ──────────────────────────────────────────────
# Widest green bush — six bumps spanning full width

BUSH_LARGE: list[str] = [
    "                                                ",
    "                                                ",
    "      GGGGGGGG          GG          GG          ",
    "    GGGGGGGGGGGG      GGGG      GGGGGG          ",
    "   GGGGGGGGGGGGGGG  GGGGGG  GGGGGGGGGG          ",
    "  GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG        ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG     ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    "  GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG ",
    "   GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG ",
    "    GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG ",
    "      GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    "                                                ",
    "                                                ",
]

# ── Small Hill (48x32) ──────────────────────────────────────────────
# Rounded green mound/hill shape

HILL_SMALL: list[str] = [
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                                                ",
    "                        GG                      ",
    "                      GGGGGG                    ",
    "                    GGGGGGGGGG                  ",
    "                  GGGGGGGGGGGGGG                ",
    "                GGGGGGGGGGGGGGGGGG              ",
    "              GGGGGGGGGGGGGGGGGGGGGG            ",
    "            GGGGGGGGGGGGGGGGGGGGGGGGGG          ",
    "          GGGGGGGGGGGGGGGGGGGGGGGGGGGGGG        ",
    "        GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG      ",
    "      GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG    ",
    "    GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    "  GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG ",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    " GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
]

# ── Large Hill (80x48) ──────────────────────────────────────────────
# Larger rounded green mound/hill shape

HILL_LARGE: list[str] = [
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                                                                ",
    "                                    GGGGGGGG                                    ",
    "                                   GGGGGGGGGGG                                  ",
    "                                 GGGGGGGGGGGGGG                                 ",
    "                                GGGGGGGGGGGGGGGGG                               ",
    "                              GGGGGGGGGGGGGGGGGGGGG                             ",
    "                            GGGGGGGGGGGGGGGGGGGGGGGG                            ",
    "                           GGGGGGGGGGGGGGGGGGGGGGGGGGG                          ",
    "                         GGGGGGGGGGGGGGGGGGGGGGGGGGGGGG                         ",
    "                       GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG                       ",
    "                      GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG                     ",
    "                    GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG                    ",
    "                  GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG                  ",
    "                 GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG                ",
    "               GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG               ",
    "              GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG             ",
    "            GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG           ",
    "          GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG          ",
    "         GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG        ",
    "       GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG       ",
    "     GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG     ",
    "    GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG   ",
    "  GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG  ",
    "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
]

# ── Flagpole Segment (8x16) ─────────────────────────────────────────
# Gray vertical pole segment

FLAGPOLE_SEGMENT: list[str] = [
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
    "   XX   ",
]

# ── Flagpole Top (8x8) ──────────────────────────────────────────────
# Gold ball ornament on top of pole

FLAGPOLE_TOP: list[str] = [
    "   AA   ",
    "  AAAA  ",
    " AAAAAA ",
    " AAAAAA ",
    " AAAAAA ",
    "  AAAA  ",
    "   AA   ",
    "   XX   ",
]

# ── Flag (16x16) ────────────────────────────────────────────────────
# Green triangular flag on pole (top position)

FLAG: list[str] = [
    "GGGGGGGGGGGGG   ",
    "GGGGGGGGGGGGGG  ",
    "GGGGGGGGGGGGGGG ",
    "GGGGGGGGGGGGGGGX",
    "GGGGGGGGGGGGGGX ",
    "GGGGGGGGGGGGGX  ",
    "GGGGGGGGGGGGX   ",
    "GGGGGGGGGGGX    ",
    "GGGGGGGGGGX     ",
    "GGGGGGGGGX      ",
    "GGGGGGGGX       ",
    "GGGGGGGX        ",
    "GGGGGGX         ",
    "GGGGGX          ",
    "GGGX            ",
    "X               ",
]

# ── Flag Down (16x16) ───────────────────────────────────────────────
# Green flag lowered to bottom of pole

FLAG_DOWN: list[str] = [
    "X               ",
    "GGGX            ",
    "GGGGGX          ",
    "GGGGGGX         ",
    "GGGGGGGX        ",
    "GGGGGGGGX       ",
    "GGGGGGGGGX      ",
    "GGGGGGGGGGX     ",
    "GGGGGGGGGGGX    ",
    "GGGGGGGGGGGGX   ",
    "GGGGGGGGGGGGGX  ",
    "GGGGGGGGGGGGGGX ",
    "GGGGGGGGGGGGGGGX",
    " GGGGGGGGGGGGGG ",
    "  GGGGGGGGGGGG  ",
    "   GGGGGGGGGG   ",
]

# ── Flag Base (16x16) ───────────────────────────────────────────────
# Brown/gold block at base of flagpole

FLAG_BASE: list[str] = [
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
    "BBBBBBBBBBBBBBBB",
]
