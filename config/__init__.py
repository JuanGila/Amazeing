from .RendererConfig import (
    RendererConfig, AppRendererEnum, RESET,
    MAZE_RENDERERS, DEFAULT_MAZE_RENDERER
)
from .MazeConfig import (
    MAZE_GEN_ALGORITHMS, MAZE_SOLV_ALGORITHMS,
    DEFAULT_ALGORITHM_GEN, DEFAULT_ALGORITHM_SOLV,
    MazeConfig, MazeAlgorithmGen, MazeAlgorithmSolv,
)
from .AppConfig import AppConfig, ConfigError
from .ThemeConfig import ThemeConfig, MazeThemeEnum

__all__ = [
    "AppConfig",
    "ConfigError",
    "MazeConfig",
    "ThemeConfig",
    "MazeThemeEnum",
    "RendererConfig",
    "AppRendererEnum",
    "MazeAlgorithmGen",
    "MazeAlgorithmSolv",
    "RESET",
    "MAZE_RENDERERS",
    "MAZE_GEN_ALGORITHMS",
    "MAZE_SOLV_ALGORITHMS",
    "DEFAULT_MAZE_RENDERER",
    "DEFAULT_ALGORITHM_GEN",
    "DEFAULT_ALGORITHM_SOLV"
]
__version__ = "1.0.0"
__author__ = ("jgilaber", "pvivas-f")
__license__ = "MIT"
__doc__ = "ANOTAR/REVISAR"
__title__ = "config"
