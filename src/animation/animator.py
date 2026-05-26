from __future__ import annotations

from dataclasses import dataclass

import pygame


@dataclass
class AnimationConfig:
    frame_duration: float = 0.1
    looping: bool = True


class Animator:
    def __init__(self, state_frames: dict[str, list[pygame.Surface]], frame_duration: float = 0.1) -> None:
        self.state_frames = state_frames
        self._default_duration = frame_duration
        self._state_config: dict[str, AnimationConfig] = {}
        self._state: str = ""
        self._frame_index: int = 0
        self._timer: float = 0.0
        self._finished: bool = False
        if state_frames:
            self._state = next(iter(state_frames))

    @property
    def state(self) -> str:
        return self._state

    @state.setter
    def state(self, new_state: str) -> None:
        if new_state != self._state:
            self._state = new_state
            self._frame_index = 0
            self._timer = 0.0
            self._finished = False

    @property
    def finished(self) -> bool:
        return self._finished

    def configure_state(self, state: str, frame_duration: float, looping: bool = True) -> None:
        self._state_config[state] = AnimationConfig(frame_duration=frame_duration, looping=looping)

    def _get_config(self, state: str) -> AnimationConfig:
        return self._state_config.get(state, AnimationConfig(self._default_duration, True))

    def update(self, dt: float) -> None:
        frames = self.state_frames.get(self._state, [])
        if len(frames) <= 1:
            if not self._get_config(self._state).looping and frames:
                self._finished = True
            return
        config = self._get_config(self._state)
        self._timer += dt
        while self._timer >= config.frame_duration:
            self._timer -= config.frame_duration
            if config.looping:
                self._frame_index = (self._frame_index + 1) % len(frames)
            else:
                if self._frame_index < len(frames) - 1:
                    self._frame_index += 1
                if self._frame_index >= len(frames) - 1:
                    self._finished = True

    def get_current_frame(self) -> pygame.Surface:
        frames = self.state_frames.get(self._state, [])
        if not frames:
            raise ValueError(f"No frames for state: {self._state}")
        return frames[self._frame_index]
