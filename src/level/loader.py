import json
from src.util.asset_loader import resolve_path


class LevelLoader:
    def __init__(self):
        pass

    def load(self, level_id: str) -> dict:
        file_path = resolve_path(f"level/level_data/world_{level_id.replace('-', '_')}.json")
        with open(file_path, "r") as f:
            data = json.load(f)
        self._validate(data)
        return data

    def _validate(self, data: dict) -> None:
        required = ["id", "name", "theme", "width", "height", "time_limit", "tile_map", "tile_legend", "player_spawn"]
        for field in required:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
        if len(data["tile_map"]) != data["height"]:
            raise ValueError(f"tile_map rows ({len(data['tile_map'])}) != height ({data['height']})")
        for i, row in enumerate(data["tile_map"]):
            if len(row) != data["width"]:
                raise ValueError(f"Row {i} length ({len(row)}) != width ({data['width']})")
        if data["time_limit"] <= 0:
            raise ValueError("time_limit must be > 0")
