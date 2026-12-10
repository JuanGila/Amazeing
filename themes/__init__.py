"""
Colour theme helpers kept for backward-compatible imports.
Compatibility exports for the terminal colour themes.
"""
from .MazeTheme import (
    MazeThemeEnum, MazeRendererEnum, ColorType,
    MazeThemePalette, MazeTheme, RESET,
    DEFAULT_THEME, MAZE_THEMES,
    MAZE_RENDERERS, DEFAULT_RENDERER
)

__all__ = [
    "MazeThemeEnum",
    "MazeRendererEnum",
    "ColorType",
    "MazeThemePalette",
    "MazeTheme",
    "RESET",
    "DEFAULT_THEME",
    "MAZE_THEMES",
    "DEFAULT_RENDERER",
    "MAZE_RENDERERS",
]
__version__ = "1.0.0"
__author__ = ("jgilaber", "pvivas-f")
__license__ = "MIT"
__doc__ = "ANOTAR/REVISAR"
__title__ = "themes"
