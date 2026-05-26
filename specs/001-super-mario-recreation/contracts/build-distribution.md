# Contract: Build & Distribution (PyInstaller)

**Feature Branch**: `001-super-mario-recreation`

**Date**: 2026-05-27

---

## Overview

The game is distributed as a standalone executable built via PyInstaller. Users run the executable directly without installing Python or any dependencies.

## Build Input

- Source code: `src/`
- Assets: `assets/` (sprites, audio, fonts)
- Level data: `src/level/level_data/*.json`
- PyInstaller spec: `build/mario.spec`
- Build script: `build/build.py`

## Build Output

| Platform | Output | Location |
|---|---|---|
| Windows | `mario.exe` | `dist/mario.exe` |
| macOS | `mario` | `dist/mario` |
| Linux | `mario` | `dist/mario` |

## Build Command

```bash
python build/build.py
```

This invokes PyInstaller in `--onefile` mode using the spec file.

## Runtime Contract

### Asset Path Resolution

All asset loading MUST go through the asset loader utility:

```python
def resolve_path(relative_path: str) -> str:
    """Resolve asset path for both dev and frozen (PyInstaller) modes."""
    if getattr(sys, 'frozen', False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)
```

### Asset Directory Structure (bundled)

```
assets/
├── sprites/     — PNG sprite sheets
├── audio/       — WAV/OGG sound effects and music
└── fonts/       — Bitmap fonts
```

### Executable Behavior

1. Double-click or command-line execution launches the game
2. No terminal window appears in release builds (`console=False`)
3. Game window title: "Super Mario Bros"
4. Window size: 768×720 (3x NES resolution of 256×240) or fullscreen toggle
5. Exit: window close button or Alt+F4

## Build Requirements

- PyInstaller >= 6.0
- Target platform must match build platform (cross-compilation not supported)
- All assets must be declared in the `.spec` file's `datas` list
- No external dependencies beyond what PyInstaller bundles
