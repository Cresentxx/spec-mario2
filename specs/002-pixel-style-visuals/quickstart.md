# Quickstart: Pixel-Style Visual Appearances

**Feature**: `002-pixel-style-visuals` | **Date**: 2026-05-27

## Prerequisites

- Python 3.10+
- Pygame 2.5+
- Existing game running with placeholder graphics (feature `001-super-mario-recreation`)

## How to Apply Pixel Art Sprites

### 1. Define a Palette

```python
from src.sprites.palette import NES_PALETTE

# NES_PALETTE is a dict: {"R": (184, 32, 32), "S": (248, 184, 120), ...}
# The space character " " is always transparent
```

### 2. Define Sprite Frames as Character Grids

```python
MARIO_IDLE = [
    "  RRR  ",
    " RRRRR ",
    " BFFFB ",
    "BFEFFEB",
    " BFFFLB",
    "  FFFF ",
    " RRRRR ",
    "RRRBRRR",
    "RRRBRRR",
    "SSRBBRS",
    "SSSBBSS",
    " BBBBB ",
    "  BBB B",
    " BBB  B",
    "BBB   B",
]
```

### 3. Generate Surfaces and Create an Animator

```python
from src.sprites.sprite_generator import SpriteGenerator
from src.animation.animator import Animator

gen = SpriteGenerator(NES_PALETTE)

idle_frame = gen.create_frame(MARIO_IDLE)
run_frames = [gen.create_frame(g) for g in (MARIO_RUN1, MARIO_RUN2, MARIO_RUN3)]
jump_frame = gen.create_frame(MARIO_JUMP)

animator = Animator({
    "idle": [idle_frame],
    "run": run_frames,
    "jump": [jump_frame],
})
animator.configure_state("run", frame_duration=0.08, looping=True)
animator.configure_state("idle", frame_duration=0.25, looping=True)
animator.configure_state("jump", frame_duration=0.1, looping=False)
```

### 4. Update Animator Each Frame

```python
# In entity update():
animator.state = "run"   # Setting state resets animation if it changed
animator.update(dt)

# In entity render():
frame = animator.get_current_frame()
if entity.facing_left:
    from src.sprites.helpers import flip_sprite
    frame = flip_sprite(frame)
renderer.draw_sprite(frame, entity.x, entity.y, camera_x)
```

### 5. Create Themed Tile Surfaces

```python
from src.sprites.tile_factory import create_tile_surfaces

tile_surfaces = create_tile_surfaces("overworld")  # or "underground", "treetop"
tile_map.render(renderer, camera_x, tile_surfaces)
```

## File Layout for New Sprite Data

```text
src/
├── sprites/                    # NEW module
│   ├── __init__.py
│   ├── palette.py              # NES_PALETTE dict and color constants
│   ├── sprite_generator.py     # Character grid → pygame.Surface conversion
│   ├── helpers.py              # flip_sprite() utility
│   ├── mario_sprites.py        # All Mario pixel grids (small, super, fire)
│   ├── enemy_sprites.py        # Goomba, Koopa, Piranha pixel grids
│   ├── block_sprites.py        # Tile pixel grids per theme
│   ├── item_sprites.py         # Mushroom, coin, flower, star, 1-up grids
│   ├── environment_sprites.py  # Cloud, bush, hill, flagpole grids
│   ├── hud_sprites.py          # HUD digit and icon grids
│   ├── tile_factory.py         # create_tile_surfaces(theme) → dict
│   └── entity_factory.py       # create_*_animator() functions
```

## Testing

```bash
# Run all sprite and animation tests
pytest tests/unit/test_sprite_sheet.py tests/unit/test_animation.py -v

# Run visual regression tests (compares rendered output to reference images)
pytest tests/integration/test_sprite_render.py -v

# Run the game to verify visually
python -m src.main
```

## Key Conventions

- All sprites authored facing **right**; flip for left-facing at runtime
- Character ` ` (space) = transparent; any other char must exist in the palette
- Frame dimensions: 16×16 (small entities, tiles), 16×32 (Super/Fire Mario), 8×8 (fireball, HUD digits)
- All sprite generation happens at **load time**, never during gameplay
- Animation durations: run=0.08s, idle=0.25s, death=0.15s (one-shot), squish=0.3s (one-shot)
