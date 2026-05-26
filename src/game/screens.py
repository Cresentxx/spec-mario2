import pygame


class ScreenManager:
    def __init__(self):
        self.font = None
        try:
            self.font = pygame.font.Font(None, 16)
        except Exception:
            self.font = pygame.font.SysFont("monospace", 8)

    def render_title(self, surface: pygame.Surface) -> None:
        surface.fill((0, 0, 0))
        self._draw_text(surface, "SUPER MARIO BROS", 68, 60)
        self._draw_text(surface, "Press ENTER to Start", 60, 120)

    def render_game_over(self, surface: pygame.Surface) -> None:
        self._draw_text(surface, "GAME OVER", 84, 100)

    def render_paused(self, surface: pygame.Surface) -> None:
        self._draw_text(surface, "PAUSED", 100, 100)

    def render_level_tally(self, surface: pygame.Surface, score: int, coins: int, time_bonus: int) -> None:
        self._draw_text(surface, "COURSE CLEAR!", 60, 60)
        self._draw_text(surface, f"Score: {score}", 76, 90)
        self._draw_text(surface, f"Coins: {coins}", 80, 105)
        self._draw_text(surface, f"Time Bonus: {time_bonus}", 60, 120)

    def render_world_clear(self, surface: pygame.Surface) -> None:
        self._draw_text(surface, "WORLD 1 CLEAR", 68, 100)

    def _draw_text(self, surface: pygame.Surface, text: str, x: int, y: int) -> None:
        if self.font:
            rendered = self.font.render(text, False, (255, 255, 255))
            surface.blit(rendered, (x, y))
