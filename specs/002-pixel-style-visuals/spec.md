# Feature Specification: Pixel-Style Visual Appearances

**Feature Branch**: `002-pixel-style-visuals`

**Created**: 2026-05-27

**Status**: Draft

**Input**: User description: "Draw a pixel-style appearance for each object and apply it."

## User Scenarios & Testing

### User Story 1 - See Mario with Authentic Pixel Art Sprites (Priority: P1)

As a player, I want Mario to appear as a recognizable pixel-art character
with distinct visual states for Small, Super, and Fire forms, each with
smooth animation frames for running, jumping, and standing, so that the
game feels like a classic retro platformer.

**Why this priority**: Mario is the player's avatar on screen at all times.
His visual appearance is the single most important sprite in the game and
sets the visual standard everything else follows.

**Independent Test**: A player can start the game and see Mario rendered as
a pixel-art sprite in each power state, with visible animation frames when
running, jumping, and standing still. Switching between Small, Super, and
Fire Mario shows a distinct visual change.

**Acceptance Scenarios**:

1. **Given** the game starts, **When** Mario spawns in World 1-1, **Then** he
   appears as a Small Mario pixel-art sprite with the correct proportions
   (roughly 16×16 pixel frame) and a recognizable red-and-blue color scheme
2. **Given** Mario is standing still, **When** no input is pressed, **Then** he
   displays an idle frame with a clear pixel-art style
3. **Given** Mario is running, **When** the player holds left or right, **Then**
   a walk/run cycle of at least 3 animation frames plays at a steady rate
4. **Given** Mario collects a Super Mushroom, **When** the power-up
   transition completes, **Then** Mario visually grows to roughly double height
   with a new Super Mario sprite set and a distinct color/pattern
5. **Given** Mario collects a Fire Flower, **When** the power-up transition
   completes, **Then** Mario's sprite changes to a Fire Mario palette with
   distinguishable colors from both Small and Super states
6. **Given** Mario jumps, **When** he is airborne, **Then** a dedicated jump
   frame displays (not a recycled walk frame)

---

### User Story 2 - See Enemies with Distinct Pixel Art (Priority: P2)

As a player, I want each enemy type to have a unique, recognizable
pixel-art appearance with walking animations and death effects, so that I
can visually identify threats and feel satisfied when defeating them.

**Why this priority**: Enemies are the primary obstacle and interaction
target. Their visual distinctness directly affects gameplay readability and
player satisfaction.

**Independent Test**: A player can encounter Goombas, Koopa Troopas, and
Piranha Plants in a level and immediately identify each by its unique
pixel-art sprite. Each enemy shows a walking animation and a clear visual
response when defeated.

**Acceptance Scenarios**:

1. **Given** a Goomba spawns, **When** it walks across the screen, **Then** it
   displays a 2-frame walk cycle with a brown, mushroom-shaped pixel-art
   sprite
2. **Given** Mario stomps a Goomba, **When** the stomp occurs, **Then** a
   flattened squish frame displays briefly before the enemy disappears
3. **Given** a Koopa Troopa walks on screen, **When** it moves, **Then** it
   shows a green-shelled pixel-art sprite with a walk animation
4. **Given** Mario stomps a Koopa Troopa, **When** the stomp occurs, **Then**
   the walking sprite is replaced by a stationary shell sprite
5. **Given** a Piranha Plant is in a pipe, **When** it emerges, **Then** it
   displays an open-jaw pixel-art sprite that animates between open and
   closed mouth states

---

### User Story 3 - See Blocks and Items with Pixel-Art Visuals (Priority: P3)

As a player, I want blocks (? Blocks, brick blocks) and items (mushrooms,
coins, flowers) to have clear, colorful pixel-art sprites with visual
feedback when interacted with, so that the world feels alive and
interactive.

**Why this priority**: Blocks and items form the reward and exploration loop.
Their visual clarity affects the player's ability to read the level and
understand what can be interacted with.

