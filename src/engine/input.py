import pygame

_TRACKED_KEYS = (
    pygame.K_RETURN, pygame.K_ESCAPE, pygame.K_p,
    pygame.K_SPACE, pygame.K_UP, pygame.K_w,
    pygame.K_LEFT, pygame.K_RIGHT, pygame.K_a, pygame.K_d,
    pygame.K_LSHIFT, pygame.K_RSHIFT,
)


class InputHandler:
    def __init__(self):
        self._keys: tuple = ()
        self._prev_pressed: set[int] = set()
        self._just_pressed: set[int] = set()

    def update(self) -> None:
        self._keys = pygame.key.get_pressed()
        current = {k for k in _TRACKED_KEYS if self._keys[k]}
        self._just_pressed = current - self._prev_pressed
        self._prev_pressed = current

    @property
    def move_left(self) -> bool:
        return self._keys[pygame.K_LEFT] or self._keys[pygame.K_a]

    @property
    def move_right(self) -> bool:
        return self._keys[pygame.K_RIGHT] or self._keys[pygame.K_d]

    @property
    def jump(self) -> bool:
        return self._keys[pygame.K_SPACE] or self._keys[pygame.K_UP] or self._keys[pygame.K_w]

    @property
    def jump_pressed(self) -> bool:
        return (
            pygame.K_SPACE in self._just_pressed
            or pygame.K_UP in self._just_pressed
            or pygame.K_w in self._just_pressed
        )

    @property
    def run(self) -> bool:
        return self._keys[pygame.K_LSHIFT] or self._keys[pygame.K_RSHIFT]

    @property
    def pause_pressed(self) -> bool:
        return pygame.K_ESCAPE in self._just_pressed or pygame.K_p in self._just_pressed

    @property
    def start_pressed(self) -> bool:
        return pygame.K_RETURN in self._just_pressed
