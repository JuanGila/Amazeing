"""Reusable maze generation package.

The public API is intentionally small: one generator class plus the
model types needed to inspect and export the resulting maze.
"""

from .MazeGenerator import MazeGenerator

__all__ = [
    "MazeGenerator",
]
__version__ = "1.0.0"
__author__ = ("jgilaber", "pvivas-f")
__license__ = "MIT"
__doc__ = "ANOTAR/REVISAR"
__title__ = "generator"
