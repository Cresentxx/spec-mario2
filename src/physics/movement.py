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


def apply_horizontal_movement(
    velocity_x: float,
    direction: int,
    running: bool,
    sprinting: bool = False,
) -> float:
    if direction == 0:
        if velocity_x > 0:
            velocity_x = max(0.0, velocity_x - STOP_DECELERATION)
        elif velocity_x < 0:
            velocity_x = min(0.0, velocity_x + STOP_DECELERATION)
    else:
        max_speed = MAX_WALK_SPEED
        if sprinting:
            max_speed = MAX_SPRINT_SPEED
        elif running:
            max_speed = MAX_RUN_SPEED

        is_skidding = (direction > 0 and velocity_x < 0) or (direction < 0 and velocity_x > 0)
        accel = SKID_DECELERATION if is_skidding else WALK_ACCELERATION
        velocity_x += direction * accel

        if velocity_x > max_speed:
            velocity_x = max_speed
        elif velocity_x < -max_speed:
            velocity_x = -max_speed
    return velocity_x


def apply_gravity(velocity_y: float, jump_held: bool) -> float:
    if jump_held and velocity_y < JUMP_GRAVITY_THRESHOLD:
        gravity = GRAVITY_LOW
    else:
        gravity = GRAVITY_HIGH
    velocity_y += gravity
    if velocity_y > MAX_FALL_SPEED:
        velocity_y = MAX_FALL_SPEED
    return velocity_y


def get_jump_velocity(running: bool) -> float:
    return JUMP_VELOCITY_FAST if running else JUMP_VELOCITY_SLOW
