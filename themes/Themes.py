from typing import Final, Mapping
from types import MappingProxyType
from config import MazeTheme, MazeThemeEnum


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
