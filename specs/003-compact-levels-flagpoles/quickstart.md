# Quickstart: Compact Level Reconstruction with Flagpoles

**Feature**: 003-compact-levels-flagpoles
**Date**: 2026-05-27

## Overview

This guide covers how to author and validate the three compact level JSON files. No Python code changes are needed — only the JSON data files in `src/level/level_data/` are modified.

## Step 1: Understand the Level JSON Schema

Each level is a JSON file with this structure:

```json
{
  "id": "1-1",
  "name": "World 1-1",
  "theme": "overworld",
  "width": 80,
  "height": 15,
  "time_limit": 200,
  "background_color": [104, 136, 252],
  "music_track": "overworld",
  "tile_map": [ ... 15 strings, each 80 chars ... ],
  "tile_legend": { " ": "air", "G": "ground", ... },
  "player_spawn": { "x": 3, "y": 12 },
  "blocks": [ ... ],
  "enemies": [ ... ],
  "pipes": [ ... ],
  "platforms": [ ... ],
  "checkpoint_x": 40,
  "flagpole_x": 54
}
```

## Step 2: Author the Tile Map

The `tile_map` is an array of 15 strings, each exactly 80 characters. Available characters:

| Char | Meaning | When to use |
|------|---------|-------------|
| ` ` | Air | Empty space, gaps, above-ground areas |
| `G` | Ground | Floor (rows 13-14), underground ceiling (rows 0-1) |
| `B` | Brick | Breakable blocks, elevated platforms |
| `?` | Question block | Reward blocks (must have matching `blocks` entry) |
| `H` | Hard block | Indestructible platforms, treetop surfaces |
| `P`/`p` | Pipe top | Left/right halves of pipe opening |
| `I`/`i` | Pipe body | Left/right halves of pipe shaft |
| `F` | Flagpole | Pole segments (rows 5-12 at tile 54) |
| `f` | Flagpole top | Ornamental ball (row 4 at tile 54) |

### Tile map template (overworld):

```
Row  0: "                                                                                "
Row  1: "                                                                                "
Row  2: "                                                                                "
Row  3: "                                                                                "
Row  4: "                                                      f                         "
Row  5: "                                                      F                         "
Row  6: "                                                      F                         "
Row  7: "                                                      F                         "
Row  8: "                                                      F                         "
Row  9: "                                                      F                         "
Row 10: "                                                      F                         "
Row 11: "      ??? BB?B                                                                  "
Row 12: "                                                                                "
Row 13: "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG"
Row 14: "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG"
```

## Step 3: Place Blocks

Each `?` character in the tile map MUST have a corresponding entry in the `blocks` array:

```json
{
  "blocks": [
    { "x": 10, "y": 11, "content": "coin" },
    { "x": 11, "y": 11, "content": "super_mushroom" },
    { "x": 12, "y": 11, "content": "coin" }
  ]
}
```

Content types: `coin`, `super_mushroom`, `fire_flower`, `star`, `one_up`, `none`

## Step 4: Place Enemies

Ground enemies spawn at y=12 (one tile above ground):

```json
{
  "enemies": [
    { "type": "goomba", "x": 20, "y": 12 },
    { "type": "koopa_troopa", "x": 35, "y": 12 },
    { "type": "piranha_plant", "x": 25, "y": 11 }
  ]
}
```

## Step 5: Place Pipes

Pipes occupy 2 tiles wide and N tiles tall. Place `P`/`p` at the top row and `I`/`i` for body rows:

```json
{
  "pipes": [
    { "x": 22, "y": 11, "height": 2, "warp_to": null },
    { "x": 42, "y": 10, "height": 3, "warp_to": "1-2" }
  ]
}
```

Tile map at pipe location (x=22, height=2):
```
Row 11: ...Pp...    (pipe top)
Row 12: ...Ii...    (pipe body)
Row 13: GGGGGGGGG   (ground)
```

## Step 6: Place Moving Platforms (Treetop Only)

Platforms use pixel coordinates for range:

```json
{
  "platforms": [
    {
      "x": 20, "y": 8,
      "path": "horizontal",
      "range": [320, 560],
      "speed": 0.5
    }
  ]
}
```

Range calculation: tile_x * 16 = pixel_x. For an 80-tile level, max pixel x = 1280.

## Step 7: Validate

Run the game to verify:
1. Level loads without errors (loader validation checks width, height, required fields)
2. All features are visible during a full playthrough
3. Flagpole triggers level completion
4. Warp pipes connect to correct levels
5. All enemy types appear and behave correctly
6. All block types can be interacted with

## Checklist Per Level

- [ ] Width = 80, Height = 15
- [ ] tile_map has exactly 15 rows, each 80 characters
- [ ] At least one `?` with coin content
- [ ] At least one `?` with power-up content
- [ ] At least one `B` (brick)
- [ ] At least one `H` (hard block)
- [ ] At least one Goomba enemy
- [ ] At least one Koopa Troopa enemy
- [ ] At least one Piranha Plant enemy on a pipe
- [ ] At least one pipe with `P`/`p`/`I`/`i` tiles
- [ ] At least one warp pipe (`warp_to` not null)
- [ ] Flagpole characters (`f` at row 4, `F` at rows 5-12) at tile 54
- [ ] At least one ground gap (missing `G` in rows 13-14)
- [ ] At least one elevated platform section
- [ ] Ground rows 13-14 are solid except at gaps
- [ ] Player spawn at x≈3, y=12
- [ ] checkpoint_x ≈ 40 (informational)
- [ ] flagpole_x = 54 (informational)
