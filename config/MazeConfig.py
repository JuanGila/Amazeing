from __future__ import annotations
from enum import StrEnum
from typing import Final
from pydantic import BaseModel


class MazeAlgorithmGen(StrEnum):
    DFS_ALGORITHM = "dfs"
    HUNT_AND_KILL_ALGORITHM = "hunt_and_kill"
    # RECURSIVE_BACKTRACKER_ALGORITHM = "recursive_backtracker"


class MazeAlgorithmSolv(StrEnum):
    BFS_ALGORITHM = "bfs"
    A_STAR_ALGORITHM = "a_star"
    # RECURSIVE_BACKTRACKER_ALGORITHM = "recursive_backtracker"


class MazeConfig(BaseModel):
    maze_width: int
    maze_height: int
    maze_entry: tuple[int, int]
    maze_exit: tuple[int, int]
    perfect: bool
    output_file: str
    maze_seed: int
    maze_algorithm_gen: MazeAlgorithmGen
    maze_algorithm_solv: MazeAlgorithmSolv


DEFAULT_ALGORITHM_GEN: Final[
    MazeAlgorithmGen
] = MazeAlgorithmGen.DFS_ALGORITHM
MAZE_GEN_ALGORITHMS: Final[tuple[str, ...]] = tuple(
    algorithm.value for algorithm in MazeAlgorithmGen
)
DEFAULT_ALGORITHM_SOLV: Final[
    MazeAlgorithmSolv
] = MazeAlgorithmSolv.A_STAR_ALGORITHM
MAZE_SOLV_ALGORITHMS: Final[tuple[str, ...]] = tuple(
    algorithm.value for algorithm in MazeAlgorithmSolv
)
