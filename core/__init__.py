"""Legacy import path kept as a thin wrapper over :mod:`mazegen`."""

from .MazeOLD import (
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
