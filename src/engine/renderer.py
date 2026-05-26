import pygame
from src.physics.constants import TILE_SIZE

NES_WIDTH = 256
NES_HEIGHT = 240


class Renderer:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.scale_x = screen.get_width() / NES_WIDTH
        self.scale_y = screen.get_height() / NES_HEIGHT
        self.buffer = pygame.Surface((NES_WIDTH, NES_HEIGHT))

    def clear(self, color: tuple[int, int, int] = (0, 0, 0)) -> None:
        self.buffer.fill(color)

    def draw_sprite(self, surface: pygame.Surface, x: float, y: float, camera_x: float = 0) -> None:
        draw_x = x - camera_x
        draw_y = y
        self.buffer.blit(surface, (int(draw_x), int(draw_y)))

    def draw_tile(self, surface: pygame.Surface, tile_x: int, tile_y: int, camera_x: float = 0) -> None:
        draw_x = tile_x * TILE_SIZE - camera_x
        draw_y = tile_y * TILE_SIZE
        self.buffer.blit(surface, (int(draw_x), int(draw_y)))

    def flip(self) -> None:
        scaled = pygame.transform.scale(self.buffer, self.screen.get_size())
        self.screen.blit(scaled, (0, 0))
        pygame.display.flip()
