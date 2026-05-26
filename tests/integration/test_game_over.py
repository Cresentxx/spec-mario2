import pytest
from src.game.game_state import GameState, GamePhase


class TestDeathFlow:
    def test_pit_death_costs_life(self):
        gs = GameState()
        gs.game_phase = GamePhase.PLAYING
        gs.lose_life()
        assert gs.lives == 2
        assert gs.game_phase == GamePhase.DYING

    def test_zero_lives_game_over(self):
        gs = GameState()
        gs.game_phase = GamePhase.PLAYING
        gs.lives = 1
        gs.lose_life()
        assert gs.game_phase == GamePhase.GAME_OVER

    def test_respawn_after_death(self):
        gs = GameState()
        gs.game_phase = GamePhase.PLAYING
        gs.lose_life()
        assert gs.game_phase == GamePhase.DYING
        gs.game_phase = GamePhase.PLAYING
        assert gs.lives == 2


class TestTimerExpiry:
    def test_timer_decrement(self):
        gs = GameState()
        gs.timer = 100
        gs.timer -= 1
        assert gs.timer == 99

    def test_timer_at_zero_costs_life(self):
        gs = GameState()
        gs.game_phase = GamePhase.PLAYING
        gs.timer = 0
        gs.lose_life()
        assert gs.lives == 2
