BLACK = (0, 0, 0)
WHITE = (252, 252, 252)
RED = (184, 32, 32)
DARK_RED = (136, 0, 0)
SKIN = (248, 184, 120)
DARK_SKIN = (200, 120, 80)
BROWN = (120, 56, 32)
DARK_BROWN = (72, 32, 16)
TAN = (168, 96, 48)
GREEN = (0, 144, 0)
DARK_GREEN = (0, 88, 0)
LIGHT_GREEN = (56, 200, 56)
YELLOW = (252, 252, 0)
GOLD = (224, 168, 0)
ORANGE = (216, 88, 0)
SKY_BLUE = (104, 136, 252)
DARK_BLUE = (0, 40, 120)
LIGHT_BLUE = (104, 200, 252)
GRAY = (124, 124, 124)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (192, 192, 192)

NES_PALETTE: dict[str, tuple[int, int, int]] = {
    "K": BLACK,
    "W": WHITE,
    "R": RED,
    "r": DARK_RED,
    "S": SKIN,
    "s": DARK_SKIN,
    "B": BROWN,
    "b": DARK_BROWN,
    "T": TAN,
    "G": GREEN,
    "g": DARK_GREEN,
    "L": LIGHT_GREEN,
    "Y": YELLOW,
    "O": ORANGE,
    "A": GOLD,
    "X": GRAY,
    "x": DARK_GRAY,
    "M": LIGHT_GRAY,
}