**Independent Test**: A player can see ? Blocks with a shimmering question
mark, hit them from below to see a bounce animation and item spawn, and
watch items like mushrooms and coins move with distinct pixel-art sprites.

**Acceptance Scenarios**:

1. **Given** a ? Block is on screen, **When** the player views it, **Then** it
   displays a pixel-art block with a visible question mark symbol and a
   subtle shimmer animation
2. **Given** Mario hits a ? Block from below, **When** the hit registers,
   **Then** the block bounces upward briefly and changes to a "used" (empty)
   pixel-art appearance
3. **Given** a Super Mushroom spawns from a block, **When** it appears,
   **Then** it displays a red-spotted pixel-art mushroom sprite that moves
   along the ground
4. **Given** a coin is in the level, **When** the player collects it, **Then**
   a bright spinning coin animation plays briefly
5. **Given** a Fire Flower spawns, **When** it appears, **Then** it displays a
   multi-colored pixel-art flower with a color-cycling animation

---

### User Story 4 - See Environment Elements with Pixel-Art Theme (Priority: P4)

As a player, I want the game world to include pixel-art environment elements
— ground tiles, pipes, clouds, bushes, hills, and the flagpole — so that
each level has a cohesive retro visual theme.

**Why this priority**: Environment art ties the world together visually and
provides thematic distinction between levels (overworld, underground,
treetop). It completes the visual experience after characters and enemies.

**Independent Test**: A player can load any of the three levels and see a
complete pixel-art environment with ground tiles, decorative elements
(clouds, bushes), and functional elements (pipes, flagpole) all rendered in
a consistent style.

**Acceptance Scenarios**:

1. **Given** World 1-1 loads, **When** the player views the level, **Then**
   ground tiles display as consistent pixel-art blocks with a repeating
   pattern, and the background shows pixel-art clouds and bushes
2. **Given** a pipe is on screen, **When** the player approaches it, **Then**
   it displays as a green pixel-art pipe with a lip on top, clearly
   distinguishable from the ground
3. **Given** the flagpole appears, **When** the player reaches it, **Then** it
   shows a tall pole with a triangular flag and a base block, all in
   pixel-art style
4. **Given** World 1-2 loads, **When** the player views the level, **Then**
   the environment uses a darker color palette with blue-tinted blocks to
   convey the underground theme
5. **Given** World 1-3 loads, **When** the player views the level, **Then**
   the environment shows a treetop/outdoor theme with elevated platforms
   and a distinct background color

---

### Edge Cases

- What happens when Mario transitions between power states? — A brief visual
  transition (flash or grow/shrink animation) plays so the change is
  perceptible, not instantaneous
- What happens when many sprites animate simultaneously on screen? — All
  animations continue at their normal frame rates with no visual artifacts
  or dropped frames
- What happens when a sprite moves between differently colored backgrounds
  (e.g., overworld vs. underground)? — The sprite colors remain consistent
  and readable against any background
- What happens with the coin counter animation in the HUD? — Each collected
  coin triggers a small spinning coin animation near the counter

## Requirements

### Functional Requirements

- **FR-001**: Every game object MUST be rendered using pixel-art sprites drawn
  at a resolution consistent with the NES aesthetic (16×16 base tile size,
  taller sprites for larger characters)
- **FR-002**: Mario MUST have distinct sprite sets for Small, Super, and Fire
  states, each including idle, walk-cycle (at least 3 frames), jump, and
  death frames
- **FR-003**: Mario MUST display a visual power-up transition (grow/shrink or
  flash) when changing between Small, Super, and Fire states
- **FR-004**: Mario MUST include a flagpole-slide sprite and a "level clear"
  celebration pose
- **FR-005**: Goombas MUST have a 2-frame walk cycle and a flattened death
  frame
- **FR-006**: Koopa Troopas MUST have a walk cycle, a standalone shell sprite,
  and a sliding shell visual when kicked
