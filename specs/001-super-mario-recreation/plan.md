# Implementation Plan: Super Mario Bros First Three Levels

**Branch**: `001-super-mario-recreation` | **Date**: 2026-05-27 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-super-mario-recreation/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

Recreate the first three levels of the original Super Mario Bros (World 1-1, 1-2, 1-3) using Pygame with NES-accurate physics, faithful tile layouts, enemy AI, and power-up mechanics. The game will be packaged as a standalone executable via PyInstaller for Windows, macOS, and Linux distribution.

## Technical Context

**Language/Version**: Python 3.10+

**Primary Dependencies**: Pygame (latest stable release)

**Storage**: File-based — JSON level data files, sprite sheets (PNG texture atlases), audio files (WAV/OGG)

**Testing**: pytest with pygame-specific test helpers; unit, integration, and visual regression tests

**Target Platform**: Desktop (Windows, macOS, Linux) — standalone executable via PyInstaller

**Project Type**: Desktop game application

**Performance Goals**: Locked 60fps with zero frame drops; level load under 2 seconds

**Constraints**: Input latency <2 frames (~33ms); no runtime asset loading during gameplay; offline-capable; single-file executable distribution

**Scale/Scope**: 3 levels, ~10 entity types, NES resolution (256×240 logical, scaled up for display)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|---|---|---|
| I. Code Quality & Architecture | PASS | Modular entity-component architecture planned; physics constants named; game state separated from rendering |
| II. Test-First Development | PASS | pytest framework selected; collision, physics, state machines, scoring all planned for test coverage |
| III. User Experience Consistency | PASS | Fixed-timestep loop ensures consistent physics; immediate visual/audio feedback planned per action |
| IV. Performance Standards | PASS | 60fps target with accumulator pattern; asset preloading; entity pooling; no runtime loading |
| V. Game Engine Modularity | PASS | JSON level data (not hardcoded); entity behavior data-driven; asset manifest; rendering abstracted |
| Platform & Technology Standards | PASS | Python 3.10+, Pygame, pytest, PyInstaller — all match constitution |
| Development Workflow & Quality Gates | PASS | Conventional commits, test gates, manual playtest gate all planned |

**Gate Result**: PASS — no violations.

## Project Structure

### Documentation (this feature)

```text
specs/001-super-mario-recreation/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output (/speckit-tasks command)
```

### Source Code (repository root)

```text
src/
├── main.py              # Entry point, game loop, Pygame init
├── engine/
│   ├── game_loop.py     # Fixed-timestep loop with accumulator
│   ├── renderer.py      # Rendering abstraction layer
│   ├── audio.py         # Audio playback manager
│   ├── input.py         # Input handler (keyboard/gamepad)
│   └── camera.py        # Scrolling camera system
├── entities/
│   ├── player.py        # Mario — movement, jumping, power states
│   ├── enemy.py         # Goomba, Koopa Troopa, Piranha Plant
│   ├── block.py         # ? Block, Brick Block, Used Block
│   ├── item.py          # Mushroom, Fire Flower, Coin, Star, 1-Up
│   └── platform.py      # Moving platform / lift
├── physics/
│   ├── constants.py     # Named physics constants (gravity, speeds, etc.)
│   ├── collision.py     # Separate-axis AABB tile collision
│   └── movement.py      # Movement resolution with physics params
├── animation/
│   ├── sprite_sheet.py  # Sprite sheet loader and frame extractor
│   └── animator.py      # State-machine animation controller
├── level/
│   ├── loader.py        # JSON level file parser
│   ├── tile_map.py      # Tile map data structure and rendering
│   └── level_data/      # JSON level definition files
│       ├── world_1_1.json
│       ├── world_1_2.json
│       └── world_1_3.json
├── game/
│   ├── game_state.py    # Global game state (lives, score, coins, world)
│   ├── hud.py           # HUD rendering (score, coins, timer, world)
│   ├── screens.py       # Title screen, game over, level transition
│   └── save.py          # (Stub) Future save/load — out of scope
└── util/
    ├── asset_loader.py  # Asset manifest + path resolver (PyInstaller-safe)
    └── helpers.py       # Shared utility functions

assets/
├── sprites/             # Sprite sheet PNGs
├── audio/               # WAV/OGG sound effects and music
└── fonts/               # Bitmap fonts for HUD/text

tests/
├── unit/
│   ├── test_physics.py
│   ├── test_collision.py
│   ├── test_player.py
│   ├── test_enemy.py
│   ├── test_scoring.py
│   └── test_state_machine.py
├── integration/
│   ├── test_level_load.py
│   ├── test_game_loop.py
│   └── test_game_over.py
└── conftest.py          # Pygame test fixtures and helpers

build/
├── mario.spec           # PyInstaller spec file
└── build.py             # Build script for executable
```

**Structure Decision**: Single project structure. The game is a standalone desktop application with a clear separation between engine systems (`engine/`), game entities (`entities/`), physics (`physics/`), level data (`level/`), game state management (`game/`), and utilities (`util/`). Assets are external data files, not Python code. Tests mirror the source structure.

## Complexity Tracking

> No violations to justify — all constitution principles are satisfied by the planned architecture.
