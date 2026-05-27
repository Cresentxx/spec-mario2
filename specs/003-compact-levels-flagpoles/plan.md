# Implementation Plan: Compact Level Reconstruction with Flagpoles

**Branch**: `003-compact-levels-flagpoles` | **Date**: 2026-05-27 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/003-compact-levels-flagpoles/spec.md`

## Summary

Replace the three existing 224-tile-wide level JSON files with compact 80-tile-wide versions that showcase all game features (6 block types, 3 enemy types, power-ups, pipes, platforms, flagpoles) within a dense, focused layout. Each level ends with a flagpole as a clear completion marker. No engine code changes required — only level data JSON files are modified.

## Technical Context

**Language/Version**: Python 3.10+ (game runtime), JSON (level data authoring)

**Primary Dependencies**: Pygame (latest stable) — unchanged; no new dependencies

**Storage**: 3 JSON files in `src/level/level_data/` — world_1_1.json, world_1_2.json, world_1_3.json

**Testing**: pytest for level loading validation; manual playtesting for feature coverage

**Target Platform**: Desktop (Windows, macOS, Linux)

**Project Type**: Desktop game (data-driven level design)

**Performance Goals**: 60 fps locked — smaller levels actually improve performance (fewer tiles to render, fewer enemies)

**Constraints**: NES-accurate tile grid (16x16 pixel tiles), 256x240 buffer resolution, existing engine API (loader, tile_map, entity constructors)

**Scale/Scope**: 3 level data files, each 80 tiles wide x 15 tiles tall

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Code Quality & Architecture | PASS | No engine code changes; only data files modified. Existing modular architecture preserved. |
| II. Test-First Development | PASS | Tests needed for: level loading validation (all 3 levels pass loader validation), feature coverage verification. Existing tests continue to pass. |
| III. User Experience Consistency | PASS | Controls unchanged; flagpole provides consistent level-end feedback across all 3 levels. |
| IV. Performance Standards | PASS | Compact levels = fewer entities = better performance. 80 tiles processes faster than 224 tiles. |
| V. Game Engine Modularity | PASS | This feature IS data-driven design — levels are JSON files loaded by the engine. Zero engine changes needed. |

**Gate Result**: PASS — all principles satisfied. No violations.

## Project Structure

### Documentation (this feature)

```text
specs/003-compact-levels-flagpoles/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── tasks.md             # Phase 2 output (via /speckit-tasks)
```

### Source Code (repository root)

```text
src/level/level_data/          # MODIFIED — 3 JSON files rewritten
├── world_1_1.json             # Overworld (80 tiles)
├── world_1_2.json             # Underground (80 tiles)
└── world_1_3.json             # Treetop (80 tiles)

