import pygame
from src.physics.constants import TILE_SIZE


class TileMap:
    def __init__(self, tile_data: list[str], tile_legend: dict[str, str]):
        self.rows = tile_data
        self.legend = tile_legend
        self.height = len(tile_data)
        self.width = len(tile_data[0]) if tile_data else 0
        self._cache: dict[str, pygame.Surface] = {}

    def get_tile_type(self, tile_x: int, tile_y: int) -> str:
        if tile_y < 0 or tile_y >= self.height:
            return "air"
        if tile_x < 0 or tile_x >= self.width:
            return "air"
        char = self.rows[tile_y][tile_x]
        return self.legend.get(char, "air")

    def is_solid(self, tile_x: int, tile_y: int) -> bool:
        tile_type = self.get_tile_type(tile_x, tile_y)
        return tile_type in (
            "ground", "brick", "question_block", "used_block", "hard_block",
            "pipe_top_left", "pipe_top_right", "pipe_body_left", "pipe_body_right",
        )

    @property
    def pixel_width(self) -> int:
        return self.width * TILE_SIZE

    def get_tile_char(self, tile_x: int, tile_y: int) -> str:
        if tile_y < 0 or tile_y >= self.height:
            return " "
        if tile_x < 0 or tile_x >= self.width:
            return " "
        return self.rows[tile_y][tile_x]

    def set_tile_char(self, tile_x: int, tile_y: int, char: str) -> None:
        if 0 <= tile_y < self.height and 0 <= tile_x < self.width:
            row = self.rows[tile_y]
            self.rows[tile_y] = row[:tile_x] + char + row[tile_x + 1 :]

    def render(self, renderer, camera_x: float, tile_surfaces: dict[str, pygame.Surface]) -> None:
        start_col = max(0, int(camera_x // TILE_SIZE))
        end_col = min(self.width, int((camera_x + 256) // TILE_SIZE) + 2)
        for ty in range(self.height):
            for tx in range(start_col, end_col):
                char = self.rows[ty][tx]
                if char == " ":
                    continue
                tile_type = self.legend.get(char, "air")
                surf = tile_surfaces.get(tile_type)
                if surf:
                    renderer.draw_tile(surf, tx, ty, camera_x)
