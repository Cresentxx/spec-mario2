import pygame
import pytest

from src.animation.animator import Animator


@pytest.fixture(autouse=True)
def init_pygame():
    pygame.init()
    yield
    pygame.quit()


def _make_surface(color=(255, 0, 0)):
    surf = pygame.Surface((8, 8))
    surf.fill(color)
    return surf


class TestAnimatorBasic:
    def test_default_state_is_first_key(self):
        frames = {"idle": [_make_surface()], "run": [_make_surface((0, 255, 0))]}
        a = Animator(frames)
        assert a.state == "idle"

    def test_state_change_resets(self):
        frames = {"idle": [_make_surface()], "run": [_make_surface((0, 255, 0)), _make_surface((0, 0, 255))]}
        a = Animator(frames)
        a._frame_index = 1
        a._timer = 5.0
        a.state = "run"
        assert a._frame_index == 0
        assert a._timer == 0.0

    def test_get_current_frame(self):
        surf = _make_surface()
        a = Animator({"idle": [surf]})
        assert a.get_current_frame() is surf

    def test_get_current_frame_raises_on_empty(self):
        a = Animator({"idle": []})
        with pytest.raises(ValueError):
            a.get_current_frame()


class TestAnimatorCycling:
    def test_cycles_through_frames(self):
        frames = [_make_surface((i, 0, 0)) for i in range(3)]
        a = Animator({"run": frames}, frame_duration=0.1)
        a.update(0.1)
        assert a._frame_index == 1
        a.update(0.1)
        assert a._frame_index == 2
        a.update(0.1)
        assert a._frame_index == 0

    def test_single_frame_no_update(self):
        a = Animator({"idle": [_make_surface()]})
        a.update(1.0)
        assert a._frame_index == 0


class TestAnimatorPerState:
    def test_per_state_duration(self):
        frames = [_make_surface((i, 0, 0)) for i in range(3)]
        a = Animator({"run": frames, "slow": frames}, frame_duration=0.1)
        a.configure_state("slow", frame_duration=0.5)
        a.state = "slow"
        a.update(0.2)
        assert a._frame_index == 0
        a.update(0.3)
        assert a._frame_index == 1

    def test_non_looping_stops_on_last(self):
        frames = [_make_surface((i, 0, 0)) for i in range(3)]
        a = Animator({"death": frames}, frame_duration=0.1)
        a.configure_state("death", frame_duration=0.1, looping=False)
        a.update(0.1)
        a.update(0.1)
        assert a._frame_index == 2
        assert a.finished is True

    def test_non_looping_finished_property(self):
        a = Animator({"idle": [_make_surface()]}, frame_duration=0.1)
        a.configure_state("idle", frame_duration=0.1, looping=False)
        assert a.finished is False

    def test_state_change_clears_finished(self):
        frames = [_make_surface((i, 0, 0)) for i in range(2)]
        a = Animator({"death": frames, "idle": [_make_surface()]}, frame_duration=0.1)
        a.configure_state("death", frame_duration=0.1, looping=False)
        a.update(0.2)
        assert a.finished is True
        a.state = "idle"
        assert a.finished is False
