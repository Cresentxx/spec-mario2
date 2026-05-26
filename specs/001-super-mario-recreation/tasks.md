# Tasks: Super Mario Bros First Three Levels

**Input**: Design documents from `/specs/001-super-mario-recreation/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Included per constitution principle II (Test-First Development is MANDATORY).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Source**: `src/` at repository root
- **Tests**: `tests/` at repository root
- **Assets**: `assets/` at repository root
- **Build**: `build/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure per plan.md (src/engine/, src/entities/, src/physics/, src/animation/, src/level/, src/game/, src/util/, assets/sprites/, assets/audio/, assets/fonts/, tests/unit/, tests/integration/, build/)
- [X] T002 Create requirements.txt with pygame and pytest dependencies in repo root
- [X] T003 [P] Create src/main.py entry point with basic Pygame window initialization (768x720, "Super Mario Bros" title)
- [X] T004 [P] Create pyproject.toml with linter configuration (zero warnings policy per constitution)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core engine systems that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create src/physics/constants.py with all named physics constants from research.md (gravity values, max speeds, acceleration, jump velocities, friction)
- [X] T006 [P] Create src/util/asset_loader.py with PyInstaller-safe path resolution (sys._MEIPASS fallback) per contracts/build-distribution.md
- [X] T007 [P] Create src/animation/sprite_sheet.py for sprite sheet loading and frame extraction via pygame.Surface.subsurface()
- [X] T008 [P] Create src/animation/animator.py with state-machine animation controller (state → frame list, per-state frame duration, reset on state change)
- [X] T009 Create src/engine/game_loop.py with fixed-timestep accumulator pattern per research.md (1/60s physics step, 0.1s accumulator cap)
- [X] T010 [P] Create src/engine/renderer.py with rendering abstraction layer (clear, draw sprite, draw tile, flip buffers, scale NES resolution to window)
- [X] T011 [P] Create src/engine/input.py with keyboard input handler (arrow/WASD movement, space jump, shift run, escape pause)
- [X] T012 [P] Create src/engine/camera.py with horizontal scrolling camera (follow player, clamp to level bounds)
- [X] T013 Create src/physics/collision.py with separate-axis AABB tile collision detection per research.md (move X resolve X, move Y resolve Y, grid-based tile lookup)
- [X] T014 Create src/physics/movement.py with movement resolution using named constants from src/physics/constants.py
- [X] T015 Create src/level/loader.py for JSON level file parsing per contracts/level-data-schema.md (tile_map, blocks, enemies, pipes, platforms, player_spawn)
- [X] T016 [P] Create src/level/tile_map.py for tile map data structure and rendering (tile grid, tile legend lookup, tile rendering with camera offset)
- [X] T017 [P] Create src/engine/audio.py for audio playback management (load WAV/OGG, play/stop, volume control, preload before level start)
- [X] T018 [P] Create src/game/game_state.py with global game state management per data-model.md (lives, score, coins, timer, current_world/level, game_phase state machine)
- [X] T019 [P] Create src/util/helpers.py with shared utility functions (Vector2D class, grid-to-world conversion, world-to-grid conversion)
- [X] T020 [P] Create tests/conftest.py with Pygame test fixtures (headless Pygame init, mock display surface, test clock)

**Checkpoint**: Foundation ready — user story implementation can now begin in parallel

---

## Phase 3: User Story 1 — Run and Jump Through World 1-1 (Priority: P1) MVP

**Goal**: Player can start the game, run, jump, stomp Goombas and Koopa Troopas, collect coins and mushrooms, break bricks as Super Mario, and complete World 1-1 by reaching the flagpole with a score tally.

**Independent Test**: A player can start the game, complete World 1-1 from start to flagpole, and see a score tally screen. Every block, pipe, enemy, and gap matches the original layout.

### Tests for User Story 1

- [X] T021 [P] [US1] Create tests/unit/test_physics.py for physics calculations (acceleration, max speed capping, jump arc, gravity values match research.md constants)
- [X] T022 [P] [US1] Create tests/unit/test_collision.py for collision detection edge cases (wall stop, floor land, ceiling bump, corner cases, one-way platform)
- [X] T023 [P] [US1] Create tests/unit/test_player.py for player state transitions (Small→Super→Fire→Small on damage, Small→Dead on damage, invincibility timer)
- [X] T024 [P] [US1] Create tests/unit/test_scoring.py for score and coin logic (stomp 100pts, coin 200pts, 100 coins = extra life, flagpole height bonus)
- [X] T025 [P] [US1] Create tests/unit/test_state_machine.py for enemy state machines (Goomba WALKING→SQUISHED, Koopa WALKING→SHELL_IDLE→SHELL_MOVING)
- [X] T026 [P] [US1] Create tests/integration/test_level_load.py for level loading (parse world_1_1.json, correct tile count, enemy spawn positions, block content)
- [X] T027 [P] [US1] Create tests/integration/test_game_loop.py for game loop integration (fixed timestep produces deterministic positions, accumulator caps correctly)
- [X] T028 [P] [US1] Create tests/integration/test_game_over.py for death/game over flow (pit death costs life, 0 lives → game over, timer expiry costs life)

