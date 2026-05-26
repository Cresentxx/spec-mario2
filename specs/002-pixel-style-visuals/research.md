# Research: Pixel-Style Visual Appearances

**Feature**: `002-pixel-style-visuals` | **Date**: 2026-05-27

## Decision 1: Sprite Rendering Approach

**Decision**: Render all sprites at native NES resolution (256×240 buffer), then scale the entire buffer at flip time using `pygame.transform.scale()` (nearest-neighbor by default).

**Rationale**: The existing `Renderer` class already does this — it renders to a 256×240 buffer and scales up in `flip()`. This is the correct pattern for pixel art. `pygame.transform.scale()` uses nearest-neighbor interpolation, which preserves crisp pixel edges. `smoothscale()` would blur and must not be used.

**Alternatives considered**:
- Per-sprite scaling before blit: rejected because it doubles memory and adds per-sprite overhead
- `pygame.SCALED` display flag: considered, but the existing buffer approach gives more control over the exact scale factor and already works

## Decision 2: Sprite Authoring Method

**Decision**: Define all sprite pixel data as character-grid strings in Python (one character = one palette color, space = transparent). Convert to `pygame.Surface` at load time using `set_at()`.

**Rationale**: Character grids are human-readable — the sprite shape is visible directly in source code. `set_at()` is perfectly fast for 16×16 sprites generated once at startup (256 calls per frame). No external image editor or file format needed. All sprites are version-controlled as Python source.

**Alternatives considered**:
- Pre-drawn PNG files loaded at runtime: rejected because it requires an external image editor and binary assets in git
- NumPy + surfarray: rejected as overkill for 16×16 sprites; adds a dependency for no perceptible speed gain at generation time
- Procedural generation: rejected because hand-authored pixel art gives better visual control

**Example authoring format**:
```python
MARIO_SMALL_IDLE = [
    "  RRR  ",
    " RRRRR ",
    " BFFFB ",
    "BFEFFEB",
    " BFFFLB",
    "  FFFF ",
    " RRRRR ",
    "RRRBRRR",
    # ...
]
```

## Decision 3: Animation State Machine Wiring

**Decision**: Enhance the existing `Animator` class to support per-state configuration (frame duration, looping/one-shot behavior) and a `finished` property. Wire entity state enums to animation states by mapping enum values to string keys that match the `Animator`'s `state_frames` dict.

**Rationale**: The current `Animator` handles basic state-to-frame mapping but lacks per-state duration (run needs to be faster than idle) and play-once behavior (death animation should stop on last frame). These are minimal additions that don't change the class's interface for existing code.

**Alternatives considered**:
- Replace Animator entirely: rejected because the existing class is well-structured; only needs two small additions
- Per-frame duration dict: rejected in favor of per-state duration for simplicity
- Callbacks on animation end: rejected — a `finished` property the caller checks is simpler and sufficient

## Decision 4: NES Color Palette

**Decision**: Define a project color palette inspired by NES hardware limits. Use 3 colors per sprite (plus transparent) from a curated set of ~25 NES-authentic colors. Store palette as a Python dict.

**Rationale**: The NES has 54 unique colors, 3 usable per sprite tile. Using a curated subset gives visual consistency without requiring NES hardware simulation. The constraint forces clear, readable sprites — the same discipline that made NES art iconic.

**Key palette colors**:

| Name | RGB | Usage |
|------|-----|-------|
| Black | (0, 0, 0) | Outlines, hair |
| Red | (184, 32, 32) | Mario's hat/shirt |
| Skin | (248, 184, 120) | Face, hands |
| Brown | (120, 56, 32) | Hair, shoes, Goomba |
| Tan | (168, 96, 48) | Brick blocks |
| Green | (0, 144, 0) | Pipes, Koopa, 1-Up |
| Yellow | (252, 252, 0) | Coins, ? Blocks |
| White | (252, 252, 252) | Eyes, clouds, highlights |
| Orange | (216, 88, 0) | Fire Flower, accents |
| Sky Blue | (104, 136, 252) | Overworld background |
| Dark Blue | (0, 40, 120) | Underground background |
| Gray | (124, 124, 124) | Used blocks, hard blocks |

**Alternatives considered**:
- Full 54-color NES palette: rejected because most entries go unused; a curated set is easier to work with
- Modern unconstrained palette: rejected because it breaks the NES aesthetic
- Per-level theme palettes: accepted as a concept — the same sprite palettes apply, but background and tile colors shift per theme

## Decision 5: Sprite Sheet Organization

**Decision**: One sprite sheet per entity type, organized as row-per-animation-state. Generate the sheet surface at load time by compositing individual frame surfaces into a single in-memory image, then use the existing `SpriteSheet` class to extract frames.

**Rationale**: The existing `SpriteSheet` class expects a grid-based image with `get_frame(x, y)` and `get_frames_row(y, count)`. Row-per-state maps naturally to this API. Generating the sheet in memory from code-defined pixels avoids external PNG files while keeping the loading pipeline unchanged.

**Alternatives considered**:
- Keep individual PNG files: rejected because current PNGs are empty placeholders; generating from code is more maintainable
- One massive sheet for all entities: rejected because different entities have different tile sizes (16×16 vs 16×32 vs 8×8)
- Column-per-state layout: rejected because `get_frames_row()` naturally extracts a horizontal run

## Decision 6: Facing Direction Handling

**Decision**: Author all sprites facing right. Flip horizontally at runtime using `pygame.transform.flip(frame, flip_x=True, flip_y=False)` when the entity faces left.

**Rationale**: Halves the number of sprite definitions needed. The NES did the same thing. `pygame.transform.flip()` is fast on small surfaces and only called when the facing direction changes.

**Alternatives considered**:
- Author both directions: rejected because it doubles authoring effort with no visual benefit
- Flip the entire sprite sheet at load time: rejected because per-frame flipping on direction change is simpler and avoids doubling memory
