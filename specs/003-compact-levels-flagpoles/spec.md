# Feature Specification: Compact Level Reconstruction with Flagpoles

**Feature Branch**: `003-compact-levels-flagpoles`

**Created**: 2026-05-27

**Status**: Draft

**Input**: User description: "Reconstruct all levels so that they can reflect all game features (including special blocks and monsters) within a compact length, and add flagpoles at the end of each level as clear markers of completion."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Compact Showcase Level (Priority: P1)

A player starts a level and quickly encounters every major game feature — question blocks, brick blocks, enemies, pipes, moving platforms, power-ups, and a flagpole — all within a short, focused playthrough. The level is short enough that a skilled player can reach the flagpole in under 30 seconds, yet dense enough to demonstrate the full feature set.

**Why this priority**: The compact level is the core deliverable. Without it, no other stories have value. It defines what "compact" means and establishes the pattern all levels follow.

**Independent Test**: Load any single reconstructed level, play from start to flagpole, and verify every game feature (block types, enemy types, power-ups, pipes, platforms) appears at least once within a 60-second playthrough.

**Acceptance Scenarios**:

1. **Given** the player starts a reconstructed level, **When** the player traverses from spawn to the flagpole, **Then** the player encounters at least one of each block type (question, brick, ground, hard) and at least one of each enemy type (Goomba, Koopa Troopa, Piranha Plant)
2. **Given** the player starts a reconstructed level, **When** the player reaches the horizontal end of the level, **Then** a flagpole is visible and serves as the level completion trigger
3. **Given** the player hits a question block, **When** the block contains a power-up, **Then** the power-up emerges and the player can collect it
4. **Given** the player is playing a reconstructed level, **When** the level is completed, **Then** the total traversal distance is noticeably shorter than the original NES counterparts (under 100 tiles wide)

---

### User Story 2 - Flagpole Level Completion (Priority: P1)

A player reaches the end of a level and sees a tall flagpole. Grabbing the flagpole triggers the sliding animation, lowers the flag, plays the level-complete sequence, and advances to the next level. The flagpole is always placed at the far right of the level as a clear, unmistakable visual goal.

**Why this priority**: Flagpoles are the user's explicit request for "clear markers of completion" and are co-equal with the compact level design in priority.

**Independent Test**: Play to the end of any level and verify the flagpole is visible, reachable, and triggers the level-complete flow when touched.

**Acceptance Scenarios**:

1. **Given** the player is approaching the end of a level, **When** the flagpole comes into view, **Then** it is visually distinct and clearly marks the level's endpoint
2. **Given** the player touches the flagpole, **When** the contact occurs, **Then** Mario begins the flagpole-sliding animation and the flag lowers
3. **Given** the flagpole animation completes, **When** Mario reaches the bottom, **Then** the level-complete tally screen appears showing score, coins, and time bonus
4. **Given** the tally screen completes, **When** the player advances, **Then** the next level loads (or the "World Clear" screen appears after the final level)

---

### User Story 3 - Themed Level Variety (Priority: P2)

Each of the three levels has a distinct theme (overworld, underground, treetop) and each showcases features appropriate to its theme while still hitting the "all game features" requirement. Underground levels feature pipe corridors, treetop levels feature moving platforms, and overworld levels feature classic enemy encounters.

**Why this priority**: Level variety ensures the reconstruction doesn't feel repetitive and demonstrates that the feature set works across different visual themes.

**Independent Test**: Play all three levels and verify each has a different visual theme and each features at least one theme-appropriate element (pipes in underground, platforms in treetop, varied enemies in overworld).

**Acceptance Scenarios**:

1. **Given** the player completes level 1-1 (overworld), **When** level 1-2 (underground) loads, **Then** the background, tile colors, and atmosphere change to the underground theme
2. **Given** the player is in the treetop level, **When** traversing gaps, **Then** moving platforms are available to cross
3. **Given** the player is in the underground level, **When** navigating pipe sections, **Then** Piranha Plants emerge from at least one pipe

---

### User Story 4 - Warp Pipe Progression (Priority: P3)

Players can enter specific pipes to warp between levels, maintaining the classic progression mechanic even within the compact level format. Each level has at least one warp pipe leading to the next level.

**Why this priority**: Warp pipes add depth and replayability but are secondary to the core level reconstruction and flagpole features.

**Independent Test**: Enter a warp pipe in level 1-1 and verify the game loads level 1-2.

**Acceptance Scenarios**:

1. **Given** the player is standing on top of a warp pipe, **When** the player presses down, **Then** the player enters the pipe and the next level loads
2. **Given** the player is in the underground level, **When** the player finds the warp pipe, **Then** it leads to the treetop level