### Implementation for User Story 1

- [X] T029 [P] [US1] Create src/entities/player.py with Mario movement, jumping, and power states per data-model.md (acceleration/deceleration, variable-height jump, Small/Super/Fire/Dead states, bounding box 16x16 Small / 16x32 Super)
- [X] T030 [P] [US1] Create src/entities/block.py with ? Block, Brick Block, and Used Block behaviors per data-model.md (question block spawns item then becomes used, brick breaks for Super Mario, bump animation)
- [X] T031 [P] [US1] Create src/entities/enemy.py with Goomba and Koopa Troopa AI per data-model.md (Goomba walks and gets squished, Koopa walks → shell idle → shell moving, shell kicks other enemies)
- [X] T032 [P] [US1] Create src/entities/item.py with Super Mushroom and Coin behaviors per data-model.md (mushroom emerges then moves rightward bouncing off walls, coin instant collect or fly-up animation from block)
- [X] T033 [US1] Create src/game/hud.py for HUD rendering per spec FR-008 (score, coin count with "x" prefix, world/level number, countdown timer, update within same frame)
- [X] T034 [US1] Create src/level/level_data/world_1_1.json with complete World 1-1 tile layout per contracts/level-data-schema.md and original NES level data (224x15 tiles, all ? blocks, bricks, pipes, gaps, enemy positions, checkpoint, flagpole)
- [X] T035 [US1] Create src/game/screens.py with title screen ("Press Start"), death animation, and level-end tally display
- [X] T036 [US1] Implement checkpoint system in src/entities/player.py (activate midpoint flag when passed, death after checkpoint respawns at midpoint)
- [X] T037 [US1] Implement flagpole sequence in src/entities/player.py (slide down, flag lowers, height-based score bonus per spec FR-011, level-end tally)
- [X] T038 [US1] Wire all US1 components together in src/main.py (game loop with player, enemies, blocks, items, HUD, camera, level data, title→play→complete flow)

**Checkpoint**: At this point, World 1-1 should be fully playable end-to-end — run, jump, stomp, collect, reach flagpole, see tally

---

## Phase 4: User Story 2 — Complete World 1-2 Underground (Priority: P2)

**Goal**: Player can enter the pipe at the end of World 1-1, play through World 1-2's underground section with its dark theme and Piranha Plants, and either exit normally or discover the warp zone.

**Independent Test**: A player can enter the pipe at the end of World 1-1, play through World 1-2 with its underground palette and unique enemy placement, and exit or find the warp zone.

### Tests for User Story 2

- [X] T039 [P] [US2] Add Piranha Plant state machine tests in tests/unit/test_enemy.py (HIDDEN→EMERGING→VISIBLE→RETREATING→HIDDEN cycle, does not emerge if Mario on pipe)
- [X] T040 [P] [US2] Add pipe entry and level transition tests in tests/integration/test_level_load.py (pipe warps to correct target level, transition plays, state carries over)

### Implementation for User Story 2

- [X] T041 [P] [US2] Add Piranha Plant enemy type in src/entities/enemy.py per data-model.md (emerge/retreat on timer, damage on contact, suppress if Mario standing on pipe)
- [X] T042 [US2] Implement pipe entry/exit mechanics in src/level/loader.py and src/entities/block.py (detect enterable pipes, play transition animation, load target level)
- [X] T043 [US2] Add underground theme rendering in src/level/tile_map.py (dark background, blue bricks palette, different tile colors per theme enum)
- [X] T044 [US2] Create src/level/level_data/world_1_2.json with complete World 1-2 tile layout per contracts/level-data-schema.md (underground theme, low ceilings, pipes with Piranha Plants, warp zone area)
- [X] T045 [US2] Implement warp zone logic in src/game/game_state.py (numbered pipes → target world jump, out-of-scope worlds show "not available" and return player)
- [X] T046 [US2] Wire US2 components in src/main.py (World 1-1 completion → pipe transition → World 1-2 loading with underground theme, warp zone pipes functional)

**Checkpoint**: World 1-2 is playable end-to-end with underground theme, Piranha Plants, pipe transitions, and warp zone

---

## Phase 5: User Story 3 — Complete World 1-3 Treetops (Priority: P3)

**Goal**: Player can navigate World 1-3's elevated platforms and moving lifts, reach the castle, trigger the bridge collapse, and see "World 1 Clear".

**Independent Test**: A player can play through World 1-3, ride moving platforms across gaps, reach the castle, and see the bridge collapse and clear message.

### Tests for User Story 3

- [X] T047 [P] [US3] Add moving platform tests in tests/unit/test_collision.py (player rides platform, platform reverses at range bounds, player falls off at edge)
- [X] T048 [P] [US3] Add castle sequence integration test in tests/integration/test_game_loop.py (enter castle, bridge collapses, "World 1 Clear" displays, returns to title)

### Implementation for User Story 3

