from __future__ import annotations

import pygame

from src.animation.animator import Animator
from src.physics.constants import TILE_SIZE
from src.physics.collision import resolve_x, resolve_y


class Fireball:
    WIDTH = 8
    HEIGHT = 8
    SPEED = 4.0
    BOUNCE_VY = -3.0

    def __init__(self, x: float, y: float, direction: int):
        self.x = x
        self.y = y
        self.vx = Fireball.SPEED * direction
        self.vy = 0.0
        self.active = True
        self.bounces = 0
        self.animator = self._create_animator()

    def _create_animator(self) -> Animator:
        from src.sprites.entity_factory import create_fireball_animator
        return create_fireball_animator()

    @property
    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.WIDTH, self.HEIGHT)

    def update(self, tile_map: list[str], tile_legend: dict[str, str], dt: float = 1/60) -> None:
        self.animator.update(dt)

        if not self.active:
            return

        self.vy += 0.2
        if self.vy > 4.0:
            self.vy = 4.0

        self.x += self.vx
        rect = resolve_x(self.rect, tile_map, tile_legend)
        if rect[0] != self.x:
            self.active = False
            return
        self.x = rect[0]

        self.y += self.vy
        result = resolve_y(self.rect, tile_map, tile_legend)
        self.x, self.y = result[0], result[1]
        if result[4]:
            self.vy = Fireball.BOUNCE_VY
            self.bounces += 1
            if self.bounces > 3:
                self.active = False

    def get_sprite(self) -> pygame.Surface:
        return self.animator.get_current_frame()
