import pytest
from src.physics.constants import (
    MAX_WALK_SPEED,
    MAX_RUN_SPEED,
    MAX_SPRINT_SPEED,
    WALK_ACCELERATION,
    STOP_DECELERATION,
    SKID_DECELERATION,
    JUMP_VELOCITY_SLOW,
    JUMP_VELOCITY_FAST,
    MAX_FALL_SPEED,
    GRAVITY_LOW,
    GRAVITY_HIGH,
    JUMP_GRAVITY_THRESHOLD,
)
from src.physics.movement import apply_horizontal_movement, apply_gravity, get_jump_velocity


class TestHorizontalMovement:
    def test_walk_acceleration_right(self):
        vx = apply_horizontal_movement(0.0, 1, running=False)
        assert vx == pytest.approx(WALK_ACCELERATION)

    def test_walk_acceleration_left(self):
        vx = apply_horizontal_movement(0.0, -1, running=False)
        assert vx == pytest.approx(-WALK_ACCELERATION)

    def test_max_walk_speed_cap(self):
        vx = MAX_WALK_SPEED
        for _ in range(100):
            vx = apply_horizontal_movement(vx, 1, running=False)
        assert vx == pytest.approx(MAX_WALK_SPEED)

    def test_max_run_speed_cap(self):
        vx = MAX_RUN_SPEED
        for _ in range(100):
            vx = apply_horizontal_movement(vx, 1, running=True)
        assert vx == pytest.approx(MAX_RUN_SPEED)

    def test_max_sprint_speed_cap(self):
        vx = MAX_SPRINT_SPEED
        for _ in range(100):
            vx = apply_horizontal_movement(vx, 1, running=True, sprinting=True)
        assert vx == pytest.approx(MAX_SPRINT_SPEED)

    def test_deceleration_to_zero(self):
        vx = STOP_DECELERATION * 0.5
        vx = apply_horizontal_movement(vx, 0, running=False)
        assert vx == pytest.approx(0.0)

    def test_skid_deceleration(self):
        vx = apply_horizontal_movement(1.0, -1, running=False)
        expected = 1.0 - SKID_DECELERATION
        assert vx == pytest.approx(expected)

    def test_no_movement_direction_zero(self):
        vx = apply_horizontal_movement(0.0, 0, running=False)
        assert vx == 0.0


class TestGravity:
    def test_low_gravity_while_jumping_held(self):
        vy = -3.0
        new_vy = apply_gravity(vy, jump_held=True)
        assert new_vy == pytest.approx(vy + GRAVITY_LOW)

    def test_high_gravity_when_velocity_above_threshold(self):
        vy = -1.0
        new_vy = apply_gravity(vy, jump_held=True)
        assert new_vy == pytest.approx(vy + GRAVITY_HIGH)

    def test_high_gravity_when_jump_released(self):
        vy = -3.0
        new_vy = apply_gravity(vy, jump_held=False)
        assert new_vy == pytest.approx(vy + GRAVITY_HIGH)

    def test_max_fall_speed_cap(self):
        vy = MAX_FALL_SPEED - 0.01
        new_vy = apply_gravity(vy, jump_held=False)
        assert new_vy <= MAX_FALL_SPEED

    def test_max_fall_speed_exact(self):
        vy = MAX_FALL_SPEED
        new_vy = apply_gravity(vy, jump_held=False)
        assert new_vy == pytest.approx(MAX_FALL_SPEED)


class TestJumpVelocity:
    def test_slow_jump(self):
        v = get_jump_velocity(running=False)
        assert v == pytest.approx(JUMP_VELOCITY_SLOW)

    def test_fast_jump(self):
        v = get_jump_velocity(running=True)
        assert v == pytest.approx(JUMP_VELOCITY_FAST)

    def test_jump_velocities_are_negative(self):
        assert JUMP_VELOCITY_SLOW < 0
        assert JUMP_VELOCITY_FAST < 0
        assert JUMP_VELOCITY_FAST < JUMP_VELOCITY_SLOW
