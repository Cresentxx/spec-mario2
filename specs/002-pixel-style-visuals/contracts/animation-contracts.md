# Contracts: Animation System Integration

**Feature**: `002-pixel-style-visuals` | **Date**: 2026-05-27

## Overview

This feature has no external API — it is an internal game module. The "contracts" here define the interfaces between the sprite/animation system and the entity/rendering system.

## Contract 1: SpriteGenerator

Generates `pygame.Surface` objects from character-grid pixel definitions.

### Interface

```python
class SpriteGenerator:
    def __init__(self, palette: dict[str, tuple[int, int, int]]) -> None:
        """Store the color palette for all subsequent sprite generation."""

    def create_frame(self, pixel_grid: list[str]) -> pygame.Surface:
        """Convert a character grid to a pygame.Surface.

        Args:
            pixel_grid: List of strings, each string is one row of pixels.
                        Each character maps to a palette color.
                        Space (' ') = transparent pixel.

        Returns:
            pygame.Surface with SRCALPHA, sized to (len(row), len(grid)).

        Raises:
            ValueError: if rows have inconsistent lengths or contain
                        characters not in the palette.
        """

    def create_sheet(
        self,
        state_frames: dict[str, list[list[str]]],
        tile_width: int,
        tile_height: int,
    ) -> tuple[pygame.Surface, dict[str, tuple[int, int]]]:
        """Generate a composite sprite sheet surface and a state→(row, count) map.

        Args:
            state_frames: {state_name: [pixel_grid, pixel_grid, ...]}
            tile_width: Expected frame width in pixels.
            tile_height: Expected frame height in pixels.

        Returns:
            Tuple of (sheet_surface, state_layout) where state_layout maps
            state names to (row_index, frame_count) for SpriteSheet extraction.
        """
```

### Pre-conditions
- Palette dict is non-empty
- All pixel grids have consistent row lengths
- All characters in grids exist in palette or are spaces

### Post-conditions
- Returned surfaces have `SRCALPHA` flag
- Returned surfaces are optimized via `.convert_alpha()`
- Frame dimensions match `tile_width × tile_height`

---

## Contract 2: Enhanced Animator

Extension of the existing `Animator` class with per-state timing and looping control.

### Interface Additions

```python
class Animator:
    # Existing interface preserved:
    #   __init__(state_frames, frame_duration)
    #   state: str (getter/setter)
    #   update(dt: float) -> None
    #   get_current_frame() -> pygame.Surface

    # New:
    @property
    def finished(self) -> bool:
        """True when a non-looping animation has reached its last frame."""

    def configure_state(self, state: str, frame_duration: float, looping: bool = True) -> None:
        """Set per-state animation parameters.

        Args:
            state: State name matching a key in state_frames.
            frame_duration: Seconds per frame for this state.
            looping: If False, animation holds on last frame and
                     `finished` becomes True.
        """
```

### Pre-conditions
- `configure_state` state name must exist in `state_frames`
- `frame_duration` must be positive

### Post-conditions
- Setting `state` to a new value resets `_frame_index` to 0 and `_timer` to 0.0
- When `finished` is True, `get_current_frame()` returns the last frame
- Changing `state` clears `finished`

---

## Contract 3: Entity Sprite Initialization

Each entity module exposes a function to create its configured `Animator`.

### Interface

```python
def create_player_animator(power_state: PowerState) -> Animator:
    """Create an Animator for Mario in the given power state.

    Args:
        power_state: SMALL, SUPER, or FIRE.

    Returns:
        Animator configured with all player animation states:
        "idle", "run", "jump", "death", "flagpole", "crouch"
    """

def create_goomba_animator() -> Animator:
    """Create an Animator for a Goomba.
    States: "walking", "squished"
    """

def create_koopa_animator() -> Animator:
    """Create an Animator for a Koopa Troopa.
    States: "walking", "shell_idle", "shell_moving"
    """

def create_piranha_animator() -> Animator:
    """Create an Animator for a Piranha Plant.
    States: "hidden", "emerging", "visible", "retreating"
    """

def create_item_animator(item_type: ItemType) -> Animator:
    """Create an Animator for a collectible item.
    States: "spawning", "active", "collected"
    """

def create_fireball_animator() -> Animator:
    """Create an Animator for a fireball.
    States: "flying"
    """
```

### Pre-conditions
- Sprite data (character grids) for the requested entity/power-state exists
- SpriteGenerator is initialized with the correct palette

### Post-conditions
- Returned `Animator` has frames for all valid states of the entity
- All frames are `convert_alpha()` optimized
- Per-state durations are configured (run=0.08s, idle=0.25s, jump=single-frame, etc.)

---

## Contract 4: Tile Surface Provider

Replaces `create_placeholder_tile_surfaces()` with real pixel-art tiles.

### Interface

```python
def create_tile_surfaces(theme: str) -> dict[str, pygame.Surface]:
    """Create tile surfaces for the given level theme.

    Args:
        theme: "overworld", "underground", or "treetop"

    Returns:
        Dict mapping tile type strings to 16×16 pygame.Surface:
        "ground", "brick", "question_block", "question_block_shimmer",
        "used_block", "hard_block",
        "pipe_top_left", "pipe_top_right",
        "pipe_body_left", "pipe_body_right",
        "flagpole", "flagpole_top", "flag_base"
    """
```

### Pre-conditions
- Theme name is one of the three valid values
- Tile pixel data exists for the requested theme

### Post-conditions
- All returned surfaces are 16×16 pixels with `SRCALPHA`
- Surfaces use the palette appropriate for the theme
- `question_block` and `question_block_shimmer` are distinct frames

---

## Contract 5: Facing Direction Flip

Utility for rendering sprites in both facing directions.

### Interface

```python
def flip_sprite(surface: pygame.Surface) -> pygame.Surface:
    """Return a horizontally-flipped copy of the sprite.

    Args:
        surface: Source sprite surface.

    Returns:
        New surface flipped horizontally. Original is not modified.
    """
```

### Pre-conditions
- `surface` is a valid `pygame.Surface`

### Post-conditions
- Returned surface has the same dimensions as input
- Returned surface is a new object (not a view/subsurface)
