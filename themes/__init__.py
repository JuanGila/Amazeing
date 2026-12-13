"""
Colour theme helpers kept for backward-compatible imports.
Compatibility exports for the terminal colour themes.
"""
from .MazeTheme import (
    ColorType, MazeThemePalette,
    MazeTheme, MAZE_THEMES, DEFAULT_MAZE_THEME
)

__all__ = [
    "ColorType",
    "MazeThemePalette",
    "MazeTheme",
    "MAZE_THEMES",
    "DEFAULT_MAZE_THEME"
]
__version__ = "1.0.0"
__author__ = ("jgilaber", "pvivas-f")
__license__ = "MIT"
__doc__ = "ANOTAR/REVISAR"
__title__ = "themes"
