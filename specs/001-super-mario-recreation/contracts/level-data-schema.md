# Contract: Level Data Format (JSON)

**Feature Branch**: `001-super-mario-recreation`

**Date**: 2026-05-27

---

## Overview

Level data is stored as JSON files in `src/level/level_data/`. Each file defines one level's complete layout, entities, and configuration.

## Schema

```json
{
  "id": "1-1",
  "name": "World 1-1",
  "theme": "overworld",
  "width": 224,
  "height": 15,
  "time_limit": 400,
  "background_color": [92, 148, 252],
  "music_track": "overworld",

  "tile_map": [
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "                                                      ",
    "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG"
  ],

  "tile_legend": {
    " ": "air",
    "G": "ground",
    "B": "brick",
    "?": "question_block",
    "U": "used_block",
    "H": "hard_block",
    "P": "pipe_top_left",
    "p": "pipe_top_right",
    "I": "pipe_body_left",
    "i": "pipe_body_right",
    "F": "flagpole",
    "f": "flagpole_top"
  },

  "blocks": [
    {"x": 16, "y": 10, "content": "coin"},
    {"x": 20, "y": 10, "content": "super_mushroom"},
    {"x": 21, "y": 10, "content": "coin"},
    {"x": 22, "y": 10, "content": "coin"}
  ],

  "enemies": [
    {"type": "goomba", "x": 22, "y": 12},
    {"type": "goomba", "x": 40, "y": 12},
    {"type": "koopa_troopa", "x": 107, "y": 12}
  ],

  "pipes": [
    {"x": 28, "y": 11, "height": 2, "warp_to": null},
    {"x": 38, "y": 10, "height": 3, "warp_to": null},
    {"x": 46, "y": 9, "height": 4, "warp_to": null},
    {"x": 57, "y": 9, "height": 4, "warp_to": "1-2"}
  ],

  "platforms": [
    {"x": 100, "y": 8, "path": "horizontal", "range": [100, 110], "speed": 0.5}
  ],

  "checkpoint_x": 80,
  "flagpole_x": 198,

  "player_spawn": {"x": 3, "y": 12}
}
```

## Field Definitions

| Field | Type | Required | Description |
|---|---|---|---|
| id | string | Yes | World-level identifier (e.g., "1-1", "1-2") |
| name | string | Yes | Display name for HUD |
| theme | string | Yes | One of: `overworld`, `underground`, `treetop`, `castle` |
| width | int | Yes | Level width in tiles |
| height | int | Yes | Level height in tiles (standard: 15 for NES) |
| time_limit | int | Yes | Starting timer value |
| background_color | [int, int, int] | Yes | RGB values for background |
| music_track | string | Yes | Music track identifier |
| tile_map | array[string] | Yes | One string per row; each character maps to a tile type |
| tile_legend | object | Yes | Character-to-tile-type mapping |
| blocks | array[BlockDef] | Yes | Interactive blocks with their content |
| enemies | array[EnemySpawn] | Yes | Enemy spawn definitions |
| pipes | array[PipeDef] | Yes | Pipe definitions with optional warp targets |
| platforms | array[PlatformDef] | No | Moving platform definitions |
| checkpoint_x | int | No | X tile position of midpoint checkpoint |
| flagpole_x | int | No* | X tile position of flagpole (required for surface levels) |
| player_spawn | {x, y} | Yes | Starting position for Mario |

### BlockDef

| Field | Type | Description |
|---|---|---|
| x | int | Tile X position |
| y | int | Tile Y position |
| content | string | One of: `coin`, `super_mushroom`, `fire_flower`, `star`, `1up`, `none` |

### EnemySpawn

| Field | Type | Description |
|---|---|---|
| type | string | One of: `goomba`, `koopa_troopa`, `piranha_plant` |
| x | int | Tile X position |
| y | int | Tile Y position |

### PipeDef

| Field | Type | Description |
|---|---|---|
| x | int | Tile X position (left column) |
| y | int | Tile Y position (top) |
| height | int | Pipe height in tiles (2-4) |
| warp_to | string or null | Target level ID if enterable, null if decorative |

### PlatformDef

| Field | Type | Description |
|---|---|---|
| x | int | Starting tile X position |
| y | int | Tile Y position |
| path | string | `horizontal` or `vertical` |
| range | [float, float] | Min/max position along path axis |
| speed | float | Movement speed in px/frame |

## Validation Rules

1. `tile_map` must have exactly `height` rows
2. Each row must have exactly `width` characters
3. All characters in `tile_map` must appear in `tile_legend`
4. `blocks`, `enemies`, `pipes` positions must reference valid tile coordinates
5. `warp_to` values must reference existing level IDs or be null
6. `theme` must be one of the valid theme values
7. `time_limit` must be > 0
8. `player_spawn` must be on a non-solid tile
