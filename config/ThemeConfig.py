from __future__ import annotations
from enum import StrEnum
from pydantic import BaseModel


class MazeThemeEnum(StrEnum):
    """List of available maze themes."""
    MIDNIGHT_CYBER = "midnight"
    OBSIDIAN_NEON = "obsidian"
    ARCTIC_42 = "arctic"
    SOLAR_POP = "solar"
    OCEAN_42 = "ocean"
    SYNTHWAVE_42 = "synthwave"


class ThemeConfig(BaseModel):
    maze_theme: MazeThemeEnum
