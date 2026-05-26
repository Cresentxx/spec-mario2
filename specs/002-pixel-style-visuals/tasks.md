# Tasks: Pixel-Style Visual Appearances

**Input**: Design documents from `/specs/002-pixel-style-visuals/`

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/animation-contracts.md, quickstart.md

**Tests**: Not explicitly requested in the spec. Test tasks are omitted.

**Organization**: Tasks grouped by user story for independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the sprites module and core infrastructure for pixel art generation.

- [x] T001 Create `src/sprites/` module with `__init__.py`
- [x] T002 Define NES color palette constants in `src/sprites/palette.py` — a dict mapping single-character keys to RGB tuples, plus named constants for commonly used colors (red, skin, brown, green, yellow, white, black, orange, sky_blue, dark_blue, gray, tan)
- [x] T003 Create `src/sprites/sprite_generator.py` implementing `SpriteGenerator` class per contract: `__init__(palette)` stores palette, `create_frame(pixel_grid)` converts a character grid list to a `pygame.Surface` with SRCALPHA using `set_at()`, `create_sheet(state_frames, tile_width, tile_height)` composites frames into a single in-memory surface and returns `(sheet_surface, state_layout_dict)`
- [x] T004 [P] Create `src/sprites/helpers.py` with `flip_sprite(surface)` function that returns a horizontally-flipped copy via `pygame.transform.flip(surface, True, False)`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Enhance the Animator and create entity factory infrastructure — MUST complete before any user story work.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [x] T005 Enhance `src/animation/animator.py` per Contract 2: add `_state_config: dict[str, AnimationConfig]` internal storage, add `configure_state(state, frame_duration, looping=True)` method, modify `update(dt)` to respect per-state duration and stop on last frame for non-looping animations, add `finished` property that returns `True` when a non-looping animation has reached its last frame
- [x] T006 Write unit tests for enhanced Animator in `tests/unit/test_animation.py` — test per-state duration, looping vs one-shot behavior, `finished` property, state transition resets frame index and timer, cycling through all frames
- [x] T007 Write unit tests for SpriteGenerator in `tests/unit/test_sprite_generator.py` — test `create_frame()` produces correct dimensions and pixel colors from a grid, test `create_sheet()` returns correct surface dimensions and state layout, test error on invalid characters
- [x] T008 Create `src/sprites/entity_factory.py` with stub functions per Contract 3: `create_player_animator(power_state)`, `create_goomba_animator()`, `create_koopa_animator()`, `create_piranha_animator()`, `create_item_animator(item_type)`, `create_fireball_animator()` — each returning a placeholder Animator that will be filled in by user story tasks
- [x] T009 Create `src/sprites/tile_factory.py` with stub function `create_tile_surfaces(theme)` per Contract 4 — returning the existing placeholder tile surfaces initially

**Checkpoint**: Foundation ready — sprite generation, animation, and factory stubs are in place. User story implementation can now begin.

---

## Phase 3: User Story 1 — Mario Pixel Art Sprites (Priority: P1) 🎯 MVP

**Goal**: Replace all Mario placeholder surfaces with animated pixel-art sprites in Small, Super, and Fire power states.

**Independent Test**: Start the game, see Mario rendered as a pixel-art character. Hold right to see a walk cycle. Jump to see a jump frame. Collect a Super Mushroom to see Mario grow with a new sprite set. Collect a Fire Flower to see a third palette.

### Implementation for User Story 1

- [x] T010 [US1] Author Small Mario pixel grids in `src/sprites/mario_sprites.py` — define character-grid constants for: idle (1 frame), run cycle (3 frames), jump (1 frame), death (1 frame), flagpole_slide (1 frame). Each grid is 16×16 pixels using palette keys. All sprites face right.
- [x] T011 [P] [US1] Author Super Mario pixel grids in `src/sprites/mario_sprites.py` — same animation states as Small Mario but 16×32 pixels (idle, run×3, jump, crouch, flagpole). Distinct visual appearance with different outfit proportions.
- [x] T012 [P] [US1] Author Fire Mario pixel grids in `src/sprites/mario_sprites.py` — same frame set and dimensions as Super Mario (16×32) but with a different color palette (white/red instead of red/blue).
- [x] T013 [US1] Implement `create_player_animator(power_state)` in `src/sprites/entity_factory.py` — load the correct sprite grids based on `PowerState` enum, generate frames via `SpriteGenerator`, build `state_frames` dict mapping state strings ("idle", "run", "jump", "death", "flagpole", "crouch") to frame lists, configure per-state durations (run=0.08s, idle=0.25s, jump=single-frame non-looping, death=0.15s non-looping, flagpole=0.1s non-looping)
- [x] T014 [US1] Wire animation into `src/entities/player.py` — import `Animator`, add `self.animator` field initialized via `create_player_animator(PowerState.SMALL)`, add `update()` call to `animator.update(dt)`, derive animation state from player physics (grounded+no velocity→"idle", grounded+moving→"run", airborne→"jump", flagpole_sliding→"flagpole", dead→"death"), add `get_sprite()` method that returns `animator.get_current_frame()` (flipped if facing left)
- [x] T015 [US1] Add power-state sprite transition in `src/entities/player.py` — when `PowerState` changes, re-create the animator via `create_player_animator(new_state)`, preserving the current facing direction
- [x] T016 [US1] Replace Mario placeholder rendering in `src/main.py` — remove `create_placeholder_player_surface()` and related placeholder code, replace `player_surface` usage in the render loop with `player.get_sprite()`, remove `player_height` placeholder logic

