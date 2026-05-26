<!--
Sync Impact Report
==================
Version change: 1.0.0 → 1.0.1 (PATCH: platform/tech stack clarified from web/JS to Python/Pygame)
Modified principles: None
Modified sections:
  - Platform & Technology Standards (Python 3.10+ / Pygame / desktop target)
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ compatible
  - .specify/templates/spec-template.md ✅ compatible
  - .specify/templates/tasks-template.md ✅ compatible
Follow-up TODOs: None
-->

# Super Mario Game Constitution

## Core Principles

### I. Code Quality & Architecture

All game code MUST follow a modular entity-component architecture. Each game
entity (player, enemy, item, level) is a self-contained module with clear
interfaces. Modules MUST NOT create circular dependencies. Shared utilities
(reset, collision, rendering) live in dedicated utility modules.

Rules:
- Every module MUST have a single, clear responsibility
- Game state MUST be separated from rendering logic
- Magic numbers are forbidden — use named constants for physics values
  (gravity, jump force, max speed, friction)
- All public functions MUST be documented with parameter types and return
  values
- Code MUST pass the project's linter with zero warnings before commit

**Rationale**: A platformer has many interacting systems (physics, collision,
animation, AI). Without strict modularity, debugging becomes exponentially
harder as features accumulate. Named constants make tuning feel "right" rather
than arbitrary.

### II. Test-First Development

Tests are MANDATORY for all non-trivial game logic. Physics calculations,
collision detection, scoring, state transitions, and entity behavior MUST have
unit tests that pass before implementation is considered complete.

Rules:
- Write tests for game logic before (or alongside) implementation
- Collision detection MUST have dedicated test suites with known edge cases
- Scoring and state machines MUST have exhaustive state-transition tests
- Integration tests MUST verify at minimum: player movement, enemy AI,
  level loading, and game-over conditions
- All tests MUST pass before a feature branch can be merged
- Test coverage for game-logic modules MUST not fall below 80%

**Rationale**: Platformer physics and collision have countless edge cases
(player stuck in walls, clip through floors, incorrect jump arcs). Automated
tests catch regressions that manual playtesting alone will miss, especially
after tuning passes.

### III. User Experience Consistency

The game MUST deliver a consistent, polished feel across all levels and
interactions. Controls MUST be responsive and predictable — the same input
always produces the same result. Visual feedback MUST accompany every player
action within one frame.

Rules:
- Input latency MUST NOT exceed 2 frames (approximately 33ms at 60fps)
- Jump mechanics MUST feel identical across all level contexts
- Every player action (jump, stomp, collect, damage) MUST have immediate
  visual and audio feedback
- HUD elements (score, lives, timer) MUST update within the same frame as
  the triggering event
- Death and respawn sequences MUST be skippable after the first viewing
- Menu navigation MUST support both keyboard and gamepad with consistent
  button mappings throughout

**Rationale**: Platformers live or die by "game feel." Inconsistent physics
or delayed feedback breaks player trust and makes the game feel unfair. Super
Mario's enduring appeal is built on tight, predictable controls.

### IV. Performance Standards

The game MUST maintain a stable frame rate at the target refresh rate under
all conditions. No loading screen, enemy spawn, or particle effect may cause
a perceptible frame drop.

Rules:
- Target: locked 60fps on minimum-spec hardware with zero frame drops
- Maximum acceptable frame time variance: 2ms (frame-to-frame jitter)
- Level load times MUST be under 2 seconds
- Memory usage MUST not grow unbounded during gameplay (no leaks across
  level transitions or repeated deaths/retries)
- Entity count MUST be capped per level; exceeding the cap triggers object
  pooling rather than dynamic allocation
- Sprite sheets and audio assets MUST be preloaded before level start;
  no runtime asset loading during active gameplay

**Rationale**: Frame drops in a platformer cause missed jumps, unfair deaths,
and player frustration. Performance is a feature, not an optimization pass.

### V. Game Engine Modularity

The game engine and game content MUST be strictly separated. Engine systems
(rendering, audio, input, physics) MUST be reusable without game-specific
logic. Game content (levels, sprites, entity definitions) MUST be data-driven
and loadable from external files.

Rules:
- Level layouts MUST be defined in data files (JSON, TMX, or equivalent),
  NOT hardcoded
- Entity behavior MUST be configurable through data or scripting, not
  requiring engine source changes
- Asset paths MUST be resolved through a central asset manifest
- The rendering layer MUST be abstracted so the game can run on different
  backends (Canvas 2D, WebGL, etc.) without game-logic changes
- Adding a new enemy type MUST NOT require changes to more than 3 files

**Rationale**: Hardcoded levels and tightly coupled engine/game code make
iteration slow and reuse impossible. Data-driven design enables rapid level
creation, easy modding, and keeps the codebase maintainable.

## Platform & Technology Standards

**Language/Version**: Python 3.10+

**Primary Dependencies**: Pygame — MUST use the latest stable release

**Target Platform**: Desktop (Windows, macOS, Linux)

**Testing Framework**: pytest with pygame-specific test helpers;
MUST support unit, integration, and visual regression testing

**Build Tooling**: MUST produce a standalone executable or runnable
Python package (e.g., via PyInstaller or pip-installable package)

**Asset Pipeline**: Sprite sheets MUST be packed into texture atlases.
Audio MUST use WAV or OGG format (natively supported by Pygame mixer).

## Development Workflow & Quality Gates

Every feature branch MUST pass these gates before merge:

1. **Lint Check**: Zero warnings from the configured linter
2. **Unit Tests**: All tests pass; coverage for touched modules ≥ 80%
3. **Integration Tests**: All integration tests pass
4. **Performance Check**: Frame rate stays at 60fps during automated
   playthrough of affected levels
5. **Manual Playtest**: At least one manual playtest verifying controls,
   visuals, and audio feel correct

Commit conventions:
- Use conventional commit format (feat:, fix:, perf:, refactor:, test:)
- One logical change per commit
- Commits MUST NOT leave the game in a broken (unrunnable) state

## Governance

This constitution is the authoritative source for development standards on
the Super Mario Game project. It supersedes any conflicting guidance in
individual files or verbal agreements.

Amendment process:
- Any principle change MUST be documented with rationale and filed as a
  constitution amendment
- MAJOR version: principle removal or backward-incompatible redefinition
- MINOR version: new principle or materially expanded guidance
- PATCH version: clarifications, wording fixes, non-semantic refinements
- All amendments MUST update dependent templates within the same commit

Compliance:
- Every implementation plan (plan.md) MUST include a Constitution Check
  section verifying alignment with all principles
- Complexity violations (e.g., a principle that cannot be followed) MUST
  be documented in the plan's Complexity Tracking table with justification

**Version**: 1.0.1 | **Ratified**: 2026-05-27 | **Last Amended**: 2026-05-27
