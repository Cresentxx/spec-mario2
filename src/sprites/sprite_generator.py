import pygame

from src.sprites.palette import NES_PALETTE


class SpriteGenerator:
    def __init__(self, palette: dict[str, tuple[int, int, int]] | None = None) -> None:
        self.palette = palette or NES_PALETTE

    def create_frame(self, pixel_grid: list[str]) -> pygame.Surface:
        if not pixel_grid:
            raise ValueError("pixel_grid must not be empty")
        width = len(pixel_grid[0])
        for i, row in enumerate(pixel_grid):
            if len(row) != width:
                raise ValueError(f"Row {i} has length {len(row)}, expected {width}")
            for ch in row:
                if ch != " " and ch not in self.palette:
                    raise ValueError(f"Character '{ch}' not in palette")
        surface = pygame.Surface((width, len(pixel_grid)), pygame.SRCALPHA)
        for y, row in enumerate(pixel_grid):
            for x, ch in enumerate(row):
                if ch != " ":
                    surface.set_at((x, y), (*self.palette[ch], 255))
        if pygame.display.get_surface() is not None:
            surface = surface.convert_alpha()
        return surface

    def create_sheet(
        self,
        state_frames: dict[str, list[list[str]]],
        tile_width: int,
        tile_height: int,
    ) -> tuple[pygame.Surface, dict[str, tuple[int, int]]]:
        state_layout: dict[str, tuple[int, int]] = {}
        total_rows = 0
        for state_name, grids in state_frames.items():
            state_layout[state_name] = (total_rows, len(grids))
            total_rows += len(grids)
        sheet_width = tile_width
        sheet_height = total_rows * tile_height
        sheet = pygame.Surface((sheet_width, sheet_height), pygame.SRCALPHA)
        current_y = 0
        for state_name, grids in state_frames.items():
            for grid in grids:
                frame = self.create_frame(grid)
                sheet.blit(frame, (0, current_y))
                current_y += tile_height
        if pygame.display.get_surface() is not None:
            sheet = sheet.convert_alpha()
        return sheet, state_layout
