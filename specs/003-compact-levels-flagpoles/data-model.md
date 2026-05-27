# Data Model: Compact Level Reconstruction with Flagpoles

**Feature**: 003-compact-levels-flagpoles
**Date**: 2026-05-27

## Entities

### Level (JSON File)

Represents a complete playable level stored as a JSON file.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | string | YES | Level identifier (e.g., "1-1", "1-2", "1-3") |
| name | string | YES | Display name (e.g., "World 1-1") |
| theme | string | YES | Visual theme: "overworld", "underground", or "treetop" |
| width | integer | YES | Tile grid width (80 for all compact levels) |
| height | integer | YES | Tile grid height (15 for all levels) |
| time_limit | integer | YES | Countdown timer in seconds (must be > 0) |
| background_color | array[int, int, int] | no | RGB color override for background |
| music_track | string | no | Audio track identifier |
| tile_map | array[string] | YES | 15 strings, each exactly 80 characters long |
| tile_legend | object | YES | Maps single characters to tile type names |
| player_spawn | object | YES | Player starting position `{x, y}` in tile coordinates |
| blocks | array[Block] | no | Interactive blocks with content |
| enemies | array[Enemy] | no | Enemy spawn positions |
| pipes | array[Pipe] | no | Pipe structures with optional warp |
| platforms | array[Platform] | no | Moving platform definitions |
| checkpoint_x | integer | no | Informational (engine computes as width/2) |
| flagpole_x | integer | no | Informational (engine computes as width-26) |

**Validation rules**:
- `tile_map` must have exactly `height` rows
- Each row must have exactly `width` characters
- `width` = 80 for all compact levels
- `height` = 15 for all levels
- `time_limit` > 0

### Block

An interactive block placed at a tile position with a content reward.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| x | integer | YES | Tile column (0-79) |
| y | integer | YES | Tile row (0-14) |
| content | string | YES | Reward type: "coin", "super_mushroom", "fire_flower", "star", "one_up", "none" |

**Validation rules**:
- Block position must correspond to a `?` or `B` character in the tile_map
- Content type must be a valid ContentType enum value

### Enemy

An enemy entity spawned at a tile position.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| type | string | YES | Enemy type: "goomba", "koopa_troopa", "piranha_plant" |
| x | integer | YES | Tile column (0-79) |
| y | integer | YES | Tile row (0-14) |

**Validation rules**:
- Ground enemies (goomba, koopa_troopa): y must be 12 (one row above ground rows 13-14)
- Piranha plants: y must correspond to a pipe top row (pipe_y - 1 typically)
- x must be within level width

### Pipe

A pipe structure at a tile position, optionally warping to another level.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| x | integer | YES | Tile column for left edge (0-79) |
| y | integer | YES | Tile row for pipe top |
| height | integer | YES | Pipe height in tiles (2-5) |
| warp_to | string/null | YES | Target level ID (e.g., "1-2") or null |

**Validation rules**:
- Pipe occupies columns x and x+1 (2 tiles wide)
- Pipe top uses `P`/`p` characters; body uses `I`/`i` characters
- warp_to must reference a valid level ID or be null

### Platform (Moving)

A moving platform that travels along a horizontal or vertical path.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| x | integer | YES | Starting tile column |
| y | integer | YES | Starting tile row |
| path | string | YES | Movement axis: "horizontal" or "vertical" |
| range | array[int, int] | YES | Pixel range [start, end] of movement |
| speed | float | YES | Movement speed in pixels per frame |

**Validation rules**:
- Horizontal range must be within level pixel width (0 - 1280)
- Vertical range must be within level pixel height (0 - 240)
- Speed > 0

## Tile Map Characters

| Char | Tile Type | Solid | Used In Themes |
|------|-----------|-------|----------------|
| ` `  | air       | No    | All |
| `G`  | ground   | Yes   | All (underground: ceiling too) |
| `B`  | brick    | Yes   | All |
| `?`  | question_block | Yes | All |
| `U`  | used_block | Yes | Runtime only (replaces `?`) |
| `H`  | hard_block | Yes | All (primary in treetop) |
| `P`  | pipe_top_left | Yes | All |
| `p`  | pipe_top_right | Yes | All |
| `I`  | pipe_body_left | Yes | All |
| `i`  | pipe_body_right | Yes | All |
| `F`  | flagpole | No    | All (end of level) |
| `f`  | flagpole_top | No | All (flagpole ornament) |

## Level Layout Grid Template

Each level has 15 rows (y=0 top to y=14 bottom):

```
Row  0: Ceiling (underground: GGGG..., others: spaces)
Row  1: Ceiling (underground: GGGG..., others: spaces)
Row  2: Upper air
Row  3: Upper air
Row  4: Flagpole top position (f)
Row  5: Flagpole segment (F)
Row  6: Elevated blocks / underground features
Row  7: Elevated blocks
Row  8: Elevated blocks
Row  9: Mid-level platforms
Row 10: Mid-level platforms
Row 11: Lower block rows (standard block placement height)
Row 12: Enemy spawn row (ground-level entities)
Row 13: Ground (GGGG...)
Row 14: Ground (GGGG...)
```

## Entity Relationships

```
Level 1---* Block
Level 1---* Enemy
Level 1---* Pipe
Level 1---* Platform
Pipe *---0..1 Level (warp_to)
Level ---> Player (spawn position)
```

## State Transitions

### Level Progression

```
Title --> Level 1-1 --flagpole--> Level 1-2 --flagpole--> Level 1-3 --flagpole--> World Clear
   ^                                                                  |
   +----- warp pipe (1-3 to 1-1 bonus) ------------------------------+
```

Warp pipe alternate paths:
- Level 1-1 pipe --> Level 1-2
- Level 1-2 pipe --> Level 1-3
- Level 1-3 pipe --> Level 1-1 (bonus loop)
