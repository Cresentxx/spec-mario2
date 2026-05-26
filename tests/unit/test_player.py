import pytest
from src.entities.player import Player, PowerState


class TestPlayerInit:
    def test_initial_state(self):
        p = Player(50, 200)
        assert p.power_state == PowerState.SMALL
        assert p.facing == 1
        assert not p.grounded
        assert not p.invincible
        assert p.alive


class TestPowerStateTransitions:
    def test_small_to_super(self):
        p = Player(0, 0)
        p.power_up(PowerState.SUPER)
        assert p.power_state == PowerState.SUPER
        assert p.height == 32

    def test_super_to_fire(self):
        p = Player(0, 0)
        p.power_state = PowerState.SUPER
        p.power_up(PowerState.FIRE)
        assert p.power_state == PowerState.FIRE

    def test_super_to_small_on_damage(self):
        p = Player(0, 0)
        p.power_state = PowerState.SUPER
        p.take_damage()
        assert p.power_state == PowerState.SMALL
        assert p.invincible

    def test_fire_to_super_on_damage(self):
        p = Player(0, 0)
        p.power_state = PowerState.FIRE
        p.take_damage()
        assert p.power_state == PowerState.SUPER
        assert p.invincible

    def test_small_to_dead_on_damage(self):
        p = Player(0, 0)
        p.take_damage()
        assert p.power_state == PowerState.DEAD
        assert not p.alive

    def test_invincibility_prevents_damage(self):
        p = Player(0, 0)
        p.power_state = PowerState.SUPER
        p.take_damage()
        p.invincible_timer = 60
        p.invincible = True
        old_state = p.power_state
        p.take_damage()
        assert p.power_state == old_state


class TestPlayerDimensions:
    def test_small_height(self):
        p = Player(0, 0)
        assert p.height == 16

    def test_super_height(self):
        p = Player(0, 0)
        p.power_up(PowerState.SUPER)
        assert p.height == 32
