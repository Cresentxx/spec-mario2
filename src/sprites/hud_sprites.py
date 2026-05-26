from __future__ import annotations

# Palette keys used in HUD sprites:
# K=black W=white R=red S=skin B=brown T=tan G=green g=dark_green
# L=light_green Y=yellow O=orange A=gold X=gray x=dark_gray
# M=light_gray b=dark_brown s=dark_skin r=dark_red
# Space = transparent

# ── Digits (8x8 each) ───────────────────────────────────────────────
# White pixel-font digits on transparent background, NES style

DIGIT_0: list[str] = [
    "  WWWW  ",
    " W    W ",
    "W      W",
    "W      W",
    "W      W",
    "W      W",
    " W    W ",
    "  WWWW  ",
]

DIGIT_1: list[str] = [
    "   W    ",
    "  WW    ",
    " W W    ",
    "   W    ",
    "   W    ",
    "   W    ",
    "   W    ",
    " WWWWWW ",
]

DIGIT_2: list[str] = [
    "  WWWW  ",
    " W    W ",
    "      W ",
    "     W  ",
    "   W    ",
    "  W     ",
    " W      ",
    "WWWWWWWW",
]

DIGIT_3: list[str] = [
    "  WWWW  ",
    " W    W ",
    "      W ",
    "    WW  ",
    "      W ",
    "      W ",
    " W    W ",
    "  WWWW  ",
]

DIGIT_4: list[str] = [
    "     W  ",
    "    WW  ",
    "   W W  ",
    "  W  W  ",
    "WWWWWWWW",
    "     W  ",
    "     W  ",
    "     W  ",
]

DIGIT_5: list[str] = [
    "WWWWWWWW",
    "W       ",
    "W       ",
    "WWWWWW  ",
    "      W ",
    "      W ",
    " W    W ",
    "  WWWW  ",
]

DIGIT_6: list[str] = [
    "  WWWW  ",
    " W    W ",
    "W       ",
    "WWWWWW  ",
    "W      W",
    "W      W",
    " W    W ",
    "  WWWW  ",
]

DIGIT_7: list[str] = [
    "WWWWWWWW",
    "      W ",
    "     W  ",
    "    W   ",
    "   W    ",
    "   W    ",
    "   W    ",
    "   W    ",
]

DIGIT_8: list[str] = [
    "  WWWW  ",
    " W    W ",
    "W      W",
    "  WWWW  ",
    "W      W",
    "W      W",
    " W    W ",
    "  WWWW  ",
]

DIGIT_9: list[str] = [
    "  WWWW  ",
    " W    W ",
    "W      W",
    " WWWWWW ",
    "      W ",
    "      W ",
    " W    W ",
    "  WWWW  ",
]

DIGITS: list[list[str]] = [
    DIGIT_0, DIGIT_1, DIGIT_2, DIGIT_3, DIGIT_4,
    DIGIT_5, DIGIT_6, DIGIT_7, DIGIT_8, DIGIT_9,
]


# ── Coin Icon Frames (8x8 each) ────────────────────────────────────
# Golden coin icon for HUD display, 2 animation frames

COIN_ICON: list[str] = [
    "  AAAA  ",
    " AAAAAA ",
    "AA YY AA",
    "AA YY AA",
    "AA YY AA",
    "AA YY AA",
    " AAAAAA ",
    "  AAAA  ",
]

COIN_ICON_2: list[str] = [
    "   AA   ",
    "  AAAA  ",
    " AAYYAA ",
    " AAYYAA ",
    " AAYYAA ",
    " AAYYAA ",
    "  AAAA  ",
    "   AA   ",
]

COIN_ICON_FRAMES: list[list[str]] = [COIN_ICON, COIN_ICON_2]


# ── Text Banners ────────────────────────────────────────────────────
# Each character is exactly 8 pixels wide in the strip.
# 7 pixels for the glyph + 1 pixel space separator (except last char
# which uses all 8 pixels for the glyph).
# Total width = num_chars * 8 pixels.

# ── Text: MARIO (40x8) ──────────────────────────────────────────────
# M       A       R       I       O
# 5 chars x 8px each = 40px wide

TEXT_MARIO: list[str] = [
    "W     W   WW  W WWWWW W   WWWW   WWWW   ",
    "WW   WW  W  W W W    WW    W    W    W  ",
    "W W W W W    WW W    WW    W    W    W  ",
    "W  W  W W    WW WWWWW W    W    W    W  ",
    "W     W WWWWWWW W  W       W    W    W  ",
    "W     W W    WW W   W      W    W    W  ",
    "W     W W    WW W    W     W    W    W  ",
    "W     W W    WW W     W   WWWW   WWWW   ",
]


# ── Text: WORLD (40x8) ──────────────────────────────────────────────
# W       O       R       L       D
# 5 chars x 8px each = 40px wide

TEXT_WORLD: list[str] = [
    "W     W  WWWW   WWWWW W W       WWWW  W ",
    "W     W W    W  W    WW W       W   WW  ",
    "W     W W    W  W    WW W       W    W  ",
    "W  W  W W    W  WWWWW W W       W    W  ",
    "W  W  W W    W  W  W    W       W    W  ",
    "WW W WW W    W  W   W   W       W    W  ",
    "WW   WW W    W  W    W  W       W   WW  ",
    " W   W   WWWW   W     W WWWWWWW WWWW  W ",
]


# ── Text: TIME (32x8) ──────────────────────────────────────────────
# T       I       M       E
# 4 chars x 8px each = 32px wide

TEXT_TIME: list[str] = [
    "WWWWWWW   WWWW  W     W WWWWWWW ",
    "   W       W    WW   WW W       ",
    "   W       W    W W W W W       ",
    "   W       W    W  W  W WWWWW   ",
    "   W       W    W     W W       ",
    "   W       W    W     W W       ",
    "   W       W    W     W W       ",
    "   W      WWWW  W     W WWWWWWW ",
]


# ── Text: GAME OVER (72x8) ──────────────────────────────────────────
# G       A       M       E       (space) O       V       E       R
# 9 chars x 8px each = 72px wide

TEXT_GAME_OVER: list[str] = [
    " WWWW     WW  W W     W WWWWWWW          WWWW   W     W WWWWWWW WWWWW W ",
    "W    W   W  W W WW   WW W               W    W  W     W W       W    WW ",
    "W       W    WW W W W W W               W    W   W   W  W       W    WW ",
    "W  WWWW W    WW W  W  W WWWWW           W    W   W   W  WWWWW   WWWWW W ",
    "W    W  WWWWWWW W     W W               W    W    W W   W       W  W    ",
    "W    W  W    WW W     W W               W    W    W W   W       W   W   ",
    "W    W  W    WW W     W W               W    W     W    W       W    W  ",
    " WWWW   W    WW W     W WWWWWWW          WWWW      W    WWWWWWW W     W ",
]


# ── Text: × (multiplication symbol) (8x8) ──────────────────────────
# Small "x" / multiplication symbol for score display

TEXT_X: list[str] = [
    "        ",
    "        ",
    "W    W  ",
    " W  W   ",
    "  WW    ",
    " W  W   ",
    "W    W  ",
    "        ",
]
