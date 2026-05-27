# Research: Compact Level Reconstruction with Flagpoles

**Feature**: 003-compact-levels-flagpoles
**Date**: 2026-05-27

## Technical Decisions

### Decision 1: Compact level width of 80 tiles

**Decision**: All three levels will be exactly 80 tiles wide (down from 224).

**Rationale**: 80 tiles provides:
- 1280 pixels of horizontal space (80 * 16px tiles)
- Approximately 5 screen-widths of scrolling (256px NES width)
- Enough room for 10-12 distinct gameplay sections
- 64% reduction from original width (exceeds the 60% target in SC-005)
- Fits all required features with room for spacing and enemy placement
- A skilled player can traverse in ~20 seconds at walk speed (1.5 px/frame * 60fps = 90 px/s → 1280px / 90 ≈ 14 seconds)

**Alternatives considered**:
- 60 tiles: Too tight to fit all features without feeling cramped; only 3-4 screen-widths
- 100 tiles: Meets requirements but doesn't feel meaningfully "compact" vs. original
- 120 tiles: Barely qualifies as "compact" (only 46% reduction)

### Decision 2: Flagpole position via engine computation

**Decision**: Place flagpole tile characters (`f` at row 4, `F` at rows 5-12) at tile position 54 (= 80 - 26), matching the engine's computed position `self.tile_map.width - 26`.

**Rationale**: The `_check_flagpole()` method in main.py computes the flagpole trigger as `tile_map.width - 26` regardless of the `flagpole_x` field in the JSON. The tile map characters provide the visual pole, while the engine code handles the trigger. Both must align at tile 54.

**Alternatives considered**:
- Use the `flagpole_x` JSON field: Rejected — the engine ignores this field for trigger detection
- Modify engine to read `flagpole_x` from JSON: Rejected — spec says no engine changes
- Place flagpole at very end (tile 78): Rejected — `width - 26` would compute to 54, causing a mismatch

### Decision 3: Level 1-3 warp pipe destination

**Decision**: Level 1-3's warp pipe connects back to 1-1 (loop/bonus replay).

**Rationale**: FR-010 requires every level to have a warp pipe connecting to another level. Since 1-3 is the final level (flagpole triggers "World Clear"), the only valid destinations are 1-1 or 1-2. Looping back to 1-1 provides replay value and is the simplest option. The warp pipe is optional — players will primarily exit via flagpole.

**Alternatives considered**:
- No warp pipe in 1-3: Rejected — violates FR-010
- Warp to 1-2: Viable but 1-1 is more natural as a "restart" destination
- Warp to a non-existent 1-4: Rejected — no such level exists

### Decision 4: Underground level ceiling construction

**Decision**: Rows 0-1 of the tile map will be filled with `G` (ground) characters to create the underground ceiling, matching the existing world_1_2.json pattern.

**Rationale**: The existing underground level (world_1_2.json) uses this pattern. The tile_factory applies a dark blue tint overlay for underground theme, making ground tiles appear as dark ceiling blocks. This is the established convention.

**Alternatives considered**:
- Use `H` (hard_block) for ceiling: Would render as dark stone instead of tinted ground
- Leave ceiling open: Would break the underground aesthetic

### Decision 5: Enemy Y-coordinate placement

**Decision**: All ground-level enemies use y=12 (one row above the ground rows 13-14), which is the standard enemy spawn height matching existing levels.

**Rationale**: Existing levels place enemies at y=12. Since enemies are 16px tall and ground starts at row 13 (pixel y=208), placing at y=12 means the enemy's bottom edge (y=12*16+16=208) aligns with the ground surface. Piranha Plants are placed at y=11 (pipe_top_y), matching the pipe top row.

**Alternatives considered**:
- y=13: Enemy would be inside the ground
- y=11: Enemy would float above ground (used for pipe-mounted Piranha Plants)

### Decision 6: Moving platform coordinate system

**Decision**: Moving platform positions use pixel coordinates in the `range` field and tile coordinates for `x`/`y`. Horizontal range values are recalculated for 80-tile levels (max pixel width = 80*16 = 1280).

**Rationale**: The MovingPlatform constructor takes `range` as pixel values (`[start_px, end_px]`) and `x`/`y` as tile coordinates. For an 80-tile level, valid horizontal ranges are 0-1280 pixels. The vertical moving platform range stays similar (96-160 pixels, matching existing).

**Alternatives considered**:
- Tile-based range: Rejected — existing API uses pixel values
- Larger ranges: Would extend past level boundaries

### Decision 7: Power-up distribution across levels

**Decision**:
- Level 1-1: super_mushroom (in question block), star (in question block)
- Level 1-2: fire_flower (in question block), one_up (in question block)
- Level 1-3: super_mushroom (in question block)

**Rationale**: Distributes power-up variety across levels so each playthrough exposes different items. The Star in 1-1 provides early invincibility fun. The 1-Up in 1-2 rewards underground exploration. The Fire Flower in 1-2 lets players experience the fire power state. Each level still has at least one power-up per FR-003.

**Alternatives considered**:
- All power-ups in every level: Would reduce variety and feel repetitive
- 1-Up in 1-1: Too early; players haven't had time to lose lives yet

## Resolved Clarifications

No NEEDS CLARIFICATION markers were present in the spec. All decisions above were made from context analysis of the existing codebase and spec requirements.
