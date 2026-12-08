"""Reusable maze generation package.

The public API is intentionally small: one generator class plus the
model types needed to inspect and export the resulting maze.
"""

from ..generator.generator import MazeGenerator

__all__ = [
    "MazeGenerator",
]

__version__ = "1.0.0"
