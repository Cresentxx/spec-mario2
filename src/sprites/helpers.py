import pygame


def flip_sprite(surface: pygame.Surface) -> pygame.Surface:
    return pygame.transform.flip(surface, True, False)
