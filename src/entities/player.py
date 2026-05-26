from enum import Enum

import pygame

from src.animation.animator import Animator
from src.physics.constants import (
    TILE_SIZE,
    JUMP_VELOCITY_SLOW,
    MAX_FALL_SPEED,
    JUMP_GRAVITY_THRESHOLD,
    GRAVITY_LOW,
    GRAVITY_HIGH,
)
from src.physics.movement import apply_horizontal_movement, apply_gravity, get_jump_velocity
from src.physics.collision import resolve_x, resolve_y
from src.sprites.entity_factory import create_player_animator
from src.sprites.helpers import flip_sprite


class PowerState(Enum):
    SMALL = "small"
    SUPER = "super"
    FIRE = "fire"
    DEAD = "dead"


class Player:
    WIDTH = 16

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = 0.0
        self.power_state = PowerState.SMALL
        self.facing = 1
        self.grounded = False
        self.invincible = False
        self.invincible_timer = 0
        self.alive = True
        self.flagpole_sliding = False
        self.score = 0
        self.coins = 0
        self._jump_held = False
        self._was_grounded = False
        self.checkpoint_x: float | None = None
        self.checkpoint_y: float | None = None
        self.animator = create_player_animator(PowerState.SMALL)
        self._last_power_state = PowerState.SMALL

    @property
    def height(self) -> int:
        if self.power_state in (PowerState.SUPER, PowerState.FIRE):
            return 32
        return 16

    @property
    def rect(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.WIDTH, self.height)

    def update(self, direction: int, running: bool, jump_held: bool, jump_pressed: bool,
               tile_map: list[str], tile_legend: dict[str, str], dt: float = 1/60) -> None:
        if not self.alive or self.flagpole_sliding:
            self._update_animation_state()
            self.animator.update(dt)
            return

        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False

        self._check_power_state_change()

        self.vx = apply_horizontal_movement(self.vx, direction, running)

        if jump_pressed and self.grounded:
            self.vy = get_jump_velocity(running)
            self.grounded = False
            self._jump_held = True

        if not jump_held:
            self._jump_held = False

        self.vy = apply_gravity(self.vy, self._jump_held and self.vy < 0)

        self.x += self.vx
        rect = resolve_x(self.rect, tile_map, tile_legend)
        self.x = rect[0]

        self.y += self.vy
        rect, grounded = resolve_y(self.rect, tile_map, tile_legend)[0:4], resolve_y(self.rect, tile_map, tile_legend)[4]
        self.x, self.y = rect[0], rect[1]
        self.grounded = grounded

        if direction != 0:
            self.facing = direction

        if self.y > len(tile_map) * TILE_SIZE:
            self.die()

        self._update_animation_state()
        self.animator.update(dt)

    def _update_animation_state(self) -> None:
        if not self.alive:
            self.animator.state = "death"
        elif self.flagpole_sliding:
            self.animator.state = "flagpole"
        elif not self.grounded:
            self.animator.state = "jump"
        elif abs(self.vx) > 0.1:
            self.animator.state = "run"
        else:
            self.animator.state = "idle"

    def _check_power_state_change(self) -> None:
        if self.power_state != self._last_power_state:
            self.animator = create_player_animator(self.power_state)
            self._last_power_state = self.power_state

    def get_sprite(self) -> pygame.Surface:
        frame = self.animator.get_current_frame()
        if self.facing < 0:
            frame = flip_sprite(frame)
        if self.invincible and self.invincible_timer % 4 < 2:
            return None
        return frame

    _POWER_ORDER = {PowerState.SMALL: 0, PowerState.SUPER: 1, PowerState.FIRE: 2, PowerState.DEAD: -1}

    def power_up(self, new_state: PowerState) -> None:
        if new_state == PowerState.SUPER and self._POWER_ORDER[self.power_state] < 1:
            self.power_state = new_state
        elif new_state == PowerState.FIRE and self._POWER_ORDER[self.power_state] < 2:
            self.power_state = new_state

    def take_damage(self) -> None:
        if self.invincible:
            return
        if self.power_state == PowerState.SMALL:
            self.die()
        elif self.power_state == PowerState.FIRE:
            self.power_state = PowerState.SUPER
            self._start_invincibility()
        elif self.power_state == PowerState.SUPER:
            self.power_state = PowerState.SMALL
            self._start_invincibility()

    def die(self) -> None:
        self.power_state = PowerState.DEAD
        self.alive = False
        self.vy = JUMP_VELOCITY_SLOW

    def _start_invincibility(self) -> None:
        self.invincible = True
        self.invincible_timer = 120

    def activate_checkpoint(self, x: float, y: float) -> None:
        self.checkpoint_x = x
        self.checkpoint_y = y

    def respawn(self) -> None:
        if self.checkpoint_x is not None:
            self.x = self.checkpoint_x
            self.y = self.checkpoint_y
        self.vx = 0.0
        self.vy = 0.0
        self.power_state = PowerState.SMALL
        self.alive = True
        self.invincible = True
        self.invincible_timer = 120
        self.grounded = False
        self.animator = create_player_animator(PowerState.SMALL)
        self._last_power_state = PowerState.SMALL

    def start_flagpole(self) -> None:
        self.flagpole_sliding = True
        self.vx = 0.0
        self.vy = 2.0
