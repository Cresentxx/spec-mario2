from src.physics.constants import TILE_SIZE


class MovingPlatform:
    WIDTH = 48
    HEIGHT = 8

    def __init__(self, x: float, y: float, path_type: str, range_min: float, range_max: float, speed: float):
        self.x = x
        self.y = y
        self.path_type = path_type
        self.range_min = range_min
        self.range_max = range_max
        self.speed = speed
        self.direction = 1
        self._carrying_player = False

    @property
    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.WIDTH, self.HEIGHT)

    def update(self) -> None:
        if self.path_type == "horizontal":
            self.x += self.speed * self.direction
            if self.x >= self.range_max:
                self.x = self.range_max
                self.direction = -1
            elif self.x <= self.range_min:
                self.x = self.range_min
                self.direction = 1
        elif self.path_type == "vertical":
            self.y += self.speed * self.direction
            if self.y >= self.range_max:
                self.y = self.range_max
                self.direction = -1
            elif self.y <= self.range_min:
                self.y = self.range_min
                self.direction = 1

    @property
    def velocity_x(self) -> float:
        if self.path_type == "horizontal":
            return self.speed * self.direction
        return 0.0

    @property
    def velocity_y(self) -> float:
        if self.path_type == "vertical":
            return self.speed * self.direction
        return 0.0
