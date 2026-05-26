# Data Model: Pixel-Style Visual Appearances

**Feature**: `002-pixel-style-visuals` | **Date**: 2026-05-27

## Entities

### SpriteDefinition

The source data for a single sprite frame — a character grid where each character maps to a palette color.

| Field | Type | Description |
|-------|------|-------------|
| `name` | `str` | Identifier for this frame (e.g., `"mario_small_idle"`) |
| `pixel_grid` | `list[str]` | Character grid, one string per row, each character is a palette key |
| `width` | `int` | Frame width in pixels (derived from grid) |
| `height` | `int` | Frame height in pixels (derived from grid) |

**Validation**:
- All rows must be the same length
- Every character in the grid must exist in the palette or be a space (transparent)
- Width and height must be positive

### SpriteSheetConfig

Configuration for generating an in-memory sprite sheet from multiple SpriteDefinitions.

| Field | Type | Description |
|-------|------|-------------|
| `name` | `str` | Sheet identifier (e.g., `"mario_small"`) |
| `tile_width` | `int` | Frame width in pixels (e.g., 16) |
| `tile_height` | `int` | Frame height in pixels (e.g., 16 or 32) |
| `states` | `dict[str, list[SpriteDefinition]]` | Map of state name to ordered frame list |

**Relationships**: Contains multiple `SpriteDefinition` instances, one per animation state.

### AnimationConfig

Per-state animation behavior, extending the existing `Animator`.

| Field | Type | Description |
|-------|------|-------------|
| `state_name` | `str` | State key matching the Animator's `state_frames` dict |
| `frame_duration` | `float` | Seconds per frame (e.g., 0.1 for walk, 0.25 for idle) |
| `looping` | `bool` | Whether the animation loops or holds on the last frame |

**Validation**:
- `frame_duration` must be positive
- `state_name` must match a key in the associated `Animator`

### Palette

A named set of colors used to render sprite pixel data.

| Field | Type | Description |
|-------|------|-------------|
| `name` | `str` | Palette identifier (e.g., `"overworld"`, `"mario"`) |
| `colors` | `dict[str, tuple[int, int, int]]` | Character key → RGB tuple (e.g., `{"R": (184, 32, 32)}`) |

**Validation**:
- All RGB values must be 0–255
- At most 6 color entries per palette (NES constraint approximation)

### LevelTheme

The visual configuration for a level's background and tile colors.

| Field | Type | Description |
|-------|------|-------------|
| `name` | `str` | Theme identifier (e.g., `"overworld"`, `"underground"`, `"treetop"`) |
| `background_color` | `tuple[int, int, int]` | RGB background fill color |
| `tile_palette` | `Palette` | Color palette for tile sprites in this theme |

**Relationships**: References one `Palette` for tile colors.

### VisualEffect

A short-lived animation triggered by a game event.

| Field | Type | Description |
|-------|------|-------------|
| `name` | `str` | Effect identifier (e.g., `"block_shatter"`, `"coin_sparkle"`) |
| `frames` | `list[pygame.Surface]` | Ordered animation frames |
| `duration` | `float` | Total effect duration in seconds |
| `looping` | `bool` | Always `False` for effects (one-shot) |

## State Transitions

### Player Animation States (per power state)

```
idle ──(movement starts)──▶ run
run  ──(movement stops)───▶ idle
run  ──(jump pressed)─────▶ jump
idle ──(jump pressed)─────▶ jump
jump ──(lands on ground)──▶ idle
any  ──(death)────────────▶ death        [one-shot, holds last frame]
any  ──(flagpole)─────────▶ flagpole     [one-shot, holds last frame]
any  ──(power-up)─────────▶ transition   [one-shot, then new power state]
```

### Enemy Animation States

**Goomba**:
```
walking ──(stomped)──▶ squished     [one-shot, then remove]
```

**Koopa Troopa**:
```
walking     ──(stomped)──▶ shell_idle
shell_idle  ──(kicked)───▶ shell_moving
shell_moving──(hits wall)─▶ shell_idle
```

**Piranha Plant**:
```
hidden ──(timer)──▶ emerging ──(timer)──▶ visible ──(timer)──▶ retreating ──(timer)──▶ hidden
```

### Block Visual States

```
question ──(hit from below)──▶ used      [visual change: shimmer → blank]
brick    ──(hit by Super)───▶ shattered  [particle effect, then removed]
```

### Item Animation States

```
spawning  ──(fully emerged)──▶ active    [mushroom bounces, flower cycles]
active    ──(collected)──────▶ collected  [one-shot sparkle, then remove]
```

## Data Flow

```
SpriteDefinition (character grid)
    │
    ▼
SpriteGenerator.pyx ──► pygame.Surface (per frame)
    │
    ▼
Composite into in-memory sheet
    │
    ▼
SpriteSheet.get_frame() / get_frames_row()
    │
    ▼
Animator (dict[str, list[Surface]])
    │
    ▼
Entity.update() calls animator.update(dt)
Entity.render() calls animator.get_current_frame()
    │
    ▼
Renderer.draw_sprite() blits to 256×240 buffer
    │
    ▼
Renderer.flip() scales buffer to display
```