- [X] T049 [P] [US3] Create src/entities/platform.py with moving platform per data-model.md (horizontal/vertical path, range_min/range_max, carry player while standing, reverse at bounds)
- [X] T050 [US3] Add treetop theme rendering in src/level/tile_map.py (outdoor palette, elevated platform visuals, castle tiles at end)
- [X] T051 [US3] Create src/level/level_data/world_1_3.json with complete World 1-3 tile layout per contracts/level-data-schema.md (treetop theme, elevated platforms, moving lifts, castle structure)
- [X] T052 [US3] Implement castle end sequence in src/game/screens.py (enter castle, bridge collapse animation, "World 1 Clear" message, return to title)
- [X] T053 [US3] Wire US3 components in src/main.py (World 1-2 → World 1-3 transition, moving platforms, castle end sequence, full World 1 flow complete)

**Checkpoint**: All three levels are playable end-to-end: World 1-1 → 1-2 → 1-3 → World 1 Clear

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Completing remaining items, cross-cutting features, and packaging

- [X] T054 [P] Add Fire Flower and fireball shooting in src/entities/item.py (stationary flower, fireballs travel horizontally, defeat enemies on contact)
- [X] T055 [P] Add Star invincibility in src/entities/item.py (temporary invincibility, flashing colors, defeat enemies on contact)
- [X] T056 [P] Add 1-Up Mushroom in src/entities/item.py (same movement as Super Mushroom, awards extra life)
- [X] T057 [P] Add pause screen in src/game/screens.py (freeze gameplay, display "PAUSED", resume on press)
- [X] T058 [P] Add game over screen in src/game/screens.py ("GAME OVER" display, return to title after timeout or press)
- [X] T059 [P] Create placeholder sprite sheets in assets/sprites/ (Mario all states, Goomba, Koopa, blocks, items, HUD numbers, flagpole)
- [X] T060 [P] Create placeholder audio assets in assets/audio/ (jump.wav, coin.wav, stomp.wav, powerup.wav, death.wav, level_complete.wav, music tracks)
- [X] T061 Integrate sound effects into all game events via src/engine/audio.py (jump, coin, stomp, power-up, death, block hit, level complete)
- [X] T062 [P] Create build/build.py and build/mario.spec for PyInstaller --onefile packaging per contracts/build-distribution.md (asset bundling, console=False, sys._MEIPASS path resolution)
- [X] T063 Performance optimization pass in src/engine/ (asset preloading verification, entity pooling, frame budget measurement, no runtime loading during gameplay)
- [X] T064 Run quickstart.md validation end-to-end (setup, run game, run tests with pytest, build executable)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion — BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) — No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) — Uses pipe/transition infrastructure that may share code with US1's pipe rendering, but independently testable with its own level data
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) — Moving platform entity is self-contained; independently testable with its own level data

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Entity modules before game logic wiring
- Level data can be created in parallel with entities
- Final wiring task in each phase depends on all other tasks in that phase

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T003, T004)
- All Foundational tasks marked [P] can run in parallel within Phase 2 (T006-T008, T010-T012, T016-T020)
- Once Foundational phase completes, user stories can proceed in parallel if team capacity allows
- All test tasks within a story marked [P] can run in parallel
- Entity modules within a story marked [P] can run in parallel (player, enemy, block, item)
- Level data JSON files can be created in parallel with entity implementation

---

## Parallel Example: User Story 1

```text
# Launch all tests for User Story 1 together:
T021: tests/unit/test_physics.py
T022: tests/unit/test_collision.py
T023: tests/unit/test_player.py
T024: tests/unit/test_scoring.py
T025: tests/unit/test_state_machine.py
T026: tests/integration/test_level_load.py
T027: tests/integration/test_game_loop.py
T028: tests/integration/test_game_over.py

# Launch all entity modules for User Story 1 together:
T029: src/entities/player.py
T030: src/entities/block.py
T031: src/entities/enemy.py
T032: src/entities/item.py

# Then sequentially:
T033: src/game/hud.py (after entities for integration)
T034: src/level/level_data/world_1_1.json (independent, can be parallel with entities)
T035: src/game/screens.py (after entities)
T036-T037: checkpoint and flagpole (in player.py)
T038: Wire everything in src/main.py (depends on ALL above)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL — blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Play through World 1-1 end-to-end
5. Run all US1 tests — confirm pass

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Play World 1-1 independently → MVP!
3. Add User Story 2 → Play World 1-2 with underground theme → Demo
4. Add User Story 3 → Complete full World 1 flow → Demo
5. Add Polish → Full game with sound, packaging, performance → Ship

### Task Counts Per Story

| Story | Tasks | Tests | Implementation |
|---|---|---|---|
| Setup | 4 | 0 | 4 |
| Foundational | 16 | 0 | 16 |
| US1 — World 1-1 | 18 | 8 | 10 |
| US2 — World 1-2 | 8 | 2 | 6 |
| US3 — World 1-3 | 7 | 2 | 5 |
| Polish | 11 | 0 | 11 |
| **Total** | **64** | **12** | **52** |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing (constitution principle II)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Physics constants in src/physics/constants.py are the single source of truth — no magic numbers
- All asset loads must go through src/util/asset_loader.py for PyInstaller compatibility
