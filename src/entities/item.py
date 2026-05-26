from __future__ import annotations

from enum import Enum

import pygame

from src.animation.animator import Animator
from src.physics.constants import TILE_SIZE
from src.physics.collision import resolve_x, resolve_y
from src.sprites.helpers import flip_sprite


MUSHROOM_SPEED = 1.0
STAR_SPEED = 1.5


class ItemType(Enum):
    SUPER_MUSHROOM = "super_mushroom"
    FIRE_FLOWER = "fire_flower"
    COIN = "coin"
    STAR = "star"
    ONE_UP_MUSHROOM = "one_up_mushroom"


class Item:
    WIDTH = 16
    HEIGHT = 16

    def __init__(self, x: float, y: float, item_type: ItemType):
        self.x = x
        self.y = y
        self.item_type = item_type
        self.vx = 0.0
        self.vy = 0.0
        self.active = True
        self.emerging = False
        self.emerge_target_y: float = y - TILE_SIZE
        self.collected = False
        self.animator = self._create_animator()

    def _create_animator(self) -> Animator:
        from src.sprites.entity_factory import create_item_animator
        return create_item_animator(self.item_type)

    @property
    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.WIDTH, self.HEIGHT)

    def start_emerge(self) -> None:
        self.emerging = True
        if self.item_type in (ItemType.SUPER_MUSHROOM, ItemType.ONE_UP_MUSHROOM):
            self.vy = -1.0
        elif self.item_type == ItemType.FIRE_FLOWER:
            self.vy = -1.0
        elif self.item_type == ItemType.STAR:
            self.vy = -5.0

    def update(self, tile_map: list[str], tile_legend: dict[str, str], dt: float = 1/60) -> None:
        self.animator.update(dt)

        if not self.active:
            return

        if self.emerging:
            self.y += self.vy
            self.animator.state = "spawning"
            if self.y <= self.emerge_target_y:
                self.y = self.emerge_target_y
                self.emerging = False
                self.animator.state = "active"
                if self.item_type in (ItemType.SUPER_MUSHROOM, ItemType.ONE_UP_MUSHROOM):
                    self.vx = MUSHROOM_SPEED
                elif self.item_type == ItemType.STAR:
                    self.vx = STAR_SPEED
                    self.vy = 0
            return

        self.animator.state = "active"

        if self.item_type == ItemType.COIN:
            return

        if self.item_type == ItemType.FIRE_FLOWER:
            return

        self.vy += 0.4
        if self.vy > 4.0:
            self.vy = 4.0

        self.x += self.vx
        rect = resolve_x(self.rect, tile_map, tile_legend)
        if rect[0] != self.x:
            self.vx = -self.vx
        self.x = rect[0]

        self.y += self.vy
        result = resolve_y(self.rect, tile_map, tile_legend)
        self.x, self.y = result[0], result[1]

        if self.item_type == ItemType.STAR and result[4]:
            self.vy = -4.0

    def collect(self) -> None:
        self.active = False
        self.collected = True

    def get_sprite(self) -> pygame.Surface:
        return self.animator.get_current_frame()
