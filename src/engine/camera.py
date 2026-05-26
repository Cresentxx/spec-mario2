class Camera:
    def __init__(self, level_width_px: float, view_width: float = 256.0):
        self.x = 0.0
        self.level_width_px = level_width_px
        self.view_width = view_width

    def follow(self, target_x: float) -> None:
        desired = target_x - self.view_width / 3
        self.x = max(0.0, min(desired, self.level_width_px - self.view_width))

    def set_level_width(self, width_px: float) -> None:
        self.level_width_px = width_px
        self.x = min(self.x, max(0.0, width_px - self.view_width))