- **FR-007**: Piranha Plants MUST have open-jaw and closed-jaw frames that
  cycle as they emerge from and retreat into pipes
- **FR-008**: ? Blocks MUST display a shimmering question mark animation and
  transition to a "used block" appearance after being hit
- **FR-009**: Brick blocks MUST display a shattering animation (debris
  particles) when broken by Super/Fire Mario
- **FR-010**: Coins MUST display a spinning animation (at least 4 frames)
  when collected and a static sparkle when embedded in the level
- **FR-011**: Super Mushrooms MUST have a red-spotted cap sprite that moves
  along the ground with a subtle bounce
- **FR-012**: Fire Flowers MUST have a color-cycling animation across
  multiple frames
- **FR-013**: 1-Up Mushrooms MUST be visually distinct from Super Mushrooms
  (green color scheme)
- **FR-014**: Invincibility Stars MUST have a color-cycling flash animation
  across multiple frames
- **FR-015**: Fireballs MUST have a small, bright animated sprite that rotates
  as it travels
- **FR-016**: Ground tiles, pipes, clouds, bushes, and hills MUST use a
  consistent pixel-art style with a shared color palette per level theme
- **FR-017**: Each level theme (overworld, underground, treetop) MUST have a
  distinct background color palette that differentiates it from the others
- **FR-018**: The flagpole MUST display a triangular flag on a pole with a
  base block, and the flag MUST lower when Mario slides down
- **FR-019**: All sprite animations MUST run at a consistent frame rate that
  matches the game's update cycle, with no sprite appearing to stutter
- **FR-020**: Sprites MUST maintain crisp pixel edges when the game is
  displayed at any scaled resolution (nearest-neighbor scaling)

### Key Entities

- **Sprite Sheet**: A collection of pixel-art frames for a single object type,
  organized in a grid layout with consistent frame dimensions
- **Animation Definition**: A sequence of frames from a sprite sheet with a
  playback speed (frames per second) and loop behavior (looping, one-shot,
  ping-pong)
- **Color Palette**: A set of colors shared across sprites within a theme
  (overworld palette, underground palette, treetop palette) ensuring visual
  consistency
- **Power State Visual**: The complete set of sprite sheets and animations for
  Mario in a specific power state (Small, Super, Fire)
- **Level Theme**: The combination of background color, tile set, and
  decorative element sprites that define a level's visual identity
- **Visual Effect**: A short-lived animation triggered by an event (block
  shatter, coin collect sparkle, enemy defeat poof, power-up flash)

## Success Criteria

### Measurable Outcomes

- **SC-001**: A player can visually identify every object type (Mario in each
  power state, each enemy type, each block type, each item) within 1 second
  of it appearing on screen
- **SC-002**: All sprite animations play smoothly with no visible frame drops
  or stuttering when 10+ animated objects are on screen simultaneously
- **SC-003**: The three level themes (overworld, underground, treetop) are
  immediately distinguishable by background color and tile palette alone
- **SC-004**: Every sprite maintains crisp pixel edges with no blurring when
  the game window is resized or displayed at different scales
- **SC-005**: A player familiar with retro platformers recognizes the visual
  style as "NES-era pixel art" without needing any explanation
- **SC-006**: All power-up transitions complete visually within 0.5 seconds,
  clearly communicating the state change to the player

## Assumptions

- All pixel art will be original artwork inspired by the NES aesthetic, not
  direct copies of copyrighted sprites
- The base sprite resolution follows NES conventions (16×16 pixels for
  standard tiles, 16×32 for tall characters like Super Mario)
- A limited color palette per sprite (4-6 colors) will be used to maintain
  the authentic retro look
- Sprite sheets will be created as image files that the game engine loads
  and renders
- Animation frame rates will be tied to the game's fixed update rate
- The visual style prioritizes readability and charm over visual complexity
- Fireball and explosion effects are included as part of the Fire Mario
  sprite set
- Decorative elements (clouds, bushes, hills) are static sprites without
  animation
