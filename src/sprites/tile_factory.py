from __future__ import annotations

import pygame

from src.sprites.sprite_generator import SpriteGenerator
from src.sprites.block_sprites import (
    GROUND,
    BRICK,
    QUESTION_BLOCK,
    QUESTION_BLOCK_SHIMMER,
    USED_BLOCK,
    HARD_BLOCK,
    PIPE_TOP_LEFT,
    PIPE_TOP_RIGHT,
    PIPE_BODY_LEFT,
    PIPE_BODY_RIGHT,
)
from src.sprites.environment_sprites import (
    FLAGPOLE_SEGMENT,
    FLAGPOLE_TOP,
    FLAG,
    FLAG_BASE,
)


def create_tile_surfaces(theme: str = "overworld") -> dict[str, pygame.Surface]:
    gen = SpriteGenerator()
    surfaces: dict[str, pygame.Surface] = {
        "ground": gen.create_frame(GROUND),
        "brick": gen.create_frame(BRICK),
        "question_block": gen.create_frame(QUESTION_BLOCK),
        "used_block": gen.create_frame(USED_BLOCK),
        "hard_block": gen.create_frame(HARD_BLOCK),
        "pipe_top_left": gen.create_frame(PIPE_TOP_LEFT),
        "pipe_top_right": gen.create_frame(PIPE_TOP_RIGHT),
        "pipe_body_left": gen.create_frame(PIPE_BODY_LEFT),
        "pipe_body_right": gen.create_frame(PIPE_BODY_RIGHT),
        "flagpole": gen.create_frame(FLAGPOLE_SEGMENT),
        "flagpole_top": gen.create_frame(FLAGPOLE_TOP),
    }
    if theme == "underground":
        _apply_tint(surfaces, tint=(0, 0, 40))
    return surfaces


def _apply_tint(surfaces: dict[str, pygame.Surface], tint: tuple[int, int, int]) -> None:
    for name, surf in surfaces.items():
        tinted = surf.copy()
        tint_overlay = pygame.Surface(surf.get_size(), pygame.SRCALPHA)
        tint_overlay.fill((*tint, 60))
        tinted.blit(tint_overlay, (0, 0))
        surfaces[name] = tinted