---

### Edge Cases

- What happens when a player reaches the flagpole while in the dying animation? (The dying state takes priority; flagpole contact is ignored during death.)
- What happens if a power-up item falls into a pit before the player can collect it? (The item is lost; the level still has other opportunities for power-ups.)
- What happens when the player backtracks past the level start? (The camera clamps at the left boundary; the player cannot go left of the spawn point.)
- What happens if all enemies are defeated before reaching the flagpole? (The level continues normally; the flagpole is always reachable.)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Each level MUST be at most 80 tiles wide (compact length), compared to the original 224-tile width
- **FR-002**: Each level MUST include at least one question block containing a coin reward
- **FR-003**: Each level MUST include at least one question block containing a power-up (Super Mushroom or Fire Flower)
- **FR-004**: Each level MUST include at least one brick block
- **FR-005**: Each level MUST include at least one hard block (indestructible obstacle)
- **FR-006**: Each level MUST include at least one Goomba enemy
- **FR-007**: Each level MUST include at least one Koopa Troopa enemy
- **FR-008**: Each level MUST include at least one Piranha Plant enemy (placed on a pipe)
- **FR-009**: Each level MUST include at least one pipe (decorative or functional)
- **FR-010**: Each level MUST include at least one warp pipe that connects to another level
- **FR-011**: Each level MUST end with a flagpole placed at the far-right boundary of the playable area
- **FR-012**: The flagpole MUST trigger the level-complete sequence when the player touches it
- **FR-013**: Each level MUST have a ground floor with at least one pit (gap) to create platforming challenge
- **FR-014**: The treetop level MUST include at least one moving platform to cross gaps
- **FR-015**: Each level MUST maintain its theme identity (overworld, underground, treetop) through background color and tile palette
- **FR-016**: Level progression MUST flow from 1-1 to 1-2 to 1-3, with a "World Clear" screen after 1-3
- **FR-017**: Each level MUST have a player spawn point near the left edge and a flagpole near the right edge
- **FR-018**: Each level MUST include at least one elevated platform section (blocks placed above ground level) to create vertical platforming
- **FR-019**: Brick blocks MUST be breakable by powered-up Mario and bouncy for small Mario, consistent with existing block behavior
- **FR-020**: A question block containing a Star power-up MUST appear in at least one of the three levels
- **FR-021**: A question block containing a 1-Up mushroom MUST appear in at least one of the three levels
- **FR-022**: The checkpoint system MUST activate at approximately the midpoint of each compact level

### Key Entities

- **Level**: A playable area defined by a tile map, theme, enemy placements, block placements, pipe locations, platforms, spawn point, and flagpole position. Compact levels are constrained to 80 tiles wide by 15 tiles tall.
- **Flagpole**: A vertical structure at the end of a level that triggers level completion. Composed of a base, pole segments, a top ornament, and a flag that lowers during the completion animation.
- **Level Theme**: Defines the visual atmosphere of a level (overworld = blue sky, underground = dark blue, treetop = light blue), affecting background color and tile tinting.
- **Warp Pipe**: A special pipe that, when entered by the player, loads a different level. Has a target linking it to a destination level.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A player can reach any level's flagpole from the spawn point in under 45 seconds at normal walking speed
- **SC-002**: Every game feature (6 block/item types, 3 enemy types, 2 platform types, warp pipes, flagpoles) is encountered within a single full playthrough of all three levels
- **SC-003**: All three levels load and play without errors, maintaining 60 frames-per-second performance
- **SC-004**: Level completion via flagpole triggers the expected tally and progression flow for all three levels (100% success rate)
- **SC-005**: Each compact level is at least 60% shorter than the original levels (80 tiles vs. 224 tiles)

## Assumptions

- All existing game mechanics (player physics, enemy behavior, block interactions, item spawning, collision detection) remain unchanged — only level data (JSON files) is being modified
- The flagpole entity, sliding animation, and level-complete flow are already implemented in the engine and do not need new code — they just need proper placement in the level data
- The existing tile map format (character-grid strings with tile legend) is the authoring format for level data
- "Compact" means approximately 80 tiles wide, which provides enough space for all features while being significantly shorter than the original 224-tile levels
- The three themes (overworld, underground, treetop) are retained as-is since they are already implemented in the rendering system
- Fireball shooting (defined but not wired) is considered out of scope for this feature since it is an incomplete mechanic
- Audio integration is out of scope; the audio system exists but is not wired into the game loop
- The game continues to target NES-accurate resolution (256x240 buffer scaled to 768x720)
