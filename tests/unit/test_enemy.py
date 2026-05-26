import pytest
from src.entities.enemy import PiranhaPlant, PiranhaState, PIRANHA_CYCLE_FRAMES


class TestPiranhaPlantStateMachine:
    def test_initial_state_hidden(self):
        p = PiranhaPlant(100, 200)
        assert p.state == PiranhaState.HIDDEN

    def test_hidden_to_emerging_after_timer(self):
        p = PiranhaPlant(100, 200)
        p.state = PiranhaState.HIDDEN
        p.timer = PIRANHA_CYCLE_FRAMES - 1
        p.update()
        assert p.state == PiranhaState.EMERGING

    def test_emerging_to_visible(self):
        p = PiranhaPlant(100, 200)
        p.state = PiranhaState.EMERGING
        for _ in range(24):
            p.update()
        assert p.state == PiranhaState.VISIBLE

    def test_visible_to_retreating_after_timer(self):
        p = PiranhaPlant(100, 200)
        p.state = PiranhaState.VISIBLE
        p.timer = PIRANHA_CYCLE_FRAMES - 1
        p.update()
        assert p.state == PiranhaState.RETREATING

    def test_retreating_to_hidden(self):
        p = PiranhaPlant(100, 200)
        p.state = PiranhaState.RETREATING
        p.emerge_offset = 24.0
        p.y = p.base_y - 24.0
        for _ in range(25):
            p.update()
        assert p.state == PiranhaState.HIDDEN

    def test_does_not_emerge_if_mario_on_pipe(self):
        p = PiranhaPlant(100, 200)
        p.state = PiranhaState.HIDDEN
        p.timer = PIRANHA_CYCLE_FRAMES - 1
        p.update(mario_on_pipe=True)
        assert p.state == PiranhaState.HIDDEN
