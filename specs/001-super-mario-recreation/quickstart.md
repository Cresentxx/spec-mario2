# Quickstart: Super Mario Bros First Three Levels

**Feature Branch**: `001-super-mario-recreation`

**Date**: 2026-05-27

---

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

## Setup

```bash
# Clone the repository
git clone <repo-url>
cd spec-mario

# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Game

```bash
# Run from project root
python src/main.py
```

## Controls

| Action | Keyboard |
|---|---|
| Move left | Left Arrow or A |
| Move right | Right Arrow or D |
| Jump | Space or Up Arrow or W |
| Run / Fireball | Left Shift or Right Shift |
| Pause | Escape or P |
| Start | Enter |

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run only unit tests
pytest tests/unit/

# Run only integration tests
pytest tests/integration/

# Run with coverage report
pytest --cov=src --cov-report=term-missing
```

## Building the Executable

```bash
# Build standalone executable (single file)
python build/build.py

# Output will be in dist/mario.exe (Windows) or dist/mario (macOS/Linux)
```

## Project Layout

```
src/           — Game source code
  engine/      — Core engine systems (loop, renderer, audio, input, camera)
  entities/    — Game entities (player, enemies, blocks, items, platforms)
  physics/     — Physics constants, collision detection, movement
  animation/   — Sprite sheet loading and state-machine animation
  level/       — Level loading and tile map management
  game/        — Game state, HUD, screens
  util/        — Asset loading and utility functions
assets/        — Sprites, audio, fonts
tests/         — Unit and integration tests
build/         — Build scripts and PyInstaller spec
```
