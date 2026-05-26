import pytest
from src.physics.collision import (
    rect_overlap,
    get_overlapping_tiles,
    resolve_x,
    resolve_y,
    get_tile_at,
    is_solid,
    TILE_SIZE,
)


def make_tile_map(width: int, height: int, fill: str = " ") -> list[str]:
    return [fill * width for _ in range(height)]


LEGEND = {" ": "air", "G": "ground", "?": "question_block", "B": "brick", "U": "used_block"}


class TestRectOverlap:
    def test_overlapping(self):
        a = (0, 0, 10, 10)
        b = (5, 5, 10, 10)
        assert rect_overlap(a, b)

    def test_not_overlapping(self):
        a = (0, 0, 10, 10)
        b = (20, 20, 10, 10)
        assert not rect_overlap(a, b)

    def test_adjacent_not_overlapping(self):
        a = (0, 0, 10, 10)
        b = (10, 0, 10, 10)
        assert not rect_overlap(a, b)


class TestGetOverlappingTiles:
    def test_single_tile(self):
        rect = (0, 0, 16, 16)
        tiles = get_overlapping_tiles(rect)
        assert (0, 0) in tiles

    def test_two_tiles_horizontal(self):
        rect = (8, 0, 16, 16)
        tiles = get_overlapping_tiles(rect)
        assert (0, 0) in tiles
        assert (1, 0) in tiles


class TestResolveX:
    def test_wall_stop_right(self):
        tile_map = make_tile_map(5, 3)
        tile_map[0] = "  G  "
        entity = (2 * TILE_SIZE - 2, 0, 16, 16)
        x, y, w, h = resolve_x(entity, tile_map, LEGEND)
        assert x == 2 * TILE_SIZE - 16

    def test_wall_stop_left(self):
        tile_map = make_tile_map(5, 3)
        tile_map[0] = "  G  "
        entity = (2 * TILE_SIZE + 1, 0, 16, 16)
        x, y, w, h = resolve_x(entity, tile_map, LEGEND)
        assert x == 3 * TILE_SIZE


class TestResolveY:
    def test_floor_land(self):
        tile_map = make_tile_map(5, 3)
        tile_map[2] = "GGGGG"
        entity = (0, 2 * TILE_SIZE - 2, 16, 16)
        x, y, w, h, grounded = resolve_y(entity, tile_map, LEGEND)
        assert grounded
        assert y == 2 * TILE_SIZE - 16

    def test_ceiling_bump(self):
        tile_map = make_tile_map(5, 3)
        tile_map[0] = "GGGGG"
        entity = (0, TILE_SIZE - 14, 16, 16)
        x, y, w, h, grounded = resolve_y(entity, tile_map, LEGEND)
        assert not grounded
        assert y == TILE_SIZE

    def test_not_grounded_in_air(self):
        tile_map = make_tile_map(5, 3)
        entity = (0, TILE_SIZE, 16, 16)
        x, y, w, h, grounded = resolve_y(entity, tile_map, LEGEND)
        assert not grounded


class TestGetTileAt:
    def test_valid_tile(self):
        tile_map = make_tile_map(5, 3)
        tile_map[1] = "  G  "
        assert get_tile_at(tile_map, LEGEND, 2, 1) == "ground"

    def test_out_of_bounds(self):
        tile_map = make_tile_map(5, 3)
        assert get_tile_at(tile_map, LEGEND, 10, 10) == "air"


class TestIsSolid:
    def test_ground_is_solid(self):
        assert is_solid("ground")

    def test_air_is_not_solid(self):
        assert not is_solid("air")

    def test_brick_is_solid(self):
        assert is_solid("brick")

    def test_question_block_is_solid(self):
        assert is_solid("question_block")


class TestMovingPlatformCollision:
    def test_platform_rides_player(self):
        from src.entities.platform import MovingPlatform
        p = MovingPlatform(100, 200, "horizontal", 80, 120, 0.5)
        p.update()
        assert p.x > 100

    def test_platform_reverses_at_max(self):
        from src.entities.platform import MovingPlatform
        p = MovingPlatform(119, 200, "horizontal", 80, 120, 1.0)
        p.update()
        assert p.direction == -1

    def test_platform_reverses_at_min(self):
        from src.entities.platform import MovingPlatform
        p = MovingPlatform(81, 200, "horizontal", 80, 120, 1.0)
        p.direction = -1
        p.update()
        assert p.direction == 1
