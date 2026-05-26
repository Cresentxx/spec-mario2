import os
import pygame
import pytest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


@pytest.fixture(scope="session", autouse=True)
def pygame_init():
    pygame.init()
    pygame.display.set_mode((256, 240))
    yield
    pygame.quit()


@pytest.fixture
def display_surface():
    return pygame.display.get_surface()


@pytest.fixture
def clock():
    return pygame.time.Clock()
