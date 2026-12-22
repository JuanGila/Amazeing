from __future__ import annotations
from enum import StrEnum
from pydantic import BaseModel
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping, TypedDict
from . import AppRendererEnum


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


class ColorType(StrEnum):
    """Types of colors used to render the maze.
    Legacy names for the colour slots of a theme.
    """
    SEED = "seed"
    WALL = "wall"
    OUTER = "outer"
    FLOOR = "floor"
    BACKGROUND = "background"
    END = "end"
    START = "start"
    PATH = "path"


# Los objetos creados con esa clase son inmutables: una vez creados, no puedes modificar sus atributos.
# Si en el menu hay que modificar themes habria que establecerlo en False o buscar otra frorma.
@dataclass(frozen=True)
class MazeThemePalette:
    """Color palette used to render a maze.
    Colores ANSI (índice de 256 colores) de un tema.
    """

    name: str
    seed: str | int
    wall: str | int
    outer: str | int
    floor: str | int
    background: str | int
    end: str | int
    start: str | int
    path: str | int

    def get(self, color_type: ColorType) -> str | int:
        """Return the hexadecimal color for a given color type.
        SIRVE PARA OBTENER EL COLOR CORRESPONDIENTE AL TIPO DE CELDA QUE HAYA QUE PINTAR PARA PINTARLA."""
        return getattr(self, color_type.value)


class _MiniLibXPaletteData(TypedDict):
    background: str
    outer: str
    floor: str
    wall: str
    seed: str
    start: str
    end: str
    path: str


class _TerminalPaletteData(TypedDict):
    background: int
    outer: int
    floor: int
    wall: int
    seed: int
    start: int
    end: int
    path: int


@dataclass(frozen=True)
class MazeTheme:
    """ Represents the Maze Theme to render.
    Usage:
        theme = MAZE_THEMES[MazeThemeEnum.MIDNIGHT_CYBER]
        palette = theme.get_palette(AppRendererEnum.MINILIBX)
        wall_color = palette.get(ColorType.WALL)
    """
    name: MazeThemeEnum
    palettes: Mapping[AppRendererEnum, MazeThemePalette]# este mapping puede fallar en el menu a la hora de modificarlo

    def get_palette(self, renderer: AppRendererEnum) -> MazeThemePalette:
        return self.palettes[renderer]

    @classmethod
    def build_theme(
        cls, name: MazeThemeEnum,
        minilibx: _MiniLibXPaletteData,
        terminal: _TerminalPaletteData,
    ) -> MazeTheme:
        """Crea un tema a partir de sus dos paletas."""
        return cls(
            name=name,
            palettes=MappingProxyType({
                AppRendererEnum.MINILIBX: MazeThemePalette(
                    name=name.value, **minilibx
                ),
                AppRendererEnum.TERMINAL: MazeThemePalette(
                    name=name.value, **terminal
                )
            })
        )
