# Tasks: Compact Level Reconstruction with Flagpoles

**Input**: Design documents from `/specs/003-compact-levels-flagpoles/`

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, quickstart.md

**Tests**: Not explicitly requested. Validation is via manual playtesting.

**Organization**: Tasks grouped by user story. Each level file serves multiple stories (US1+US2+US4 minimum).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- Level data files: `src/level/level_data/world_1_1.json`, `world_1_2.json`, `world_1_3.json`
- No source code changes — only JSON data files are modified

---

## Phase 1: Setup

**Purpose**: Verify existing level loading works with current levels before replacing them

- [x] T001 Run the game with `python -m src.main` and verify all three current levels load and play correctly from start to flagpole
- [x] T002 Read existing level JSON files to confirm the schema: `src/level/level_data/world_1_1.json`, `src/level/level_data/world_1_2.json`, `src/level/level_data/world_1_3.json`

---

## Phase 2: Foundational

**Purpose**: No foundational tasks needed — this is a data-only feature with no shared infrastructure. Level files are independent.

---

## Phase 3: User Story 1 + User Story 2 — Level 1-1 Overworld (Priority: P1) MVP

**Goal**: Create the first compact level (80 tiles) with all game features and a flagpole, proving the compact level concept works

**Independent Test**: Load level 1-1, play from spawn to flagpole, verify: at least 1 of each block type, 1 of each enemy type, a power-up emerges from a question block, flagpole triggers level completion

### Implementation for US1 + US2

- [x] T003 [US1][US2] Rewrite `src/level/level_data/world_1_1.json` as a compact 80x15 overworld level with the following layout:
  - **Metadata**: id="1-1", name="World 1-1", theme="overworld", width=80, height=15, time_limit=200, background_color=[104,136,252], music_track="overworld"
  - **Tile map** (15 rows x 80 chars each):
    - Rows 0-3: All spaces (open sky)
    - Row 4: Spaces except `f` at tile 54 (flagpole_top)
    - Rows 5-12: Spaces except `F` at tile 54 (flagpole segments)
    - Row 11: Block row with `?` at tiles 10-12, `B` at tiles 13-14, `?` at tile 15, `B` at tiles 31-33, `?` at tiles 32 and 44
    - Row 9: `H` blocks at tiles 29-30 (hard block platform)
    - Row 12: All spaces (enemy spawn row; no tiles needed)
    - Rows 13-14: `G` ground across all 80 tiles EXCEPT tiles 24-26 (3-tile pit gap)
  - **Pipes**: Pipe tiles `Pp` at (22,11) height 2 (Piranha Plant pipe), `Pp` at (48,11) height 2, `Pp`/`Ii` at (40,10) height 3 with warp_to "1-2"
  - **Blocks array**: {x:10, y:11, content:"coin"}, {x:11, y:11, content:"super_mushroom"}, {x:12, y:11, content:"coin"}, {x:32, y:11, content:"star"}, {x:44, y:11, content:"coin"}
  - **Enemies array**: goomba(x:17, y:12), goomba(x:18, y:12), koopa_troopa(x:36, y:12), goomba(x:45, y:12), piranha_plant(x:22, y:11)
  - **Pipes array**: {x:22, y:11, height:2, warp_to:null}, {x:40, y:10, height:3, warp_to:"1-2"}, {x:48, y:11, height:2, warp_to:null}
  - **Player spawn**: {x:3, y:12}
  - **Checkpoint/flagpole**: checkpoint_x=40, flagpole_x=54
  - **Platforms**: empty array
  - **Tile legend**: standard legend with space=air, G=ground, B=brick, ?=question_block, U=used_block, H=hard_block, P/p=pipe_top, I/i=pipe_body, F=flagpole, f=flagpole_top

**Checkpoint**: Level 1-1 loads, all features present, flagpole at tile 54 triggers level complete

---

## Phase 4: User Story 1 + User Story 2 + User Story 3 — Level 1-2 Underground (Priority: P1)

**Goal**: Create compact underground level with ceiling, unique atmosphere, and all game features including fire flower and 1-Up

**Independent Test**: Load level 1-2, verify underground theme (dark ceiling, dark tint), all block types, all enemy types, fire flower power-up, flagpole triggers completion

### Implementation for US1 + US2 + US3

