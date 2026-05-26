import pygame
import pytest

from src.sprites.sprite_generator import SpriteGenerator


@pytest.fixture(autouse=True)
def init_pygame():
    pygame.init()
    yield
    pygame.quit()


@pytest.fixture
def gen():
    return SpriteGenerator({"R": (255, 0, 0), "B": (0, 0, 255)})


class TestCreateFrame:
    def test_correct_dimensions(self, gen):
        grid = ["RR", "RB"]
        frame = gen.create_frame(grid)
        assert frame.get_width() == 2
        assert frame.get_height() == 2

    def test_pixel_colors(self, gen):
        grid = ["RR", "RB"]
        frame = gen.create_frame(grid)
        assert frame.get_at((0, 0))[:3] == (255, 0, 0)
        assert frame.get_at((1, 0))[:3] == (255, 0, 0)
        assert frame.get_at((0, 1))[:3] == (255, 0, 0)
        assert frame.get_at((1, 1))[:3] == (0, 0, 255)

    def test_transparent_pixel(self, gen):
        grid = ["R ", " R"]
        frame = gen.create_frame(grid)
        assert frame.get_at((1, 0))[3] == 0
        assert frame.get_at((0, 1))[3] == 0

    def test_empty_grid_raises(self, gen):
        with pytest.raises(ValueError):
            gen.create_frame([])

    def test_inconsistent_row_length_raises(self, gen):
        with pytest.raises(ValueError):
            gen.create_frame(["RR", "R"])

    def test_invalid_char_raises(self, gen):
        with pytest.raises(ValueError):
            gen.create_frame(["ZZ"])


class TestCreateSheet:
    def test_returns_correct_layout(self, gen):
        state_frames = {
            "idle": [["RR", "RR"]],
            "run": [["RB", "RB"], ["BR", "BR"]],
        }
        sheet, layout = gen.create_sheet(state_frames, tile_width=2, tile_height=2)
        assert layout["idle"] == (0, 1)
        assert layout["run"] == (1, 2)

    def test_sheet_dimensions(self, gen):
        state_frames = {
            "idle": [["RR", "RR"]],
            "run": [["RB", "RB"], ["BR", "BR"]],
        }
        sheet, _ = gen.create_sheet(state_frames, tile_width=2, tile_height=2)
        assert sheet.get_width() == 2
        assert sheet.get_height() == 6
