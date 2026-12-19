"""Legacy import path kept as a thin wrapper over :mod:`mazegen`."""
from .Maze import (
    MazeError, Direction,
    MazeCell, Maze,
    CARDINAL_DIRECTIONS,
    STEP,
    DIRECTION_LETTER
)

__all__ = [
    "MazeError",
    "Direction",
    "MazeCell",
    "MazeOLD",
    "CARDINAL_DIRECTIONS",
    "STEP",
    "DIRECTION_LETTER"
]
__version__ = "1.0.0"
__author__ = ("jgilaber", "pvivas-f")
__license__ = "MIT"
__doc__ = "ANOTAR/REVISAR"
__title__ = "core"
