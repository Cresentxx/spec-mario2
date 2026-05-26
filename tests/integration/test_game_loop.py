import pytest
from src.engine.game_loop import GameLoop
from src.physics.constants import PHYSICS_STEP


class TestGameLoopIntegration:
    def test_fixed_timestep_deterministic(self):
        positions = []
        def update(dt):
            positions.append(dt)
        def render():
            pass

        loop = GameLoop(update, render)
        loop.tick(PHYSICS_STEP)
        assert len(positions) == 1
        assert positions[0] == pytest.approx(PHYSICS_STEP)

    def test_accumulator_multiple_steps(self):
        steps = []
        def update(dt):
            steps.append(dt)
        def render():
            pass

        loop = GameLoop(update, render)
        loop.tick(PHYSICS_STEP * 2.5)
        assert len(steps) == 2

    def test_accumulator_caps(self):
        steps = []
        def update(dt):
            steps.append(dt)
        def render():
            pass

        loop = GameLoop(update, render)
        loop.tick(5.0)
        max_steps = int(0.1 / PHYSICS_STEP)
        assert len(steps) <= max_steps

    def test_render_called_once_per_tick(self):
        renders = [0]
        def update(dt):
            pass
        def render():
            renders[0] += 1

        loop = GameLoop(update, render)
        loop.tick(PHYSICS_STEP)
        assert renders[0] == 1


class TestCastleSequence:
    def test_level_complete_advances_level(self):
        from src.game.game_state import GameState, GamePhase
        gs = GameState()
        gs.game_phase = GamePhase.PLAYING
        gs.current_level = 1
        gs.advance_level()
        assert gs.current_level == 2

    def test_world_clear_after_level_3(self):
        from src.game.game_state import GameState, GamePhase
        gs = GameState()
        gs.game_phase = GamePhase.PLAYING
        gs.current_level = 3
        gs.advance_level()
        assert gs.current_level == 4

    def test_load_level_1_3(self):
        from src.level.loader import LevelLoader
        loader = LevelLoader()
        data = loader.load("1-3")
        assert data["id"] == "1-3"
        assert data["theme"] == "treetop"
