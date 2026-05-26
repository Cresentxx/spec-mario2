import pygame
from src.util.asset_loader import resolve_path


class AudioManager:
    def __init__(self):
        self._sounds: dict[str, pygame.mixer.Sound] = {}
        self._music_loaded: str | None = None

    def preload_sounds(self, sound_map: dict[str, str]) -> None:
        for name, path in sound_map.items():
            full_path = resolve_path(path)
            self._sounds[name] = pygame.mixer.Sound(full_path)

    def play_sound(self, name: str, volume: float = 1.0) -> None:
        sound = self._sounds.get(name)
        if sound:
            sound.set_volume(volume)
            sound.play()

    def stop_sound(self, name: str) -> None:
        sound = self._sounds.get(name)
        if sound:
            sound.stop()

    def play_music(self, path: str, loops: int = -1) -> None:
        full_path = resolve_path(path)
        if self._music_loaded != full_path:
            pygame.mixer.music.load(full_path)
            self._music_loaded = full_path
        pygame.mixer.music.play(loops)

    def stop_music(self) -> None:
        pygame.mixer.music.stop()

    def set_music_volume(self, volume: float) -> None:
        pygame.mixer.music.set_volume(volume)
