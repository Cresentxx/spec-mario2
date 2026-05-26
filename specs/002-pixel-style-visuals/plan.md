# Implementation Plan: Pixel-Style Visual Appearances

**Branch**: `002-pixel-style-visuals` | **Date**: 2026-05-27 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/002-pixel-style-visuals/spec.md`

## Summary

Create original NES-style pixel-art sprite sheets for every game object (Mario in three power states, enemies, blocks, items, environment tiles, HUD elements) and wire them into the existing but unused `SpriteSheet`/`Animator` infrastructure, replacing all placeholder solid-color surfaces with animated pixel-art rendering.

## Technical Context

**Language/Version**: Python 3.10+

**Primary Dependencies**: Pygame (latest stable release) — sprite sheet loading via `pygame.image.load`, rendering via `Surface.blit`

**Storage**: File-based — PNG sprite sheets in `assets/sprites/`, animation definitions in JSON or inline in entity modules

**Testing**: pytest — visual regression tests comparing rendered frames against reference screenshots; unit tests for animation state transitions

**Target Platform**: Desktop (Windows, macOS, Linux)

**Project Type**: Desktop game application (extending existing codebase)

**Performance Goals**: No change to existing 60fps target; sprite sheet preloading before level start; no runtime asset loading during gameplay

**Constraints**: NES-accurate proportions (16×16 base tiles); limited color palette (4-6 colors per sprite); nearest-neighbor scaling for crisp pixels; all assets preloaded per constitution

**Scale/Scope**: ~15 sprite sheets, ~60 individual frames, 3 level theme palettes, 6 entity types with animation states

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|---|---|---|
| I. Code Quality & Architecture | PASS | Sprite sheets loaded via existing `SpriteSheet` class; animation driven by existing `Animator`; no new architectural layers — wiring into existing modules |
| II. Test-First Development | PASS | Animation state transition tests planned; visual regression tests for each sprite set; rendering validation tests |
| III. User Experience Consistency | PASS | All entities get animated sprites with immediate visual feedback per state change; consistent frame rates across all animations |
| IV. Performance Standards | PASS | Sprite sheets preloaded before level start (constitution requires no runtime loading); all surfaces in memory; zero impact on 60fps target |
| V. Game Engine Modularity | PASS | Sprite data lives in `assets/sprites/` (data-driven); entity behavior unchanged; adding new sprites requires only asset files + animation config, not engine changes |
| Platform & Technology Standards | PASS | Python 3.10+, Pygame, pytest — matches constitution; PNG sprite sheets match asset pipeline requirements |
| Development Workflow & Quality Gates | PASS | Conventional commits; visual regression tests in CI; manual playtest for visual verification |

**Gate Result**: PASS — no violations.

## Project Structure

### Documentation (this feature)

```text
specs/002-pixel-style-visuals/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output (/speckit-tasks command)
```

### Source Code (repository root) — changes to existing structure

```text
src/
├── main.py              # MODIFY: replace placeholder surface creation with sprite loading
├── animation/
│   ├── sprite_sheet.py  # EXISTING: no changes needed
│   └── animator.py      # EXISTING: no changes needed
├── entities/
│   ├── player.py        # MODIFY: add SpriteSheet/Animator initialization, state-to-animation mapping
│   ├── enemy.py         # MODIFY: add per-enemy sprite loading and animation state mapping
│   ├── block.py         # MODIFY: add block sprite loading (visual only, rendered via tile_map)
│   ├── item.py          # MODIFY: add item sprite loading and animation
│   └── fireball.py      # MODIFY: add fireball rotation sprite
├── level/
│   ├── tile_map.py      # MODIFY: accept real tile surfaces instead of placeholder dict
│   └── level_data/      # EXISTING: no changes needed
├── game/
│   ├── hud.py           # MODIFY: add HUD sprite sheet rendering
│   └── screens.py       # MODIFY: add title/transition screen visuals
└── util/
    ├── asset_loader.py  # EXISTING: already handles path resolution
    └── helpers.py       # EXISTING: no changes needed

assets/
├── sprites/             # REPLACE: all placeholder PNGs with real pixel-art sprite sheets
│   ├── mario_small.png  # Small Mario: idle, walk×3, jump, death, flagpole (16×16 frames)
│   ├── mario_super.png  # Super Mario: idle, walk×3, jump, crouch, flagpole (16×32 frames)
│   ├── mario_fire.png   # Fire Mario: same set as Super, different palette (16×32 frames)
│   ├── goomba.png       # Goomba: walk×2, squished (16×16 frames)
│   ├── koopa.png        # Koopa: walk×2, shell, shell_flat (16×24 frames)
│   ├── piranha.png      # Piranha Plant: open, closed (16×16 frames)
│   ├── blocks.png       # Tile set: ground, brick, question×2, used, hard, pipe parts (16×16 tiles)
│   ├── items.png        # Items: mushroom, flower×2, coin×4, star×4, 1-up (16×16 frames)
│   ├── fireball.png     # Fireball: rotate×4 (8×8 frames)
│   ├── flagpole.png     # Flagpole: pole, base, flag, flag_down (16×16 tiles)
│   ├── environment.png  # Decorations: cloud, bush, hill variants (variable sizes)
│   └── hud.png          # HUD: digits, coin icon, text sprites (8×8 or 8×16 tiles)
├── audio/               # EXISTING: no changes
└── fonts/               # EXISTING: no changes

tests/
├── unit/
│   ├── test_animation.py     # NEW: Animator state transitions, frame cycling
│   └── test_sprite_sheet.py  # NEW: Frame extraction from sheets
├── integration/
│   ├── test_sprite_render.py # NEW: Visual regression — render entities, compare to reference
│   └── test_level_themes.py  # NEW: Verify correct palette per level theme
└── conftest.py          # MODIFY: add sprite loading fixtures
```

**Structure Decision**: Extending the existing single-project structure. No new directories or architectural layers — the change is primarily content (new PNG assets) and wiring (connecting existing SpriteSheet/Animator to existing entities). The `animation/` module is already built; this feature activates it.

## Complexity Tracking

> No violations to justify — all constitution principles are satisfied. The SpriteSheet/Animator classes already exist and match the modularity and performance requirements.
