from __future__ import annotations

# Palette keys used in block sprites:
# K=black W=white Y=yellow T=tan B=brown X=gray x=dark_gray
# G=green g=dark_green R=red M=light_gray A=gold r=dark_red
# Space = transparent

# ── Ground Block (16x16) ─────────────────────────────────────────────
# Brown/tan brick pattern with mortar lines — offset brick rows

GROUND: list[str] = [
    "BBBBBBB TTTTT  T",
    "BBBBBBB TTTTT  T",
    "BBBBBBB TTTTT  T",
    "BBBBBBB TTTTT  T",
    "TTT  TTTTT  TTT ",
    "TTT  TTTTT  TTT ",
    "TTT  TTTTT  TTT ",
    "TTT  TTTTT  TTT ",
    "BBBBBBB TTTTT  T",
    "BBBBBBB TTTTT  T",
    "BBBBBBB TTTTT  T",
    "BBBBBBB TTTTT  T",
    "TTT  TTTTT  TTT ",
    "TTT  TTTTT  TTT ",
    "TTT  TTTTT  TTT ",
    "TTT  TTTTT  TTT ",
]


# ── Brick Block (16x16) ──────────────────────────────────────────────
# Red-brown brick with mortar lines, 2 rows of bricks visible

BRICK: list[str] = [
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "KKKKKKrKKKKKKrKK",
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "rKKKKKKrKKKKKKrK",
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "KKKKKKrKKKKKKrKK",
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrr",
    "rKKKKKKrKKKKKKrK",
]


# ── Question Block (16x16) ───────────────────────────────────────────
# Yellow block with a "?" drawn in darker pixels, border outline

QUESTION_BLOCK: list[str] = [
    "KKKKKKKKKKKKKKKK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYrrrYYYYYYYYK",
    "KYYYrrrYYYYYYYYK",
    "KYYYrrrYYYYYYYYK",
    "KYYYYYYrrrYYYYYK",
    "KYYYYYYYYYYrrYYK",
    "KYYYYYYYYYrrYYYK",
    "KYYYYYYYYrrYYYYK",
    "KYYYYYYYYrrYYYYK",
    "KYYYYYYYrrYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KKKKKKKKKKKKKKKK",
]


# ── Question Block Shimmer (16x16) ───────────────────────────────────
# Same as question block but with one highlight pixel shifted (frame 2)

QUESTION_BLOCK_SHIMMER: list[str] = [
    "KKKKKKKKKKKKKKKK",
    "KYYYYYYYYYYYYYYK",
    "KYYWYYYYYYYYYYYK",
    "KYYYrrrYYYYYYYYK",
    "KYYYrrrYYYYYYYYK",
    "KYYYrrrYYYYYYYYK",
    "KYYYYYYrrrYYYYYK",
    "KYYYYYYYYYYrrYYK",
    "KYYYYYYYYYrrYYYK",
    "KYYYYYYYYrrYYYYK",
    "KYYYYYYYYrrYYYYK",
    "KYYYYYYYrrYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KKKKKKKKKKKKKKKK",
]


# ── Used Block (16x16) ───────────────────────────────────────────────
# Dark gray flat block with slight border, looks hollow

USED_BLOCK: list[str] = [
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
]


# ── Hard Block (16x16) ───────────────────────────────────────────────
# Dark stone block with cross pattern (like castle blocks)

HARD_BLOCK: list[str] = [
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxKKxxxxKKxxxx",
    "xxxxKKxxxxKKxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxKKxxxxKKxxxx",
    "xxxxKKxxxxKKxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxx",
]


# ── Pipe Top Left (16x16) ────────────────────────────────────────────
# Green pipe top-left corner with lip

PIPE_TOP_LEFT: list[str] = [
    "GGGGGGGGGGGG    ",
    "GGGGGGGGGGGG    ",
    "GGGGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
    "GggGGGGGGGGG    ",
]


# ── Pipe Top Right (16x16) ───────────────────────────────────────────
# Green pipe top-right corner with lip

PIPE_TOP_RIGHT: list[str] = [
    "    GGGGGGGGGGGG",
    "    GGGGGGGGGGGG",
    "    GGGGGGGGGGGG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
    "    GGGGGGggGGgG",
]


# ── Pipe Body Left (16x16) ───────────────────────────────────────────
# Green pipe body left with highlight stripe

PIPE_BODY_LEFT: list[str] = [
    "GGGGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GggGGGGG        ",
    "GGGGGGGG        ",
]


# ── Pipe Body Right (16x16) ──────────────────────────────────────────
# Green pipe body right with darker shade

PIPE_BODY_RIGHT: list[str] = [
    "        GGGGGGGG",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGggGGg",
    "        GGGGGGGG",
]


# ── Flagpole Segment (8x16) ──────────────────────────────────────────
# Gray pole segment, centered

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


# ── Flagpole Top (8x8) ───────────────────────────────────────────────
# Gold ball on top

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


# ── Flag (16x16) ─────────────────────────────────────────────────────
# Green triangular flag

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


# ── Flag Base (16x16) ────────────────────────────────────────────────
# Brown base block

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
