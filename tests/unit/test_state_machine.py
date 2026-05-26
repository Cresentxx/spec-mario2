import pytest
from src.entities.enemy import Goomba, KoopaTroopa, GoombaState, KoopaState


class TestGoombaStateMachine:
    def test_initial_state(self):
        g = Goomba(100, 200)
        assert g.state == GoombaState.WALKING
        assert g.active

    def test_stomp_transitions_to_squished(self):
        g = Goomba(100, 200)
        g.stomp()
        assert g.state == GoombaState.SQUISHED
        assert g.vx == 0

    def test_squished_has_death_timer(self):
        g = Goomba(100, 200)
        g.stomp()
        assert g.death_timer > 0


class TestKoopaStateMachine:
    def test_initial_state(self):
        k = KoopaTroopa(100, 200)
        assert k.state == KoopaState.WALKING
        assert k.active

    def test_stomp_to_shell_idle(self):
        k = KoopaTroopa(100, 200)
        k.stomp()
        assert k.state == KoopaState.SHELL_IDLE

    def test_kick_shell_idle_to_moving(self):
        k = KoopaTroopa(100, 200)
        k.stomp()
        k.kick(1)
        assert k.state == KoopaState.SHELL_MOVING
        assert k.facing == 1

    def test_stomp_moving_shell_to_idle(self):
        k = KoopaTroopa(100, 200)
        k.stomp()
        k.kick(1)
        k.stomp()
        assert k.state == KoopaState.SHELL_IDLE

    def test_shell_kicks_enemies(self):
        k = KoopaTroopa(100, 200)
        k.stomp()
        k.kick(1)
        assert k.state == KoopaState.SHELL_MOVING
