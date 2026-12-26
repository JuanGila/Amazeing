from __future__ import annotations
from enum import StrEnum
from pydantic import BaseModel
from dataclasses import dataclass
from types import MappingProxyType
from typing import Final, Mapping, TypedDict
from . import AppRendererEnum# esto es muy posiible que genere una dependencia circular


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
    EXIT = "end"
    ENTRY = "start"
    PATH = "path"
    SEED = "seed"
    WALL = "wall"
    OUTER = "outer"
    FLOOR = "floor"
    BACKGROUND = "background"

# Los objetos creados con esa clase son inmutables: una vez creados, no puedes modificar sus atributos.
# Si en el menu hay que modificar themes habria que establecerlo en False o buscar otra frorma.
@dataclass(frozen=True)
class MazeThemePalette:
    """Color palette used to render a maze.
    Colores ANSI (índice de 256 colores) de un tema.
    """

    name: str
    exit: str | int
    entry: str | int
    path: str | int
    seed: str | int
    wall: str | int
    outer: str | int
    floor: str | int
    background: str | int

    def get(self, color_type: ColorType) -> str | int:
        """Return the color for a given color type."""
        return getattr(self, color_type.value)


class _TerminalPaletteData(TypedDict):
    name: str
    exit: int
    entry: int
    path: int
    seed: int
    wall: int
    outer: int
    floor: int
    background: int


class _MinilibxPaletteData(TypedDict):
    name: str
    exit: str
    entry: str
    path: str
    seed: str
    wall: str
    outer: str
    floor: str
    background: str


