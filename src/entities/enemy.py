from __future__ import annotations

from enum import Enum

import pygame

from src.animation.animator import Animator
from src.physics.constants import TILE_SIZE, MAX_WALK_SPEED
from src.physics.collision import resolve_x, resolve_y
from src.sprites.helpers import flip_sprite


GOOMBA_SPEED = 0.5
KOOPA_SPEED = 0.5
PIRANHA_CYCLE_FRAMES = 120


class GoombaState(Enum):
    WALKING = "walking"
    SQUISHED = "squished"
    FALLING = "falling"


class KoopaState(Enum):
    WALKING = "walking"
    SHELL_IDLE = "shell_idle"
    SHELL_MOVING = "shell_moving"


class PiranhaState(Enum):
    HIDDEN = "hidden"
    EMERGING = "emerging"
    VISIBLE = "visible"
    RETREATING = "retreating"


class Goomba:
    WIDTH = 16
    HEIGHT = 16

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.vx = -GOOMBA_SPEED
        self.vy = 0.0
        self.state = GoombaState.WALKING
        self.active = True
        self.death_timer = 0
        self.facing = -1
        self.animator = self._create_animator()

    def _create_animator(self) -> Animator:
        from src.sprites.entity_factory import create_goomba_animator
        return create_goomba_animator()

    @property
    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.WIDTH, self.HEIGHT)

    def update(self, tile_map: list[str], tile_legend: dict[str, str], dt: float = 1/60) -> None:
        self.animator.update(dt)

        if self.state == GoombaState.SQUISHED:
            self.death_timer -= 1
            if self.death_timer <= 0:
                self.active = False
            return

        self.vy += 0.4
        if self.vy > MAX_WALK_SPEED * 3:
            self.vy = MAX_WALK_SPEED * 3

        self.x += self.vx
        rect = resolve_x(self.rect, tile_map, tile_legend)
        if rect[0] != self.x:
            self.vx = -self.vx
            self.facing = 1 if self.vx > 0 else -1
        self.x = rect[0]

        self.y += self.vy
        result = resolve_y(self.rect, tile_map, tile_legend)
        self.x, self.y = result[0], result[1]

        self._update_animation_state()

    def _update_animation_state(self) -> None:
        if self.state == GoombaState.SQUISHED:
            self.animator.state = "squished"
        else:
            self.animator.state = "walking"

    def stomp(self) -> None:
        self.state = GoombaState.SQUISHED
        self.death_timer = 30
        self.vx = 0

    def get_sprite(self) -> pygame.Surface:
        frame = self.animator.get_current_frame()
        if self.facing < 0:
            frame = flip_sprite(frame)
        return frame


class KoopaTroopa:
    WIDTH = 16
    HEIGHT = 24

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.vx = -KOOPA_SPEED
        self.vy = 0.0
        self.state = KoopaState.WALKING
        self.active = True
        self.death_timer = 0
        self.facing = -1
        self.animator = self._create_animator()

    def _create_animator(self) -> Animator:
        from src.sprites.entity_factory import create_koopa_animator
        return create_koopa_animator()

    @property
    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.WIDTH, self.HEIGHT)

    @property
    def shell_moving(self) -> bool:
        return self.state == KoopaState.SHELL_MOVING

    def update(self, tile_map: list[str], tile_legend: dict[str, str], dt: float = 1/60) -> None:
        self.animator.update(dt)

        self.vy += 0.4
        if self.vy > MAX_WALK_SPEED * 3:
            self.vy = MAX_WALK_SPEED * 3

        if self.state in (KoopaState.WALKING, KoopaState.SHELL_MOVING):
            speed = 4.0 if self.state == KoopaState.SHELL_MOVING else KOOPA_SPEED
            self.x += self.vx
            rect = resolve_x(self.rect, tile_map, tile_legend)
            if rect[0] != self.x:
                self.vx = -self.vx
                self.facing = 1 if self.vx > 0 else -1
            self.x = rect[0]

        self.y += self.vy
        result = resolve_y(self.rect, tile_map, tile_legend)
        self.x, self.y = result[0], result[1]

        self._update_animation_state()

    def _update_animation_state(self) -> None:
        if self.state == KoopaState.WALKING:
            self.animator.state = "walking"
        elif self.state == KoopaState.SHELL_IDLE:
            self.animator.state = "shell_idle"
        elif self.state == KoopaState.SHELL_MOVING:
            self.animator.state = "shell_moving"

    def stomp(self) -> None:
        if self.state == KoopaState.WALKING:
            self.state = KoopaState.SHELL_IDLE
            self.vx = 0
        elif self.state == KoopaState.SHELL_MOVING:
            self.state = KoopaState.SHELL_IDLE
            self.vx = 0

    def kick(self, direction: int) -> None:
        if self.state == KoopaState.SHELL_IDLE:
            self.state = KoopaState.SHELL_MOVING
            self.vx = 4.0 * direction
            self.facing = direction

    def get_sprite(self) -> pygame.Surface:
        frame = self.animator.get_current_frame()
        if self.facing < 0:
            frame = flip_sprite(frame)
        return frame


class PiranhaPlant:
    WIDTH = 16
    HEIGHT = 24

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.base_y = y
        self.state = PiranhaState.HIDDEN
        self.active = True
        self.timer = 0
        self.facing = -1
        self.emerge_offset = 0.0
        self.animator = self._create_animator()

    def _create_animator(self) -> Animator:
        from src.sprites.entity_factory import create_piranha_animator
        return create_piranha_animator()

    @property
    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.WIDTH, self.HEIGHT)

    def update(self, tile_map: list[str] = None, tile_legend: dict[str, str] = None, dt: float = 1/60) -> None:
        self.animator.update(dt)

        self.timer += 1
        if self.state == PiranhaState.HIDDEN:
            if self.timer >= PIRANHA_CYCLE_FRAMES:
                self.state = PiranhaState.EMERGING
                self.timer = 0
        elif self.state == PiranhaState.EMERGING:
            self.emerge_offset += 1.0
            self.y = self.base_y - self.emerge_offset
            if self.emerge_offset >= self.HEIGHT:
                self.state = PiranhaState.VISIBLE
                self.timer = 0
        elif self.state == PiranhaState.VISIBLE:
            if self.timer >= PIRANHA_CYCLE_FRAMES:
                self.state = PiranhaState.RETREATING
                self.timer = 0
        elif self.state == PiranhaState.RETREATING:
            self.emerge_offset -= 1.0
            self.y = self.base_y - self.emerge_offset
            if self.emerge_offset <= 0:
                self.state = PiranhaState.HIDDEN
                self.timer = 0
                self.y = self.base_y

        self._update_animation_state()

    def _update_animation_state(self) -> None:
        if self.state in (PiranhaState.EMERGING, PiranhaState.VISIBLE, PiranhaState.RETREATING):
            self.animator.state = "visible"
        elif self.state == PiranhaState.HIDDEN:
            self.animator.state = "hidden"

    def get_sprite(self) -> pygame.Surface:
        if self.state == PiranhaState.HIDDEN:
            return None
        return self.animator.get_current_frame()

    def stomp(self) -> None:
        self.active = False