**Checkpoint**: Mario is fully animated with pixel-art sprites in all three power states. Game is playable with visible Mario animations.

---

## Phase 4: User Story 2 — Enemy Pixel Art Sprites (Priority: P2)

**Goal**: Replace all enemy placeholder surfaces with animated pixel-art sprites for Goombas, Koopa Troopas, and Piranha Plants.

**Independent Test**: Load a level with enemies. See each enemy type rendered as a distinct pixel-art character. Watch walk animations. Stomp a Goomba to see the squish frame. Stomp a Koopa to see the shell appear.

### Implementation for User Story 2

- [x] T017 [US2] Author Goomba pixel grids in `src/sprites/enemy_sprites.py` — walking cycle (2 frames, 16×16, brown mushroom-shaped) and squished/death frame (1 frame, flattened). All face right.
- [x] T018 [P] [US2] Author Koopa Troopa pixel grids in `src/sprites/enemy_sprites.py` — walking cycle (2 frames, 16×24 green shell), shell idle (1 frame, 16×16), shell moving (1 frame, 16×16, with motion lines or slight lean). All face right.
- [x] T019 [P] [US2] Author Piranha Plant pixel grids in `src/sprites/enemy_sprites.py` — open jaw (1 frame, 16×16) and closed jaw (1 frame, 16×16). Green with white teeth/red interior.
- [x] T020 [US2] Implement `create_goomba_animator()` in `src/sprites/entity_factory.py` — generate frames from Goomba grids, map states: "walking" (looping, 0.12s), "squished" (non-looping, 0.3s hold). Configure per-state durations.
- [x] T021 [P] [US2] Implement `create_koopa_animator()` in `src/sprites/entity_factory.py` — map states: "walking" (looping, 0.12s), "shell_idle" (single frame), "shell_moving" (single frame, or 2-frame wobble at 0.08s).
- [x] T022 [P] [US2] Implement `create_piranha_animator()` in `src/sprites/entity_factory.py` — map states: "emerging"/"visible"/"retreating" → open jaw, "hidden" → no frame (not rendered).
- [x] T023 [US2] Wire animation into `src/entities/enemy.py` — add animator field to each enemy class (Goomba, KoopaTroopa, PiranhaPlant), call `animator.update(dt)` in each enemy's update method, map GoombaState/KoopaState/PiranhaState enums to animation state strings, add `get_sprite()` method returning current frame (flipped if facing left)
- [x] T024 [US2] Replace enemy placeholder rendering in `src/main.py` — remove `create_placeholder_enemy_surface()` and the `enemy_surfaces` dict, replace enemy rendering in the game loop with `enemy.get_sprite()` calls

**Checkpoint**: All enemies are rendered with distinct pixel-art sprites and animations. Stomping produces correct visual feedback.

---

## Phase 5: User Story 3 — Block & Item Pixel Art Sprites (Priority: P3)

**Goal**: Replace block and item placeholder surfaces with pixel-art sprites including animations for ? Block shimmer, brick shatter, coin spin, mushroom bounce, and flower color cycle.

**Independent Test**: Play through a level. See ? Blocks with shimmering question marks. Hit one to see the bounce and used-block visual. Watch a mushroom spawn and bounce along the ground. See coins spin when collected.

### Implementation for User Story 3

