from src.physics.constants import PHYSICS_STEP, ACCUMULATOR_CAP


class GameLoop:
    def __init__(self, update_fn, render_fn):
        self.update_fn = update_fn
        self.render_fn = render_fn
        self.accumulator = 0.0

    def tick(self, dt: float) -> None:
        self.accumulator += dt
        if self.accumulator > ACCUMULATOR_CAP:
            self.accumulator = ACCUMULATOR_CAP
        while self.accumulator >= PHYSICS_STEP:
            self.update_fn(PHYSICS_STEP)
            self.accumulator -= PHYSICS_STEP
        self.render_fn()
