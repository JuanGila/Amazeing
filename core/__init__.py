"""Legacy import path kept as a thin wrapper over :mod:`mazegen`."""
from .Maze import (
    MazeError, MazeDirection,
    MazeCell, Maze,
    CARDINAL_DIRECTIONS
)

__all__ = [
    "MazeError",
    "MazeDirection",
    "MazeCell",
    "MazeOLD",
    "CARDINAL_DIRECTIONS"
]
__version__ = "1.0.0"
__author__ = ("jgilaber", "pvivas-f")
__license__ = "MIT"
__doc__ = "ANOTAR/REVISAR"
__title__ = "core"