- [x] T004 [P] [US1][US2][US3] Rewrite `src/level/level_data/world_1_2.json` as a compact 80x15 underground level with the following layout:
  - **Metadata**: id="1-2", name="World 1-2", theme="underground", width=80, height=15, time_limit=200, background_color=[0,0,0], music_track="underground"
  - **Tile map** (15 rows x 80 chars each):
    - Rows 0-1: `G` across all 80 tiles (underground ceiling)
    - Rows 2-3: All spaces
    - Row 4: Spaces except `f` at tile 54
    - Rows 5-12: Spaces except `F` at tile 54
    - Row 6: `B` at tiles 10-11, `?` at tiles 12-13, `B` at tiles 14-15, `?` at tile 33 (elevated brick+question corridor)
    - Row 8: `H` at tiles 30-32 (hard block platform)
    - Row 10: `H` at tiles 30-32 (lower hard block platform)
    - Row 11: `B` at tiles 45-47, `?` at tile 48 (lower brick+question row)
    - Rows 13-14: `G` across all 80 tiles EXCEPT tiles 26-28 (3-tile pit gap)
  - **Pipes**: Pipe tiles `Pp` at (22,11) height 2 (with Piranha Plant), `Pp` at (8,11) height 2 (decorative), `Pp`/`Ii` at (42,10) height 3 with warp_to "1-3"
  - **Blocks array**: {x:12, y:6, content:"coin"}, {x:13, y:6, content:"fire_flower"}, {x:33, y:6, content:"one_up"}, {x:48, y:11, content:"coin"}, {x:46, y:11, content:"coin"}
  - **Enemies array**: goomba(x:18, y:12), goomba(x:38, y:12), koopa_troopa(x:38, y:12), piranha_plant(x:22, y:11)
  - **Pipes array**: {x:8, y:11, height:2, warp_to:null}, {x:22, y:11, height:2, warp_to:null}, {x:42, y:10, height:3, warp_to:"1-3"}
  - **Player spawn**: {x:3, y:12}
  - **Checkpoint/flagpole**: checkpoint_x=40, flagpole_x=54
  - **Platforms**: empty array
  - **Tile legend**: same as 1-1

**Checkpoint**: Level 1-2 loads with underground theme, all features present, warp pipe to 1-3 works, flagpole triggers level complete

---

## Phase 5: User Story 1 + User Story 2 + User Story 3 — Level 1-3 Treetop (Priority: P1)

**Goal**: Create compact treetop level with hard-block platforms, moving platforms, and all game features

**Independent Test**: Load level 1-3, verify treetop theme (light blue sky), hard-block platforms, moving platforms cross gaps, all enemy types, flagpole triggers "World Clear" after completion

### Implementation for US1 + US2 + US3

- [x] T005 [P] [US1][US2][US3] Rewrite `src/level/level_data/world_1_3.json` as a compact 80x15 treetop level with the following layout:
  - **Metadata**: id="1-3", name="World 1-3", theme="treetop", width=80, height=15, time_limit=200, background_color=[104,200,252], music_track="overworld"
  - **Tile map** (15 rows x 80 chars each):
    - Rows 0-3: All spaces (open sky)
    - Row 4: Spaces except `f` at tile 54
    - Rows 5-8: Spaces except `F` at tile 54
    - Row 9: `H` at tiles 6-9 (treetop platform), `B` at tiles 11-12, `?` at tile 13, `B` at tile 14, `H` at tiles 27-30, `H` at tiles 35-36, `H` at tiles 47-49, `?` at tile 48
    - Rows 10-11: Spaces except `F` at tile 54
    - Row 10: `H` at tiles 38-39 (stepping stones), `B` at tiles 45-46
    - Rows 13-14: `G` across all 80 tiles EXCEPT tiles 15-18 (gap 1), tiles 19-25 (gap 2 — moving platform zone), tiles 37-40 (gap 3 — vertical platform zone)
  - **Pipes**: Pipe tiles `Pp` at (34,11) height 2 (with Piranha Plant), `Pp`/`Ii` at (42,10) height 3 with warp_to "1-1"
  - **Blocks array**: {x:13, y:9, content:"super_mushroom"}, {x:48, y:9, content:"coin"}, {x:35, y:9, content:"coin"}
  - **Enemies array**: goomba(x:28, y:12), koopa_troopa(x:29, y:9), koopa_troopa(x:47, y:9), piranha_plant(x:34, y:11)
  - **Pipes array**: {x:34, y:11, height:2, warp_to:null}, {x:42, y:10, height:3, warp_to:"1-1"}
  - **Platforms array**: {x:21, y:8, path:"horizontal", range:[336,576], speed:0.5}, {x:38, y:8, path:"vertical", range:[96,160], speed:0.3}
  - **Player spawn**: {x:3, y:12}
  - **Checkpoint/flagpole**: checkpoint_x=40, flagpole_x=54
  - **Tile legend**: same as 1-1

