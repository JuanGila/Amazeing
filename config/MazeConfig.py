from enum import StrEnum
from typing import Final
from pydantic import BaseModel


class MazeAlgorithmGen(StrEnum):
    DFS = "dfs"
    HUNT_AND_KILL = "hunt_and_kill"
    # RECURSIVE_BACKTRACKER = "recursive_backtracker"


class MazeAlgorithmSolv(StrEnum):
    BFS = "bfs"
    A_STAR = "a_star"
    # RECURSIVE_BACKTRACKER = "recursive_backtracker"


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


DEFAULT_GEN_ALGORITHM: Final[
    MazeAlgorithmGen
] = MazeAlgorithmGen.DFS
MAZE_GEN_ALGORITHMS: Final[tuple[str, ...]] = tuple(
    algorithm.value for algorithm in MazeAlgorithmGen
)
DEFAULT_SOLV_ALGORITHM: Final[
    MazeAlgorithmSolv
] = MazeAlgorithmSolv.A_STAR
MAZE_SOLV_ALGORITHMS: Final[tuple[str, ...]] = tuple(
    algorithm.value for algorithm in MazeAlgorithmSolv
)