src/                           # UNCHANGED — no engine modifications
tests/                         # NEW — level validation tests (if not existing)
```

**Structure Decision**: Single project structure. This feature only touches 3 data files in `src/level/level_data/`. No source code changes required.

## Level Design Specifications

### Level 1-1 (Overworld) — 80 x 15 tiles

**Theme**: Blue sky, green pipes, standard Mario aesthetic
**Spawn**: x=3, y=12 | **Flagpole**: tile 54 (80-26)

Layout sections (left to right):
1. **Opening ground** (tiles 0-7): Flat ground, player spawns at tile 3
2. **First blocks** (tiles 8-14): Elevated brick+question row at y=11, coin question + mushroom question
3. **Enemy zone** (tiles 15-19): Goomba patrol on ground
4. **Pipe section** (tiles 20-23): Pipe with Piranha Plant (height 2), decorative pipe
5. **Pit gap** (tiles 24-26): Ground gap, 3 tiles wide
6. **Mid-level blocks** (tiles 27-33): Hard block platform at y=9, brick row at y=11, question blocks with Star and coin
7. **Koopa zone** (tiles 34-38): Koopa Troopa patrol, brick blocks for bouncing
8. **Warp pipe** (tiles 39-41): Tall pipe (height 3) warping to 1-2
9. **Second enemy cluster** (tiles 42-46): Goomba pair, elevated question blocks
10. **Pipe corridor** (tiles 47-50): Pipe with Piranha Plant, brick gap
11. **Final run** (tiles 51-54): Ground with hard blocks leading to flagpole
12. **Flagpole** (tiles 54-79): Flagpole structure, ground continues to end

**Blocks**: coin (x3), super_mushroom (x1), star (x1)
**Enemies**: goomba (x3), koopa_troopa (x1), piranha_plant (x1)
**Pipes**: decorative (x1), piranha (x1), warp_to 1-2 (x1)

### Level 1-2 (Underground) — 80 x 15 tiles

**Theme**: Dark blue ceiling (ground tiles rows 0-1), underground atmosphere
**Spawn**: x=3, y=12 | **Flagpole**: tile 54

Layout sections:
1. **Opening corridor** (tiles 0-7): Ground with low ceiling (row 0-1 = ground)
2. **Brick corridor** (tiles 8-15): Brick row at y=6, question blocks with fire_flower and coin
3. **Goomba patrol** (tiles 16-20): Goomba on ground level
4. **Pipe room** (tiles 21-25): Pipe with Piranha Plant, hard block obstacles
5. **Pit gap** (tiles 26-28): Ground gap
6. **Elevated section** (tiles 29-35): Hard block platforms at y=8 and y=10, question block with 1-Up at y=6
7. **Koopa patrol** (tiles 36-40): Koopa Troopa, brick blocks
8. **Warp pipe** (tiles 41-43): Pipe warping to 1-3
9. **Final corridor** (tiles 44-53): Brick rows, goomba, question blocks
10. **Flagpole** (tiles 54-79): Flagpole and ground to end

**Blocks**: coin (x3), fire_flower (x1), one_up (x1)
**Enemies**: goomba (x2), koopa_troopa (x1), piranha_plant (x1)
**Pipes**: decorative (x1), piranha (x1), warp_to 1-3 (x1)

### Level 1-3 (Treetop) — 80 x 15 tiles

**Theme**: Light blue sky, hard-block platforms as treetops, moving platforms
**Spawn**: x=3, y=12 | **Flagpole**: tile 54

Layout sections:
1. **Opening treetops** (tiles 0-7): Ground with elevated hard block platforms at y=9
2. **Block row** (tiles 8-14): Brick + question blocks at y=9, question with super_mushroom
3. **First gap** (tiles 15-18): Ground gap, hard block stepping stones
4. **Moving platform zone** (tiles 19-25): Large gap crossed by horizontal moving platform at y=8
5. **Enemy zone** (tiles 26-32): Goomba and Koopa on hard block platforms, brick blocks
6. **Pipe section** (tiles 33-36): Pipe with Piranha Plant, question block with coin
7. **Vertical platform** (tiles 37-40): Vertical moving platform, hard blocks
8. **Warp pipe** (tiles 41-43): Pipe warping to 1-1 (bonus replay)
9. **Koopa zone** (tiles 44-49): Koopa Troopa, elevated bricks, question block with coin
10. **Final run** (tiles 50-53): Hard block bridge to flagpole
11. **Flagpole** (tiles 54-79): Flagpole and ground to end

**Blocks**: coin (x3), super_mushroom (x1)
**Enemies**: goomba (x1), koopa_troopa (x2), piranha_plant (x1)
**Platforms**: horizontal (x1), vertical (x1)
**Pipes**: piranha (x1), warp_to 1-1 (x1)

### Flagpole Implementation Notes

The engine flagpole detection (`_check_flagpole` in main.py) uses:
```python
flagpole_x = self.tile_map.width - 26  # tile 54 for 80-tile level
```

The flagpole must be represented in the tile_map using:
- `f` at row 4 (flagpole_top) — the ornamental ball at the top
- `F` at rows 5-12 (flagpole segments) — the pole shaft

The ground (rows 13-14) continues under the flagpole. The `flagpole_x` field in JSON is informational — the engine ignores it and computes from tile_map width.

## Complexity Tracking

> No violations. Constitution check passes all gates.