**Checkpoint**: Level 1-3 loads with treetop theme, moving platforms work, all features present, flagpole triggers "World Clear" screen

---

## Phase 6: User Story 4 — Warp Pipe Progression (Priority: P3)

**Goal**: Verify all warp pipe connections work between levels

**Independent Test**: Enter warp pipe in 1-1, verify it loads 1-2. Enter warp pipe in 1-2, verify it loads 1-3. Enter warp pipe in 1-3, verify it loads 1-1.

### Implementation for US4

- [x] T006 [US4] Verify warp pipe connections in all three level files in `src/level/level_data/`: Level 1-1 pipe at x=40 warps to "1-2", Level 1-2 pipe at x=42 warps to "1-3", Level 1-3 pipe at x=42 warps to "1-1". Run the game and test each warp pipe by moving into it and confirming the target level loads correctly.

**Checkpoint**: All warp pipe connections verified working

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Full playtest verification across all levels

- [x] T007 Run complete playtest: Start from title screen, play through all three levels to "World Clear" screen, verifying: (a) each level loads with correct theme, (b) all block types appear and are interactive, (c) all enemy types appear, (d) power-ups spawn from question blocks, (e) flagpoles trigger level completion at each level end, (f) warp pipes connect to correct levels, (g) moving platforms work in 1-3, (h) pits cause falls/deaths, (i) timer counts down, (j) checkpoint activates at midpoint
- [x] T008 [P] Verify feature coverage checklist per `specs/003-compact-levels-flagpoles/quickstart.md` "Checklist Per Level" section against each of the three level files
- [x] T009 [P] Verify each compact level is traversable from spawn to flagpole in under 45 seconds at walking speed (SC-001 from spec)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Skipped — no shared infrastructure needed
- **Level 1-1 (Phase 3)**: Depends on Setup completion — MVP deliverable
- **Level 1-2 (Phase 4)**: Depends on Setup — can run in parallel with Phase 3
- **Level 1-3 (Phase 5)**: Depends on Setup — can run in parallel with Phases 3-4
- **Warp Pipes (Phase 6)**: Depends on ALL level files existing (Phases 3-5)
- **Polish (Phase 7)**: Depends on all previous phases

### User Story Dependencies

- **US1 + US2 (P1)**: Implemented via Phases 3-5 (one per level). Each level file independently delivers both stories.
- **US3 (P2)**: Delivered when all 3 levels exist with distinct themes (Phases 3-5 complete).
- **US4 (P3)**: Depends on all 3 level files existing (Phase 6).

### Parallel Opportunities

- T003, T004, T005 can all run in parallel (different files, no dependencies)
- T007, T008, T009 can all run in parallel (different verification aspects)

---

## Parallel Example: All Levels

```bash
# Launch all three level files simultaneously:
Task: "Rewrite world_1_1.json as compact overworld level"
Task: "Rewrite world_1_2.json as compact underground level"
Task: "Rewrite world_1_3.json as compact treetop level"

# Then verify all warp connections:
Task: "Verify warp pipe connections in all levels"

# Then run all verification in parallel:
Task: "Complete playtest from title to World Clear"
Task: "Feature coverage checklist verification"
Task: "Traversal time verification"
```

---

## Implementation Strategy

### MVP First (Phase 3 Only)

1. Complete Phase 1: Setup (verify current levels work)
2. Complete Phase 3: Level 1-1 (compact overworld with flagpole)
3. **STOP and VALIDATE**: Play level 1-1 from spawn to flagpole
4. All features verified in a single compact level

### Incremental Delivery

1. Setup → Level 1-1 works (MVP!)
2. Add Level 1-2 → Underground theme verified
3. Add Level 1-3 → Treetop + moving platforms verified
4. Verify warp pipes → Cross-level navigation works
5. Full playtest → All features across all levels

---

## Notes

- This is a data-only feature. No Python source code changes required.
- Each level file is independent and can be authored in parallel.
- The engine's `_check_flagpole()` computes position as `tile_map.width - 26`, so flagpole tiles must be at tile 54 in an 80-tile level.
- Pipe tile characters (`Pp` at top, `Ii` for body) must match the pipe array entries.
- Piranha Plant enemies must be placed at the pipe top row (y = pipe_y).
- Moving platform range values are in pixels (tile * 16).
- Ground gaps are created by replacing `G` with spaces in rows 13-14.
- Commit after each level file is complete and verified.
