# Feature Specification: Super Mario Bros First Three Levels

**Feature Branch**: `001-super-mario-recreation`

**Created**: 2026-05-27

**Status**: Draft

**Input**: User description: "Recreate the first three levels of the original Super Mario game, including the movement, state transitions, enemy design, and level design."

## User Scenarios & Testing

### User Story 1 - Run and Jump Through World 1-1 (Priority: P1)

As a player, I want to run, jump, and stomp enemies through a faithfully
recreated World 1-1 so that I can experience classic Mario platforming
gameplay.

**Why this priority**: World 1-1 is the foundation — it establishes every
core mechanic (movement, jumping, enemy stomping, block breaking, coin
collecting, power-ups, flagpole). All other levels build on these systems.

**Independent Test**: A player can start the game, complete World 1-1 from
start to flagpole, and see a score tally screen. Every block, pipe, enemy,
and gap matches the original layout.

**Acceptance Scenarios**:

1. **Given** the game starts, **When** the player presses start, **Then** Mario
   spawns at the left side of World 1-1 with the correct tile layout, enemy
   positions, and block placements matching the original NES game
2. **Given** Mario is standing on ground, **When** the player holds right and
   presses jump, **Then** Mario runs and jumps with acceleration, arc height,
   and gravity matching the original physics
3. **Given** Mario collides with a Goomba from above, **When** the stomp
   occurs, **Then** the Goomba is flattened, Mario bounces upward, and the
   player earns 100 points
4. **Given** Mario is Small Mario, **When** the player hits a ? Block
   containing a Super Mushroom, **Then** the mushroom spawns, moves
   rightward, and Mario can collect it to become Super Mario
5. **Given** Mario reaches the flagpole, **When** he touches it, **Then** he
   slides down, the flag lowers, a score bonus is awarded based on height,
   and the level-end tally displays

---

### User Story 2 - Complete World 1-2 Underground (Priority: P2)

As a player, I want to enter and navigate the underground level World 1-2
with its unique visual theme, enemies, and warp zone so that I can progress
through the game and optionally skip ahead.

**Why this priority**: World 1-2 introduces the underground theme, new
obstacles (low ceilings, moving platforms), and the warp zone — all systems
that expand the game beyond World 1-1's surface mechanics.

**Independent Test**: A player can enter the pipe at the end of World 1-1,
play through World 1-2's underground section with its dark background and
unique enemy placement, and either exit normally or discover the warp zone.

**Acceptance Scenarios**:

1. **Given** the player completes World 1-1, **When** the level transition
   occurs, **Then** World 1-2 begins with the underground color palette
   (dark background, blue bricks) and the correct layout
2. **Given** Mario is in World 1-2, **When** the player encounters a
   Piranha Plant in a pipe, **Then** it emerges and retreats on a timer
   and damages Mario on contact
3. **Given** Mario reaches the end-of-level pipe in World 1-2, **When** he
   enters it, **Then** a level transition plays and World 1-3 begins
4. **Given** Mario reaches the warp zone area in World 1-2, **When** he
   enters one of the numbered pipes, **Then** the game jumps to the
   corresponding world

---

### User Story 3 - Complete World 1-3 Treetops (Priority: P3)

As a player, I want to navigate the elevated platform level World 1-3 with
its moving platforms and treetop aesthetic so that I can reach the castle
and face the final challenge of World 1.

**Why this priority**: World 1-3 introduces vertical platforming, moving
lifts, and the castle sequence. It completes World 1 and delivers a full
game arc (surface → underground → treetops → castle).

**Independent Test**: A player can play through World 1-3, navigate its
moving platforms and gaps, reach the castle, trigger the bridge collapse
sequence, and see the "level clear" result.

**Acceptance Scenarios**:

1. **Given** the player enters World 1-3, **When** the level loads, **Then**
   it displays the outdoor treetop theme with the correct platform layout,
   moving lifts, and enemy placement
2. **Given** Mario stands on a moving lift, **When** it reaches the end of
   its track, **Then** the lift continues its pattern and Mario must jump off
   or fall
3. **Given** Mario reaches the castle at the end of World 1-3, **When** he
   enters, **Then** a brief castle sequence plays, the bridge collapses, and
   the "World 1 Clear" message appears

---

### Edge Cases

- What happens when Mario falls into a pit? — Mario loses a life, a death
  animation plays, and the player respawns at the level start (or midpoint
  if the checkpoint flag was passed)
- What happens when Mario takes damage as Super/Fire Mario? — Mario
  reverts to Small Mario with brief invincibility frames rather than dying
  immediately
- What happens when the timer reaches zero? — Mario dies and the player
  loses a life, same as falling into a pit
- What happens when all lives are lost? — A Game Over screen appears and
  the player returns to the title screen
- What happens when Mario hits a brick block as Small Mario vs. Super
  Mario? — Small Mario bounces off without breaking it; Super Mario breaks
  the brick with a visual destruction animation