- [x] T025 [US3] Author block tile pixel grids in `src/sprites/block_sprites.py` — ground tile (16×16 brown/tan pattern), brick (16×16 red-brown mortar pattern), question block normal (16×16 yellow with "?" mark), question block shimmer (16×16 variant with highlight), used block (16×16 dark gray flat), hard block (16×16 dark stone pattern), pipe tiles (top-left, top-right, body-left, body-right — all 16×16 green with shading)
- [x] T026 [P] [US3] Author item pixel grids in `src/sprites/item_sprites.py` — Super Mushroom (16×16 red-spotted cap, 1 frame), Fire Flower (16×16, 2 frames for color cycling), coin spinning (4 frames, 16×16 golden circle rotating), coin sparkle (1 frame, static embedded coin), Star (16×16, 2-4 frames for color cycling flash), 1-Up Mushroom (16×16 green-spotted cap, 1 frame)
- [x] T027 [P] [US3] Author fireball pixel grids in `src/sprites/item_sprites.py` — fireball rotation (4 frames, 8×8 bright orange/red)
- [x] T028 [US3] Implement `create_tile_surfaces(theme)` in `src/sprites/tile_factory.py` — generate tile surfaces from block sprites using `SpriteGenerator`, apply theme-specific palette overrides for "overworld" (bright green pipes, blue sky bg), "underground" (dark blue bg, blue-tinted tiles), "treetop" (lighter green bg, varied greens). Return dict mapping tile type strings to surfaces.
- [x] T029 [US3] Implement `create_item_animator(item_type)` in `src/sprites/entity_factory.py` — generate frames per item type, map states: "spawning" (non-looping emergence), "active" (looping: mushroom bounce 0.08s, flower cycle 0.2s, coin not animated, star flash 0.1s), "collected" (non-looping sparkle, 0.2s)
- [x] T030 [P] [US3] Implement `create_fireball_animator()` in `src/sprites/entity_factory.py` — 4-frame rotation at 0.06s looping
- [x] T031 [US3] Wire animation into `src/entities/item.py` — add animator field, update animator in item's update method, map item states to animation states, add `get_sprite()` method
- [x] T032 [US3] Wire fireball animation into `src/entities/fireball.py` — add animator, 4-frame rotation cycling
- [x] T033 [US3] Replace block/item placeholder rendering in `src/main.py` — remove `create_placeholder_tile_surfaces()` and `create_placeholder_item_surface()`, replace `tile_surfaces` with `create_tile_surfaces(theme)` call, replace item rendering with `item.get_sprite()`
- [x] T034 [US3] Wire tile theme selection into level loading in `src/main.py` — determine theme from level data ("world_1_1" → "overworld", "world_1_2" → "underground", "world_1_3" → "treetop"), pass theme to `create_tile_surfaces()`

**Checkpoint**: Blocks and items are fully rendered with pixel-art sprites. ? Blocks shimmer, bricks shatter, items animate correctly. Level themes have distinct color palettes.

---

## Phase 6: User Story 4 — Environment & HUD Pixel Art (Priority: P4)

**Goal**: Complete the visual experience with environment decorations (clouds, bushes, hills, flagpole) and HUD sprites, giving each level a cohesive retro theme.

**Independent Test**: Load World 1-1 and see pixel-art clouds and bushes in the background. Reach the flagpole and see it rendered with a flag that lowers. See the HUD rendered with bitmap-style digits. Switch to World 1-2 and see the underground dark theme. Switch to World 1-3 and see the treetop theme.

### Implementation for User Story 4

- [x] T035 [US4] Author environment pixel grids in `src/sprites/environment_sprites.py` — cloud small (24×16 white fluffy), cloud medium (32×16), cloud large (48×16), bush small (24×16 green), bush medium (32×16), bush large (48×16), hill small (48×32 green mound), hill large (80×48), castle (variable)
- [x] T036 [P] [US4] Author flagpole pixel grids in `src/sprites/environment_sprites.py` — pole segment (8×16 gray), pole top ball (8×8 gold/white), flag triangle (16×16 green/white), flag down position (16×16 variant), flag base block (16×16)
- [x] T037 [P] [US4] Author HUD pixel grids in `src/sprites/hud_sprites.py` — digits 0-9 (each 8×8 white on transparent), coin icon (8×8 golden spinning coin, 2 frames), "×" multiplier symbol (8×8), "MARIO" text banner, "WORLD" text banner, "TIME" text banner, "GAME OVER" text
- [x] T038 [US4] Add environment decoration rendering to `src/level/tile_map.py` — extend the tile legend to include decoration characters (cloud, bush, hill positions), render decoration sprites at their grid positions using `renderer.draw_tile()` with larger multi-tile surfaces where needed
- [x] T039 [US4] Replace flagpole placeholder rendering in `src/main.py` — load flagpole sprites from `environment_sprites.py`, render pole segments, top ball, flag, and base block. Add flag-lowering animation state that updates flag position when Mario touches the pole.
- [x] T040 [US4] Replace HUD placeholder rendering in `src/game/hud.py` — load HUD digit sprites from `hud_sprites.py`, render score/coins/world/time using digit sprites instead of `pygame.font`, render coin icon with spinning animation, align all HUD elements to match NES layout (top of screen, left-center-right columns)
- [x] T041 [US4] Apply level-specific background colors in `src/main.py` — overworld: sky blue `(104, 136, 252)`, underground: dark blue `(0, 0, 40)`, treetop: light blue `(104, 200, 252)`. Set background color during level load based on theme.

