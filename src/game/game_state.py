from enum import Enum


class GamePhase(Enum):
    TITLE = "title"
    PLAYING = "playing"
    PAUSED = "paused"
    LEVEL_COMPLETE = "level_complete"
    DYING = "dying"
    GAME_OVER = "game_over"


class GameState:
    def __init__(self):
        self.lives: int = 3
        self.score: int = 0
        self.coins: int = 0
        self.current_world: int = 1
        self.current_level: int = 1
        self.timer: int = 400
        self.game_phase: GamePhase = GamePhase.TITLE
        self.checkpoint_active: bool = False

    def add_score(self, points: int) -> None:
        self.score += points

    def add_coin(self) -> None:
        self.coins += 1
        if self.coins >= 100:
            self.coins -= 100
            self.lives += 1

    def lose_life(self) -> None:
        self.lives -= 1
        if self.lives <= 0:
            self.game_phase = GamePhase.GAME_OVER
        else:
            self.game_phase = GamePhase.DYING

    def level_id(self) -> str:
        return f"{self.current_world}-{self.current_level}"

    def reset(self) -> None:
        self.lives = 3
        self.score = 0
        self.coins = 0
        self.current_world = 1
        self.current_level = 1
        self.timer = 400
        self.game_phase = GamePhase.TITLE
        self.checkpoint_active = False

    def advance_level(self) -> None:
        self.current_level += 1
        if self.current_level > 3:
            self.game_phase = GamePhase.GAME_OVER
        self.timer = 400
        self.checkpoint_active = False
