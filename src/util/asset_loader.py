import os
import sys


def resolve_path(relative_path: str) -> str:
    """Resolve asset path for both dev and frozen (PyInstaller) modes."""
    if getattr(sys, "frozen", False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)