@dataclass(frozen=True)
class MazeTheme:
    """ Represents the Maze Theme to render.
    Usage:
        theme = MAZE_THEMES[MazeThemeEnum.MIDNIGHT_CYBER]
        palette = theme.get_palette(AppRendererEnum.MINILIBX)
        wall_color = palette.get(ColorType.WALL)
    """
    name: MazeThemeEnum
    palettes: Mapping[AppRendererEnum, MazeThemePalette]

    def get_palette(self, renderer: AppRendererEnum) -> MazeThemePalette:
        return self.palettes[renderer]

    @classmethod
    def build_theme(
        cls, name: MazeThemeEnum,
        minilibx: _MinilibxPaletteData,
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


@dataclass(frozen=True)
class MazeThemeColourType:
    """
    """
    type: ColorType
    options: Mapping[AppRendererEnum, tuple[int | str]]

    def get_option_values(self, renderer: AppRendererEnum) -> tuple[int | str]:
        return self.options[renderer]

    @classmethod
    def build_colour_type(
        cls, colour_type: ColorType,
        terminal: tuple[int], minilibx: tuple[str],
    ) -> MazeThemeColourType:
        """Crea ...¿?"""
        return cls(
            colour_type, MappingProxyType({
                AppRendererEnum.TERMINAL: terminal,
                AppRendererEnum.MINILIBX: minilibx,
            })
        )


COLOR_TYPE_MENU_MESSAGES = Final[Mapping[ColorType, str]] = MappingProxyType({
    ColorType.EXIT: "Select Maze Exit Color",
    ColorType.ENTRY: "Select Maze Entry Color",
    ColorType.PATH: "Select Maze Path Color",
    ColorType.SEED: "Select 42 Pattern Color",
    ColorType.WALL: "Select Maze Wall Color",
    ColorType.OUTER: "Select Maze Outer Color",
    ColorType.FLOOR: "Select Maze Floor Color",
    ColorType.BACKGROUND: "Select Maze Background Color",
})
MIDNIGHT_CYBER_THEME: Final[MazeTheme] = MazeTheme.build_theme(
    MazeThemeEnum.MIDNIGHT_CYBER,
    minilibx=dict(
        background="#0B1020", outer="#151B2E", floor="#111827",
        wall="#00E5FF", seed="#7C3AED", start="#22C55E",
        end="#F59E0B", path="#A78BFA",
    ),
    terminal=dict(
        background=51, outer=46, floor=226, wall=201,
        seed=231, start=82, end=208, path=141,
    )
)
OBSIDIAN_NEON_THEME: Final[MazeTheme] = MazeTheme.build_theme(
    MazeThemeEnum.OBSIDIAN_NEON,
    minilibx=dict(
        background="#09090B", outer="#18181B", wall="#22C55E",
        floor="#111113", seed="#F59E0B", start="#06B6D4",
        end="#EF4444", path="#E879F9",
    ),
    terminal=dict(
        background=46, outer=51, floor=196, wall=226,
        seed=255, start=38, end=203, path=177,
    ),
)
ARCTIC_42_THEME: Final[MazeTheme] = MazeTheme.build_theme(
    MazeThemeEnum.ARCTIC_42,
    minilibx=dict(
        background="#F8FAFC", outer="#E2E8F0", floor="#FFFFFF",
        wall="#2563EB", seed="#06B6D4", start="#16A34A",
        end="#DC2626", path="#7C3AED",
    ),
    terminal=dict(
        background=33, outer=34, floor=160, wall=45,
        seed=220, start=34, end=160, path=93,
    ),
)
SOLAR_POP_THEME: Final[MazeTheme] = MazeTheme.build_theme(
    MazeThemeEnum.SOLAR_POP,
    minilibx=dict(
        background="#FFF7ED", outer="#FED7AA", floor="#FFFBEB",
        wall="#EA580C", seed="#7C3AED", start="#16A34A",
        end="#DC2626", path="#2563EB",
    ),
    terminal=dict(
        background=208, outer=34, floor=160, wall=129,
        seed=220, start=34, end=160, path=63,
    ),
)
OCEAN_42_THEME: Final[MazeTheme] = MazeTheme.build_theme(
    MazeThemeEnum.OCEAN_42,
    minilibx=dict(
        background="#071E26", outer="#0B3C49", floor="#0F172A",
        wall="#22D3EE", seed="#38BDF8", start="#2DD4BF",
        end="#FB7185", path="#FACC15",
    ),
    terminal=dict(
        background=45, outer=49, floor=203, wall=81,
        seed=231, start=43, end=204, path=220,
    ),
)
SYNTHWAVE_42_THEME: Final[MazeTheme] = MazeTheme.build_theme(
    MazeThemeEnum.SYNTHWAVE_42,
    minilibx=dict(
        background="#120A1F", outer="#2A1638", floor="#1B1030",
        wall="#FF2BD6", seed="#7C3AED", start="#00F5D4",
        end="#FF6B35", path="#FDE047",
    ),
    terminal=dict(
        background=200, outer=51, floor=208, wall=129,
        seed=231, start=50, end=202, path=227,
    ),
)
MAZE_THEMES: Final[
    Mapping[MazeThemeEnum, MazeTheme]
] = MappingProxyType({
    item.name: item for item_name, item in globals().items()
    if item_name.endswith("_THEME") and isinstance(item, MazeTheme)
})
DEFAULT_MAZE_THEME: Final[MazeThemeEnum] = MazeThemeEnum.MIDNIGHT_CYBER
AUX_EXIT_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.END,
    terminal=(
        160, 196, 203,  red := 204, 208,  # Rojos y coral
        202, 214, 220, 226,  # Naranjas y amarillos
    ),
    minilibx=(
        "#F59E0B", "#EF4444", "#DC2626", "#FB7185", "#FF6B35",
        "#F97316", "#F43F5E", "#E11D48", "#FF4500", "#FFD700", "#FFFFFF",
    ),
)
AUX_ENTRY_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.START,
    terminal=(
        34, 40, 46, 82, 118,  # Verdes
        43, 48, 49, 50, 121,  # Turquesas y verdes lima
    ),
    minilibx=(
        "#22C55E", "#06B6D4", "#16A34A", "#2DD4BF", "#00F5D4",
        "#4ADE80", "#10B981", "#84CC16", "#14B8A6", "#00FF88", "#FFFFFF",
    ),
)
AUX_PATH_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.PATH,
    terminal=(
        93, 99, 129, 135, 141,  # Violetas
        147, 177, 183, 213, 201,  # Magenta y rosa
        39, 45, 51, 63, 75,  # Cyan y azules
    ),
    minilibx=(
        "#A78BFA", "#E879F9", "#7C3AED", "#FACC15", "#FDE047",
        "#C084FC", "#D946EF", "#FF2BD6", "#60A5FA", "#38BDF8", "#FFFFFF",
    ),
)
AUX_SEED_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.SEED,
    terminal=(
        129, 135, 141, 147, 177,  # Violetas y púrpuras
        208, 214, 220, 226, 231,  # Naranjas, amarillos y blanco
    ),
    minilibx=(
        "#7C3AED", "#F59E0B", "#06B6D4", "#38BDF8", "#FF2BD6",
        "#F472B6", "#A855F7", "#FDE047", "#FB7185", "#34D399", "#FFFFFF",
    ),
)
AUX_WALL_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.WALL,
    terminal=(
        33, 39, 45, 51, 75,  # Azules y cyan
        82, 118, 154, 196, 201,  # Verde, amarillo, rojo y magenta
    ),
    minilibx=(
        "#00E5FF", "#22C55E", "#2563EB", "#EA580C", "#22D3EE",
        "#FF2BD6", "#F43F5E", "#A3E635", "#8B5CF6", "#FACC15", "#FFFFFF",
    ),
)
AUX_OUTER_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.OUTER,
    terminal=(
        8, 18, 23, 52, 53,   # Tonos oscuros
        59, 60, 94, 237, 239,
    ),
    minilibx=(
        "#151B2E", "#18181B", "#E2E8F0", "#FED7AA", "#0B3C49",
        "#2A1638", "#334155", "#3F3F46", "#CBD5E1",
    ),
)
AUX_FLOOR_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.FLOOR,
    terminal=(
        15, 230, 231, 253, 255,  # Claros
        250, 254, 229, 223, 195,
    ),
    minilibx=(
        "#111827", "#111113", "#FFFFFF", "#FFFBEB", "#0F172A",
        "#1B1030", "#1E293B", "#27272A", "#F1F5F9",
    ),
)
AUX_BACKGROUND_COLOR_TYPE_OPTION: Final[
    MazeThemeColourType
] = MazeThemeColourType.build_colour_type(
    ColorType.BACKGROUND,
    terminal=(
        0, 16, 17, 18, 232,  # Negros y azules oscuros
        235, 236, 238, 240,  # Grises oscuros
    ),
    minilibx=(
        "#000000", "#0B1020", "#09090B", "#071E26",
        "#120A1F", "#1E293B", "#27272A", "#F8FAFC", "#FFF7ED",
    ),
)
AUX_COLOR_OPTIONS: Final[
    Mapping[ColorType, MazeThemeColourType]
] = MappingProxyType({
    item.type: item for item_name, item in globals().items()
    if item_name.endswith("_COLOR_TYPE_OPTION")
    and isinstance(item, MazeThemeColourType)
})