**Checkpoint**: All environment elements and HUD are rendered with pixel-art sprites. Each level has a distinct visual theme. The game has a complete, cohesive retro aesthetic.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final cleanup, performance validation, and visual polish across all user stories.

- [x] T042 Add power-up visual transition effect in `src/entities/player.py` — brief flash/blink animation (3-4 frames of alternating visibility) when transitioning between Small/Super/Fire states, completing within 0.5 seconds per SC-006
- [x] T043 [P] Add brick shatter particle effect in `src/main.py` or `src/sprites/environment_sprites.py` — when a brick block is broken by Super/Fire Mario, spawn 4 debris particle sprites that fly outward and fade
- [x] T044 [P] Add coin collection sparkle effect — when a coin is collected, display a brief spinning coin animation (4 frames from `item_sprites.py`) floating upward from the collection point
- [x] T045 Remove all remaining placeholder surface creation code from `src/main.py` — delete `create_placeholder_player_surface()`, `create_placeholder_enemy_surface()`, `create_placeholder_item_surface()`, `create_placeholder_tile_surfaces()`, and the inline moving platform surface creation. Ensure no placeholder code path remains.
- [x] T046 Validate performance — run the game through all three levels with 10+ animated sprites on screen, verify 60fps is maintained with no stuttering per SC-002
- [x] T047 Run quickstart.md validation — follow the quickstart guide step by step to confirm all code examples work and the described workflow produces correct results

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational (Phase 2)**: Depends on Phase 1 completion — BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Phase 2 — no dependencies on other stories
- **User Story 2 (Phase 4)**: Depends on Phase 2 — no dependencies on US1
- **User Story 3 (Phase 5)**: Depends on Phase 2 — no dependencies on US1/US2
- **User Story 4 (Phase 6)**: Depends on Phase 2 — no dependencies on US1/US2/US3
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **US1 (Mario sprites)**: Independent — can start after Foundational
- **US2 (Enemy sprites)**: Independent — can start after Foundational, no dependency on US1
- **US3 (Block & Item sprites)**: Independent — can start after Foundational, no dependency on US1/US2
- **US4 (Environment & HUD)**: Independent — can start after Foundational, no dependency on US1/US2/US3

### Within Each User Story

- Sprite authoring (pixel grids) can be parallelized across entity types
- Factory implementation depends on sprite grids being authored
- Entity wiring depends on factory being implemented
- main.py cleanup depends on entity wiring being complete

### Parallel Opportunities

- T002, T003, T004 can run in parallel (different files in Phase 1)
- T006, T007 can run in parallel (different test files in Phase 2)
- T010, T011, T012 can run in parallel (same file but different sprite sets — author separately)
- T017, T018, T019 can run in parallel (different enemy sprite sets)
- T020, T021, T022 can run in parallel (different enemy factories)
- T025, T026, T027 can run in parallel (different sprite sets)
- T035, T036, T037 can run in parallel (different environment sprite sets)
- T042, T043, T044 can run in parallel (different visual effects)

---

## Parallel Example: User Story 1

```bash
# Author all Mario sprite sets in parallel:
Task T010: "Author Small Mario pixel grids in src/sprites/mario_sprites.py"
Task T011: "Author Super Mario pixel grids in src/sprites/mario_sprites.py"
Task T012: "Author Fire Mario pixel grids in src/sprites/mario_sprites.py"

# Then sequentially:
Task T013: "Implement create_player_animator() in src/sprites/entity_factory.py"
Task T014: "Wire animation into src/entities/player.py"
Task T015: "Add power-state sprite transition in src/entities/player.py"
Task T016: "Replace Mario placeholder rendering in src/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (palette, generator, helpers)
2. Complete Phase 2: Foundational (enhanced Animator, factory stubs, tests)
3. Complete Phase 3: User Story 1 (Mario sprites)
4. **STOP and VALIDATE**: Start the game, play with animated pixel-art Mario in all three power states
5. Deploy/demo if ready — the game is visually transformed

### Incremental Delivery

1. Setup + Foundational → Sprite infrastructure ready
2. Add US1 → Mario has pixel art → **MVP!**
3. Add US2 → Enemies have pixel art → richer gameplay visuals
4. Add US3 → Blocks, items, and themes → complete level visuals
5. Add US4 → Environment, flagpole, HUD → full retro aesthetic
6. Polish → Effects, cleanup, performance validation

---

## Notes

- [P] tasks = different files, no dependencies within the task
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable — US1 alone transforms the game's visual identity
- Sprite authoring uses character-grid strings in Python source — no external image files needed
- All sprites generated at load time; zero runtime performance impact
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
