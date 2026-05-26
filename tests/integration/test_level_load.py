import pytest
from src.level.loader import LevelLoader


class TestLevelLoading:
    def test_load_valid_level(self):
        loader = LevelLoader()
        data = loader.load("1-1")
        assert data["id"] == "1-1"
        assert data["theme"] == "overworld"
        assert len(data["tile_map"]) == data["height"]

    def test_tile_map_dimensions(self):
        loader = LevelLoader()
        data = loader.load("1-1")
        for i, row in enumerate(data["tile_map"]):
            assert len(row) == data["width"], f"Row {i} has wrong width"

    def test_has_player_spawn(self):
        loader = LevelLoader()
        data = loader.load("1-1")
        assert "player_spawn" in data
        assert "x" in data["player_spawn"]
        assert "y" in data["player_spawn"]

    def test_has_enemies(self):
        loader = LevelLoader()
        data = loader.load("1-1")
        assert "enemies" in data
        assert len(data["enemies"]) > 0

    def test_has_blocks(self):
        loader = LevelLoader()
        data = loader.load("1-1")
        assert "blocks" in data
        assert len(data["blocks"]) > 0

    def test_missing_file_raises(self):
        loader = LevelLoader()
        with pytest.raises(FileNotFoundError):
            loader.load("9-9")


class TestPipeTransitions:
    def test_pipe_warp_to_level(self):
        loader = LevelLoader()
        data = loader.load("1-1")
        warp_pipes = [p for p in data.get("pipes", []) if p.get("warp_to")]
        assert len(warp_pipes) > 0
        assert warp_pipes[0]["warp_to"] == "1-2"

    def test_load_underground_level(self):
        loader = LevelLoader()
        data = loader.load("1-2")
        assert data["theme"] == "underground"
        assert data["id"] == "1-2"



    def test_invalid_height_raises(self):
        import json
        import tempfile
        import os
        data = {
            "id": "test", "name": "Test", "theme": "overworld",
            "width": 5, "height": 3, "time_limit": 400,
            "tile_map": ["GGGGG", "GGGGG"],
            "tile_legend": {" ": "air", "G": "ground"},
            "player_spawn": {"x": 1, "y": 1},
        }
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(data, f)
            path = f.name
        try:
            loader = LevelLoader()
            with pytest.raises(ValueError, match="tile_map rows"):
                loader._validate(data)
        finally:
            os.unlink(path)
