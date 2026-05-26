import pytest
from src.game.game_state import GameState


class TestScoring:
    def test_add_score(self):
        gs = GameState()
        gs.add_score(100)
        assert gs.score == 100

    def test_cumulative_score(self):
        gs = GameState()
        gs.add_score(100)
        gs.add_score(200)
        assert gs.score == 300

    def test_flagpole_height_bonus(self):
        gs = GameState()
        gs.add_score(5000)
        assert gs.score == 5000


class TestCoins:
    def test_add_coin(self):
        gs = GameState()
        gs.add_coin()
        assert gs.coins == 1

    def test_100_coins_extra_life(self):
        gs = GameState()
        gs.coins = 99
        gs.add_coin()
        assert gs.coins == 0
        assert gs.lives == 4

    def test_coin_score_not_in_game_state(self):
        gs = GameState()
        gs.add_coin()
        assert gs.score == 0


class TestLives:
    def test_initial_lives(self):
        gs = GameState()
        assert gs.lives == 3

    def test_lose_life(self):
        gs = GameState()
        gs.lose_life()
        assert gs.lives == 2

    def test_game_over_at_zero_lives(self):
        from src.game.game_state import GamePhase
        gs = GameState()
        gs.lives = 1
        gs.lose_life()
        assert gs.lives == 0
        assert gs.game_phase == GamePhase.GAME_OVER