## Requirements

### Functional Requirements

- **FR-001**: Mario MUST accelerate and decelerate smoothly with a maximum
  running speed, matching the original movement feel
- **FR-002**: Mario's jump MUST follow a physics-based arc with variable
  height (tap for short jump, hold for high jump)
- **FR-003**: Mario MUST have four power states — Small, Super, Fire, and
  Dead — with correct state transitions between them
- **FR-004**: Enemies MUST include Goombas (walk toward player, die when
  stomped), Koopa Troopas (stomp creates shell, shell can be kicked), and
  Piranha Plants (emerge from pipes on a timer)
- **FR-005**: ? Blocks MUST spawn coins (awarding 200 points each) or
  Super Mushrooms when hit from below
- **FR-006**: Brick blocks MUST be indestructible by Small Mario and
  breakable by Super/Fire Mario
- **FR-007**: Coins MUST be collectible with a running total displayed in
  the HUD; every 100 coins awards an extra life
- **FR-008**: The HUD MUST display score, coin count, current world/level
  number, and remaining time, updating in real-time
- **FR-009**: Each level MUST have a countdown timer starting at 400 that
  ticks down steadily; reaching zero costs a life
- **FR-010**: Pipes MUST be enterable when they lead to underground
  sections or warp zones
- **FR-011**: The flagpole at the end of each surface level MUST award a
  height-based score bonus and trigger the level-end sequence
- **FR-012**: Moving platforms (lifts) MUST follow predefined paths and
  carry Mario while he stands on them
- **FR-013**: A checkpoint system MUST activate a midpoint flag when Mario
  passes it; death after the checkpoint respawns Mario at the midpoint
  rather than the level start
- **FR-014**: The game MUST support keyboard controls: arrow keys or
  WASD for movement, a designated key for jump, and a designated key for
  running/fireball
- **FR-015**: Sound effects MUST play for jumping, coin collection, block
  hits, enemy stomps, power-up collection, death, and level completion
- **FR-016**: The three levels MUST reproduce the tile layouts, enemy
  positions, and item placements of the original World 1-1, 1-2, and 1-3
  from Super Mario Bros (NES)

### Key Entities

- **Mario (Player)**: The player character with power states (Small, Super,
  Fire), lives, score, coin count, and physics properties (position,
  velocity, acceleration, jump state)
- **Enemy**: Goomba, Koopa Troopa, Piranha Plant — each with movement
  pattern, facing direction, and death behavior
- **Block**: ? Block (spawns item on hit), Brick Block (breakable by
  Super Mario), Used Block (already hit), Ground Tile, Hard Block
- **Item**: Super Mushroom (moves along ground), Fire Flower (stationary,
  grants Fire Mario), Coin (instant collection), 1-Up Mushroom (grants
  extra life), Star (temporary invincibility)
- **Level**: A collection of tile data, enemy spawn points, item
  placements, background theme, and a level-end trigger (flagpole or pipe)
- **Moving Platform**: A platform that follows a defined path (horizontal
  or vertical), carrying the player
- **Pipe**: A tile structure that may serve as a visual boundary or an
  entry point to another area

## Success Criteria

### Measurable Outcomes

- **SC-001**: A player familiar with the original game can complete all
  three levels using the same strategies and reflexes, confirming the
  physics and level design feel faithful
- **SC-002**: All three level layouts match the original tile-by-tile,
  with correct enemy spawn positions and item placements verified against
  reference maps
- **SC-003**: The game maintains a smooth, consistent frame rate during
  all gameplay, with no perceptible stutter during enemy spawning, block
  breaking, or screen transitions
- **SC-004**: Every power-up state transition (Small → Super → Fire, and
  reverse on damage) produces the correct visual change and gameplay
  effect within one frame of the triggering event
- **SC-005**: A first-time player can learn the controls within 30
  seconds and complete World 1-1 within 5 minutes of starting the game

## Assumptions

- The game is a single-player experience; multiplayer (Luigi) is out of
  scope for this version
- Original NES screen resolution proportions are maintained (256×240
  logical pixels, scaled up for display)
- Enemy AI follows the original simple patterns (Goombas walk in one
  direction, Koopa Troopas walk and become kickable shells, Piranha Plants
  cycle in/out of pipes)
- Sound effects and music are provided or created as placeholder assets;
  exact copyrighted audio from the original game will not be used
- The Fire Flower power-up is included (shooting fireballs) but only
  appears in levels where it existed in the original game
- World 1-2 includes the warp zone as in the original, which may skip
  ahead to later worlds not yet implemented (those worlds will show a
  "not available" message or return the player)
- The castle sequence at the end of World 1-3 is a simplified version
  (bridge collapse + clear message) rather than a full boss fight with
  Bowser, matching the original World 1 castle design
- Save/load functionality is out of scope; the game starts fresh each
  session
