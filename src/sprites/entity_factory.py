from __future__ import annotations

import pygame

from src.animation.animator import Animator
from src.sprites.palette import NES_PALETTE
from src.sprites.sprite_generator import SpriteGenerator
from src.sprites.mario_sprites import (
    MARIO_SMALL_IDLE,
    MARIO_SMALL_RUN_FRAMES,
    MARIO_SMALL_JUMP,
    MARIO_SMALL_DEATH,
    MARIO_SMALL_FLAGPOLE,
    MARIO_SUPER_IDLE,
    MARIO_SUPER_RUN_FRAMES,
    MARIO_SUPER_JUMP,
    MARIO_SUPER_FLAGPOLE,
)


def create_player_animator(power_state) -> Animator:
    from src.entities.player import PowerState
    if power_state == PowerState.SMALL:
        return _create_small_mario()
    elif power_state == PowerState.SUPER:
        return _create_super_mario()
    elif power_state == PowerState.FIRE:
        return _create_fire_mario()
    return _create_small_mario()


def _create_small_mario() -> Animator:
    gen = SpriteGenerator()
    state_frames = {
        "idle": [gen.create_frame(MARIO_SMALL_IDLE)],
        "run": [gen.create_frame(g) for g in MARIO_SMALL_RUN_FRAMES],
        "jump": [gen.create_frame(MARIO_SMALL_JUMP)],
        "death": [gen.create_frame(MARIO_SMALL_DEATH)],
        "flagpole": [gen.create_frame(MARIO_SMALL_FLAGPOLE)],
    }
    animator = Animator(state_frames, frame_duration=0.1)
    animator.configure_state("idle", frame_duration=0.25, looping=True)
    animator.configure_state("run", frame_duration=0.08, looping=True)
    animator.configure_state("jump", frame_duration=0.1, looping=False)
    animator.configure_state("death", frame_duration=0.15, looping=False)
    animator.configure_state("flagpole", frame_duration=0.1, looping=False)
    return animator


def _create_super_mario() -> Animator:
    gen = SpriteGenerator()
    state_frames = {
        "idle": [gen.create_frame(MARIO_SUPER_IDLE)],
        "run": [gen.create_frame(g) for g in MARIO_SUPER_RUN_FRAMES],
        "jump": [gen.create_frame(MARIO_SUPER_JUMP)],
        "death": [gen.create_frame(MARIO_SMALL_DEATH)],
        "flagpole": [gen.create_frame(MARIO_SUPER_FLAGPOLE)],
    }
    animator = Animator(state_frames, frame_duration=0.1)
    animator.configure_state("idle", frame_duration=0.25, looping=True)
    animator.configure_state("run", frame_duration=0.08, looping=True)
    animator.configure_state("jump", frame_duration=0.1, looping=False)
    animator.configure_state("death", frame_duration=0.15, looping=False)
    animator.configure_state("flagpole", frame_duration=0.1, looping=False)
    return animator


def _create_fire_mario() -> Animator:
    fire_palette = dict(NES_PALETTE)
    fire_palette["R"] = (252, 252, 252)
    fire_palette["W"] = (184, 32, 32)
    gen = SpriteGenerator(fire_palette)
    state_frames = {
        "idle": [gen.create_frame(MARIO_SUPER_IDLE)],
        "run": [gen.create_frame(g) for g in MARIO_SUPER_RUN_FRAMES],
        "jump": [gen.create_frame(MARIO_SUPER_JUMP)],
        "death": [gen.create_frame(MARIO_SMALL_DEATH)],
        "flagpole": [gen.create_frame(MARIO_SUPER_FLAGPOLE)],
    }
    animator = Animator(state_frames, frame_duration=0.1)
    animator.configure_state("idle", frame_duration=0.25, looping=True)
    animator.configure_state("run", frame_duration=0.08, looping=True)
    animator.configure_state("jump", frame_duration=0.1, looping=False)
    animator.configure_state("death", frame_duration=0.15, looping=False)
    animator.configure_state("flagpole", frame_duration=0.1, looping=False)
    return animator


def create_goomba_animator() -> Animator:
    from src.sprites.enemy_sprites import GOOMBA_WALK_FRAMES, GOOMBA_SQUISHED
    gen = SpriteGenerator()
    state_frames = {
        "walking": [gen.create_frame(g) for g in GOOMBA_WALK_FRAMES],
        "squished": [gen.create_frame(GOOMBA_SQUISHED)],
    }
    animator = Animator(state_frames, frame_duration=0.12)
    animator.configure_state("walking", frame_duration=0.12, looping=True)
    animator.configure_state("squished", frame_duration=0.3, looping=False)
    return animator


