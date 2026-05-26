import pygame
from src.util.asset_loader import resolve_path


class SpriteSheet:
    def __init__(self, file_path: str, tile_width: int = 16, tile_height: int = 16):
        full_path = resolve_path(file_path)
        self.sheet = pygame.image.load(full_path).convert_alpha()
        self.tile_width = tile_width
        self.tile_height = tile_height

    def get_frame(self, x: int, y: int, width: int | None = None, height: int | None = None) -> pygame.Surface:
        w = width or self.tile_width
        h = height or self.tile_height
        rect = pygame.Rect(x * w, y * h, w, h)
        return self.sheet.subsurface(rect)

    def get_frames_row(self, y: int, count: int, width: int | None = None, height: int | None = None) -> list[pygame.Surface]:
        w = width or self.tile_width
        return [self.get_frame(i, y, w, height) for i in range(count)]
