# Research: Super Mario Bros First Three Levels

**Feature Branch**: `001-super-mario-recreation`

**Date**: 2026-05-27

---

## R1: Game Loop Architecture

**Decision**: Fixed-timestep loop with accumulator pattern (Glenn Fiedler's "Fix Your Timestep").

**Rationale**: Decoupling physics from rendering gives deterministic, reproducible behavior across hardware. The accumulator pattern prevents physics drift and is essential for replicating the original NES SMB, which ran as a locked 60 ticks-per-second state machine. Cap the accumulator at 0.1s to prevent spiral-of-death when the app stalls.

**Alternatives considered**: Variable delta-time (`velocity * dt`) is simpler but causes non-deterministic physics and floating-point drift. Bare `tick(60)` without accumulator stutters when a frame exceeds budget.

---

## R2: Collision Detection

**Decision**: Separate-axis AABB collision resolution against a tile grid. Move on X, resolve X collisions, then move on Y and resolve Y collisions. Only check tiles within the entity's bounding range using grid index math.

**Rationale**: Separate-axis resolution avoids the common "corner sticking" bug. Grid-based spatial lookup (calculating which tile indices overlap the entity rect) makes each check O(1) relative to level size. For one-way platforms, skip Y-resolution when moving downward and the entity's previous bottom was above the platform top.

**Alternatives considered**: Swept AABB prevents tunneling at very high speeds but adds significant complexity with no real benefit at Mario-style speeds (max ~4 px/frame). Full physics engines (Pymunk) are overkill for a tile-based platformer.

---

## R3: Sprite Animation System

**Decision**: State-machine-driven animation. Each character state (idle, walk, run, jump, fall, skid, die, flagpole) maps to a list of frames from a sprite sheet. Per-state frame duration timer with delta-time accumulation. Reset frame index only when the state changes.

**Rationale**: A finite state machine maps cleanly to Mario's animation logic — each physics state has exactly one animation, and transitions are well-defined. `pygame.Surface.subsurface()` extracts individual frames at load time. Sprite sheet rows map to animation states.

**Alternatives considered**: Simple frame-by-frame cycling without state management works for basic objects (coins, question blocks) but cannot handle state-dependent transitions. Full animation blend trees are unnecessary for 2D sprites.

---

## R4: NES-Accurate Physics Parameters

**Decision**: Use reverse-engineered values from the SMB disassembly, converted to pixels-per-frame at 60fps.

Key values:

| Parameter | Value |
|---|---|
| Max walk speed | 1.5 px/f |
| Max run speed (B held) | 2.5 px/f |
| Max sprint speed | 3.5 px/f |
| Walk/run acceleration | 0.0546875 px/f² |
| Stop deceleration | 0.0546875 px/f² |
| Skid deceleration | 0.125 px/f² |
| Jump initial velocity (slow) | -3.4375 px/f |
| Jump initial velocity (fast) | -3.9375 px/f |
| Max fall speed | 4.3125 px/f |
| Jump gravity (A held, vel < -2) | 0.0625 px/f² |
| Jump gravity (vel >= -2) | 0.3125 px/f² |

**Rationale**: These are fixed-point values from the actual NES ROM disassembly. The critical quirk is that jump gravity is much lower (0.0625) while A is held and velocity is upward, versus much higher (0.3125) once velocity exceeds -2 px/f or A is released — this gives the player variable jump height.

**Alternatives considered**: Deriving values from real-world measurements introduces unnecessary conversion layers. Approximate "feels right" values lose the authentic Mario feel players intuitively recognize.

---

## R5: Level Data Format

**Decision**: Custom JSON format with a 2D tile array and separate object/entity layers for enemies, items, and triggers.

**Rationale**: JSON requires zero external dependencies (Python's `json` module is built-in), gives full schema control, and keeps the project self-contained. Levels defined as 2D arrays of tile IDs with string-based rows for readability (e.g., `"..G..??..B.."` where each character maps to a tile type). Integrates cleanly with PyInstaller packaging.

**Alternatives considered**: TMX via Tiled + PyTMX provides a visual editor but adds a dependency and learning curve. CSV tile grids lack metadata support for entity spawns and tile properties. YAML requires PyYAML dependency.

---

## R6: PyInstaller Packaging

**Decision**: PyInstaller with a `.spec` file, `--onefile` mode for distribution, and a runtime asset-path helper that resolves to `sys._MEIPASS` when frozen.

**Rationale**: The critical pitfall is asset path resolution. In `--onefile` mode, PyInstaller extracts bundled files to a hidden `_MEIPASS` temp directory. Every asset load must go through a helper: `os.path.join(getattr(sys, '_MEIPASS', os.path.dirname(__file__)), relative_path)`. Use the `.spec` file's `datas` list to declare asset directories. Set `console=False` for release.

**Alternatives considered**: cx_Freeze has less community support for Pygame. Nuitka produces faster executables but has more complex setup and less predictable behavior with Pygame. Directory mode (`--onedir`) launches faster but creates a folder rather than a single distributable.
