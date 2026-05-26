# Data Model: Super Mario Bros First Three Levels

**Feature Branch**: `001-super-mario-recreation`

**Date**: 2026-05-27

---

## Entities

### Mario (Player)

The player-controlled character with physics, power states, and animation.

| Field | Type | Description |
|---|---|---|
| position | Vector2D (float, float) | World-space position (top-left of bounding box) |
| velocity | Vector2D (float, float) | Current velocity in px/frame |
| power_state | enum | `SMALL`, `SUPER`, `FIRE`, `DEAD` |
| facing | enum | `LEFT`, `RIGHT` |
| grounded | bool | Whether Mario is on a surface |
| invincible | bool | Temporary invincibility after damage |
| invincible_timer | int | Frames remaining for invincibility |
| flagpole_sliding | bool | Whether sliding down flagpole |
| lives | int | Remaining lives |
| score | int | Current score |
| coins | int | Coins collected |

**Power State Transitions**:
- `SMALL` → `SUPER`: Collect Super Mushroom
- `SUPER` → `FIRE`: Collect Fire Flower
- `SMALL` → `DEAD`: Take any damage or fall in pit
- `SUPER` → `SMALL`: Take damage (with invincibility frames)
- `FIRE` → `SUPER`: Take damage (with invincibility frames)
- `DEAD` → `SMALL`: Respawn

**Validation Rules**:
- Position must stay within level bounds (x >= 0)
- Velocity capped at max fall speed (4.3125 px/f vertically)
- Score increments in standard values: 100, 200, 400, 800, 1000, 2000, 4000, 5000, 8000
- Coins award extra life at 100

---

### Enemy

Base type for all enemies with shared movement and collision behavior.

| Field | Type | Description |
|---|---|---|
| enemy_type | enum | `GOOMBA`, `KOOPA_TROOPA`, `PIRANHA_PLANT` |
| position | Vector2D | World-space position |
| velocity | Vector2D | Current velocity |
| facing | enum | `LEFT`, `RIGHT` |
| active | bool | Whether the enemy is alive and active |
| death_timer | int | Frames until removal after death animation |

**Goomba State Machine**:
- `WALKING` → `SQUISHED`: Stomped from above (flattened, removed after timer)
- `WALKING` → `FALLING`: Walks off edge

**Koopa Troopa State Machine**:
- `WALKING` → `SHELL_IDLE`: Stomped (shell sits still)
- `SHELL_IDLE` → `SHELL_MOVING`: Kicked by Mario
- `SHELL_MOVING` → `SHELL_IDLE`: Stomped while moving
- `SHELL_MOVING` → `WALKING`: Shell stops after time (optional)
- Any state → removes enemies it hits while `SHELL_MOVING`

**Piranha Plant State Machine**:
- `HIDDEN` → `EMERGING`: Timer triggers emergence
- `EMERGING` → `VISIBLE`: Fully emerged
- `VISIBLE` → `RETREATING`: Timer triggers retreat
- `RETREATING` → `HIDDEN`: Fully hidden
- Must not emerge if Mario is standing on its pipe

---

### Block

Interactive tile entities with hit behavior.

| Field | Type | Description |
|---|---|---|
| block_type | enum | `QUESTION`, `BRICK`, `USED`, `GROUND`, `HARD` |
| position | Vector2D | Tile-grid position |
| content | enum | `COIN`, `SUPER_MUSHROOM`, `FIRE_FLOWER`, `STAR`, `1UP`, `NONE` |
| hit | bool | Whether the block has been activated |
| bump_offset | float | Visual bump animation offset |

**Block Behaviors**:
- `QUESTION` + hit from below → spawns content item, becomes `USED`
- `BRICK` + hit by Small Mario → bump animation only (no break)
- `BRICK` + hit by Super/Fire Mario → break animation (debris particles)
- `USED` → no interaction possible
- `GROUND` / `HARD` → indestructible, no interaction

---

### Item

Collectible items spawned from blocks or placed in the level.

| Field | Type | Description |
|---|---|---|
| item_type | enum | `SUPER_MUSHROOM`, `FIRE_FLOWER`, `COIN`, `STAR`, `1UP_MUSHROOM` |
| position | Vector2D | World-space position |
| velocity | Vector2D | Current velocity |
| active | bool | Whether the item exists in the world |
| emerging | bool | Whether the item is still emerging from its block |