def create_koopa_animator() -> Animator:
    from src.sprites.enemy_sprites import KOOPA_WALK_FRAMES, KOOPA_SHELL, KOOPA_SHELL_MOVING
    gen = SpriteGenerator()
    state_frames = {
        "walking": [gen.create_frame(g) for g in KOOPA_WALK_FRAMES],
        "shell_idle": [gen.create_frame(KOOPA_SHELL)],
        "shell_moving": [gen.create_frame(KOOPA_SHELL_MOVING)],
    }
    animator = Animator(state_frames, frame_duration=0.12)
    animator.configure_state("walking", frame_duration=0.12, looping=True)
    animator.configure_state("shell_idle", frame_duration=0.1, looping=False)
    animator.configure_state("shell_moving", frame_duration=0.08, looping=False)
    return animator


def create_piranha_animator() -> Animator:
    from src.sprites.enemy_sprites import PIRANHA_FRAMES
    gen = SpriteGenerator()
    state_frames = {
        "visible": [gen.create_frame(g) for g in PIRANHA_FRAMES],
        "hidden": [pygame.Surface((1, 1), pygame.SRCALPHA)],
    }
    animator = Animator(state_frames, frame_duration=0.2)
    animator.configure_state("visible", frame_duration=0.3, looping=True)
    return animator


def create_item_animator(item_type) -> Animator:
    from src.entities.item import ItemType
    from src.sprites.item_sprites import (
        SUPER_MUSHROOM, MUSHROOM_FRAME2,
        FIRE_FLOWER_FRAMES,
        COIN_SPARKLE, COIN_SPIN_FRAMES,
        STAR_FRAMES,
        ONE_UP_MUSHROOM,
    )
    gen = SpriteGenerator()
    if item_type == ItemType.SUPER_MUSHROOM:
        state_frames = {
            "spawning": [gen.create_frame(SUPER_MUSHROOM)],
            "active": [gen.create_frame(SUPER_MUSHROOM), gen.create_frame(MUSHROOM_FRAME2)],
        }
        animator = Animator(state_frames, frame_duration=0.08)
        animator.configure_state("spawning", frame_duration=0.1, looping=False)
        animator.configure_state("active", frame_duration=0.08, looping=True)
        return animator
    elif item_type == ItemType.FIRE_FLOWER:
        state_frames = {
            "spawning": [gen.create_frame(FIRE_FLOWER_FRAMES[0])],
            "active": [gen.create_frame(g) for g in FIRE_FLOWER_FRAMES],
        }
        animator = Animator(state_frames, frame_duration=0.2)
        animator.configure_state("active", frame_duration=0.2, looping=True)
        return animator
    elif item_type == ItemType.COIN:
        state_frames = {
            "active": [gen.create_frame(COIN_SPARKLE)],
            "collected": [gen.create_frame(g) for g in COIN_SPIN_FRAMES],
        }
        animator = Animator(state_frames, frame_duration=0.1)
        animator.configure_state("collected", frame_duration=0.05, looping=False)
        return animator
    elif item_type == ItemType.STAR:
        state_frames = {
            "spawning": [gen.create_frame(STAR_FRAMES[0])],
            "active": [gen.create_frame(g) for g in STAR_FRAMES],
        }
        animator = Animator(state_frames, frame_duration=0.1)
        animator.configure_state("active", frame_duration=0.1, looping=True)
        return animator
    elif item_type == ItemType.ONE_UP_MUSHROOM:
        state_frames = {
            "spawning": [gen.create_frame(ONE_UP_MUSHROOM)],
            "active": [gen.create_frame(ONE_UP_MUSHROOM)],
        }
        animator = Animator(state_frames, frame_duration=0.1)
        return animator
    placeholder = pygame.Surface((16, 16), pygame.SRCALPHA)
    placeholder.fill((255, 255, 0))
    return Animator({"active": [placeholder]})


def create_fireball_animator() -> Animator:
    from src.sprites.item_sprites import FIREBALL_FRAMES
    gen = SpriteGenerator()
    state_frames = {
        "flying": [gen.create_frame(g) for g in FIREBALL_FRAMES],
    }
    animator = Animator(state_frames, frame_duration=0.06)
    animator.configure_state("flying", frame_duration=0.06, looping=True)
    return animator
