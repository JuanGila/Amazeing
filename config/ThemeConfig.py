from __future__ import annotations
from enum import StrEnum
from pydantic import BaseModel
from dataclasses import dataclass
from types import MappingProxyType
from typing import Final, Mapping, TypedDict
from . import AppRendererEnum


class MazeThemeEnum(StrEnum):
    """List of available maze themes."""
    OCEAN_42 = "ocean"
    SOLAR_POP = "solar"
    ARCTIC_42 = "arctic"
    SYNTHWAVE_42 = "synthwave"
    OBSIDIAN_NEON = "obsidian"
    MIDNIGHT_CYBER = "midnight"


class ThemeConfig(BaseModel):
    maze_theme: MazeThemeEnum


class ColorType(StrEnum):
    """Types of colors used to render the maze.
    Legacy names for the colour slots of a theme.
    """
    END = "end"
    START = "start"
    PATH = "path"
    SEED = "seed"
    WALL = "wall"
    OUTER = "outer"
    FLOOR = "floor"
    BACKGROUND = "background"

COLOR_TYPES: tuple[ColorType, ...] = tuple(color.value for color in ColorType)
COLOR_TYPE_MENU_MESSAGES = Final[dict[ColorType, str]] = MappingProxyType({
    ColorType.END: "Select Maze Exit Color",
    ColorType.START: "Select Maze Entry Color",
    ColorType.PATH: "Select Maze Path Color",
    ColorType.SEED: "Select 42 Pattern Color",
    ColorType.WALL: "Select Maze Wall Color",
    ColorType.OUTER: "Select Maze Outer Color",
    ColorType.FLOOR: "Select Maze Floor Color",
    ColorType.BACKGROUND: "Select Maze Background Color",
})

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
        """Return the color for a given color type."""
        return getattr(self, color_type.value)


class _TerminalPaletteData(TypedDict):
    background: int
    outer: int
    floor: int
    wall: int
    seed: int
    start: int
    end: int
    path: int


class _MiniLibXPaletteData(TypedDict):
    background: str
    outer: str
    floor: str
    wall: str
    seed: str
    start: str
    end: str
    path: str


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
            name, MappingProxyType({
                AppRendererEnum.MINILIBX: MazeThemePalette(
                    name=name.value, **minilibx
                ),
                AppRendererEnum.TERMINAL: MazeThemePalette(
                    name=name.value, **terminal
                )
            })
        )

TERMINAL_COLOR_OPTIONS: Final[
    Mapping[ColorType, tuple[int, ...]]
] = MappingProxyType({
    ColorType.END: (
        160, 196, 203,  red := 204, 208,  # Rojos y coral
        202, 214, 220, 226,  # Naranjas y amarillos
    ),
    ColorType.START: (
        34, 40, 46, 82, 118,  # Verdes
        43, 48, 49, 50, 121,  # Turquesas y verdes lima
    ),
    ColorType.PATH: (
        93, 99, 129, 135, 141,  # Violetas
        147, 177, 183, 213, 201,  # Magenta y rosa
        39, 45, 51, 63, 75,  # Cyan y azules
    ),
    ColorType.SEED: (
        129, 135, 141, 147, 177,  # Violetas y púrpuras
        208, 214, 220, 226, 231,  # Naranjas, amarillos y blanco
    ),
    ColorType.WALL: (
        33, 39, 45, 51, 75,  # Azules y cyan
        82, 118, 154, 196, 201,  # Verde, amarillo, rojo y magenta
    ),
    ColorType.OUTER: (
        8, 18, 23, 52, 53,   # Tonos oscuros
        59, 60, 94, 237, 239,
    ),
    ColorType.FLOOR: (
        15, 230, 231, 253, 255,  # Claros
        250, 254, 229, 223, 195,
    ),
    ColorType.BACKGROUND: (
        0, 16, 17, 18, 232,  # Negros y azules oscuros
        235, 236, 238, 240,  # Grises oscuros
    ),
})
MINILIBX_COLOR_OPTIONS: Final[
    Mapping[ColorType, tuple[int, ...]]
] = MappingProxyType({
    ColorType.END: (
        "#F59E0B", "#EF4444", "#DC2626", "#FB7185", "#FF6B35",
        "#F97316", "#F43F5E", "#E11D48", "#FF4500",
        "#FFD700", "#FFFFFF",
    ),
    ColorType.START: (
        "#22C55E", "#06B6D4", "#16A34A", "#2DD4BF", "#00F5D4",
        "#4ADE80", "#10B981", "#84CC16", "#14B8A6",
        "#00FF88", "#FFFFFF",
    ),
    ColorType.PATH: (
        "#A78BFA", "#E879F9", "#7C3AED", "#FACC15", "#FDE047",
        "#C084FC", "#D946EF", "#FF2BD6", "#60A5FA",
        "#38BDF8", "#FFFFFF",
    ),
    ColorType.SEED: (
        "#7C3AED", "#F59E0B", "#06B6D4", "#38BDF8", "#FF2BD6",
        "#F472B6", "#A855F7", "#FDE047", "#FB7185",
        "#34D399", "#FFFFFF",
    ),
    ColorType.WALL: (
        "#00E5FF", "#22C55E", "#2563EB", "#EA580C", "#22D3EE",
        "#FF2BD6", "#F43F5E", "#A3E635", "#8B5CF6",
        "#FACC15", "#FFFFFF",
    ),
    ColorType.OUTER: (
        "#151B2E", "#18181B", "#E2E8F0", "#FED7AA", "#0B3C49",
        "#2A1638", "#334155", "#3F3F46", "#CBD5E1",
    ),
    ColorType.FLOOR: (
        "#111827", "#111113", "#FFFFFF", "#FFFBEB", "#0F172A",
        "#1B1030", "#1E293B", "#27272A", "#F1F5F9",
    ),
    ColorType.BACKGROUND: (
        "#000000", "#0B1020", "#09090B", "#071E26", "#120A1F",
        "#1E293B", "#27272A", "#F8FAFC", "#FFF7ED",
    ),
})
AUX_COLOR_OPTIONS: Final[
    dict[AppRendererEnum, Mapping[ColorType, tuple[int, ...]]]
] = MappingProxyType({
    AppRendererEnum.TERMINAL: TERMINAL_COLOR_OPTIONS,
    AppRendererEnum.MINILIBX: MINILIBX_COLOR_OPTIONS
})
