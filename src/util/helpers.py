from src.physics.constants import TILE_SIZE


class Vector2D:
    def __init__(self, x: float = 0.0, y: float = 0.0):
        self.x = x
        self.y = y

    def __add__(self, other: "Vector2D") -> "Vector2D":
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2D") -> "Vector2D":
        return Vector2D(self.x - other.x, self.y - other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.x == other.x and self.y == other.y


def grid_to_world(tile_x: int, tile_y: int) -> tuple[float, float]:
    return (tile_x * TILE_SIZE, tile_y * TILE_SIZE)


def world_to_grid(world_x: float, world_y: float) -> tuple[int, int]:
    return (int(world_x // TILE_SIZE), int(world_y // TILE_SIZE))
