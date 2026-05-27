from __future__ import annotations

import pygame

from src.sprites.sprite_generator import SpriteGenerator
from src.sprites.hud_sprites import (
    DIGITS,
    COIN_ICON_FRAMES,
    TEXT_MARIO,
    TEXT_WORLD,
    TEXT_TIME,
    TEXT_X,
)


class HUD:
    def __init__(self):
        self._gen = SpriteGenerator()
        self._digit_surfaces = [self._gen.create_frame(d) for d in DIGITS]
        self._coin_frames = [self._gen.create_frame(f) for f in COIN_ICON_FRAMES]
        self._coin_index = 0
        self._coin_timer = 0.0
        self._text_mario = self._gen.create_frame(TEXT_MARIO)
        self._text_world = self._gen.create_frame(TEXT_WORLD)
        self._text_time = self._gen.create_frame(TEXT_TIME)
        self._text_x = self._gen.create_frame(TEXT_X)

    def render(self, surface: pygame.Surface, score: int, coins: int, world: str, timer: int, lives: int, dt: float = 1/60) -> None:
        self._coin_timer += dt
        if self._coin_timer >= 0.3:
            self._coin_timer = 0.0
            self._coin_index = (self._coin_index + 1) % len(self._coin_frames)

        y = 2

        # MARIO + score (left)
        surface.blit(self._text_mario, (16, y))
        self._draw_number(surface, score, 6, 16, y + 10)

        # Coin icon + x + coin count
        surface.blit(self._coin_frames[self._coin_index], (72, y + 10))
        surface.blit(self._text_x, (80, y + 10))
        self._draw_number(surface, coins, 2, 88, y + 10)

        # WORLD + world number (center-right)
        surface.blit(self._text_world, (128, y))
        self._draw_world_text(surface, world, 136, y + 10)

        # x + lives (right of WORLD)
        surface.blit(self._text_x, (168, y + 10))
        self._draw_number(surface, lives, 2, 176, y + 10)

        # TIME + timer (far right)
        surface.blit(self._text_time, (208, y))
        self._draw_number(surface, timer, 3, 212, y + 10)

    def _draw_number(self, surface: pygame.Surface, value: int, digits: int, x: int, y: int) -> None:
        text = f"{value:0{digits}d}"
        for i, ch in enumerate(text):
            digit = int(ch)
            surface.blit(self._digit_surfaces[digit], (x + i * 8, y))

    def _draw_world_text(self, surface: pygame.Surface, world: str, x: int, y: int) -> None:
        for i, ch in enumerate(world):
            if ch == '-':
                digit = -1
            elif ch.isdigit():
                digit = int(ch)
            else:
                digit = -1
            if digit >= 0:
                surface.blit(self._digit_surfaces[digit], (x + i * 8, y))