**Item Behaviors**:
- `SUPER_MUSHROOM`: Emerges upward from block, then moves rightward along ground, bounces off walls
- `FIRE_FLOWER`: Emerges upward from block, stationary until collected
- `COIN`: Either placed in level (instant collect) or spawned from ? Block (fly-up animation)
- `STAR`: Emerges from block, moves and bounces with gravity
- `1UP_MUSHROOM`: Same movement as Super Mushroom, awards extra life

---

### Level

Data structure holding all level content.

| Field | Type | Description |
|---|---|---|
| level_id | string | World-level identifier (e.g., "1-1") |
| theme | enum | `OVERWORLD`, `UNDERGROUND`, `CASTLE`, `TREETOP` |
| tile_map | 2D array of int | Tile IDs at each grid position |
| width | int | Width in tiles |
| height | int | Height in tiles |
| enemies | list[EnemySpawn] | Enemy spawn definitions |
| items | list[ItemSpawn] | Item/block content definitions |
| blocks | list[BlockDef] | Interactive block definitions |
| pipes | list[PipeDef] | Pipe definitions (visual + warp) |
| platforms | list[PlatformDef] | Moving platform definitions |
| checkpoint_x | int | X position of midpoint checkpoint flag |
| flagpole_x | int | X position of end-level flagpole |
| time_limit | int | Starting timer value (400) |
| background_color | tuple | RGB background color |
| music_track | string | Music identifier |

---

### Moving Platform (Lift)

Platforms that follow predefined paths.

| Field | Type | Description |
|---|---|---|
| position | Vector2D | Current world position |
| path_type | enum | `HORIZONTAL`, `VERTICAL` |
| range_min | float | Minimum position along path axis |
| range_max | float | Maximum position along path axis |
| speed | float | Movement speed in px/frame |
| direction | int | Current direction (+1 or -1) |

---

### Game State

Global game state tracking progress across levels.

| Field | Type | Description |
|---|---|---|
| current_world | int | Current world number |
| current_level | int | Current level within world |
| lives | int | Remaining lives (starts at 3) |
| score | int | Total score |
| coins | int | Total coins collected |
| timer | int | Level countdown timer |
| game_phase | enum | `TITLE`, `PLAYING`, `PAUSED`, `LEVEL_COMPLETE`, `GAME_OVER`, `DYING` |
| checkpoint_active | bool | Whether the midpoint was reached |

**State Transitions**:
- `TITLE` → `PLAYING`: Player presses start
- `PLAYING` → `DYING`: Mario dies
- `PLAYING` → `LEVEL_COMPLETE`: Flagpole/castle reached
- `PLAYING` → `PAUSED`: Player presses pause
- `PAUSED` → `PLAYING`: Player presses pause again
- `DYING` → `PLAYING`: Respawn (if lives > 0)
- `DYING` → `GAME_OVER`: No lives remaining
- `LEVEL_COMPLETE` → `PLAYING`: Next level begins
- `GAME_OVER` → `TITLE`: Player returns to title screen

---

## Relationships

```
Game State 1──* Level (sequential progression)
Level 1──* Enemy (spawns defined in level data)
Level 1──* Block (interactive blocks defined in level data)
Level 1──* Item (item placements defined in level data)
Level 1──* Moving Platform (lifts defined in level data)
Mario *──1 Game State (player stats tracked globally)
Mario 1──* Enemy (collision/stomp interactions)
Mario 1──* Block (hit from below interactions)
Mario 1──* Item (collection interactions)
Mario 1──* Moving Platform (riding mechanics)
```

## Validation Rules

1. Tile map dimensions must be consistent (width × height matches array size)
2. Enemy spawn positions must be on valid (non-solid) tiles
3. Block content types must be valid for their block type (? Blocks can contain items; bricks cannot)
4. Level time limit must be > 0
5. Mario's bounding box: Small = 16×16, Super/Fire = 16×32 pixels (at NES resolution)
6. All physics values must use named constants from `physics/constants.py`
7. Score values must be from the standard set: {100, 200, 400, 800, 1000, 2000, 4000, 5000, 8000}
8. Coin count must reset or persist per the original game (persists across levels)
