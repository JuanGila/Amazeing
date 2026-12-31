from __future__ import annotations
from pathlib import Path
from random import Random
from errors import MazeError
from config import MazeConfig
from solver import MazeSolver
from generator import MazeGenerator
from models import Maze as MazeModel


class MazeController:
    """App-level maze: config + theme + generator + output."""

    def __init__(self, maze_config: MazeConfig) -> None:
        self._maze_config: MazeConfig = maze_config
        self._rng = Random(42)
        self.generate_maze()

    # INICIO BLOQUE A MEJORAR #
    def _create_maze_generation_data(self) -> None:
        self._maze_generator: MazeGenerator = self._build_maze_generator()
        self._maze_model: MazeModel = self._maze_generator.generate()
        self._shortest_path: str = self._maze_generator.solve()

    def _build_maze_generator(self) -> MazeGenerator:
        return MazeGenerator(
            width=self._maze_config.maze_width,
            height=self._maze_config.maze_height,
            entry=self._maze_config.maze_entry,
            exit=self._maze_config.maze_exit,
            perfect=self._maze_config.perfect,
            seed=self._next_seed(),
            algorithm=self._maze_config.maze_algorithm_gen,
        )

    def _build_maze_solver(self) -> MazeSolver:
        raise NotImplementedError
        config = self._maze_config
        return MazeSolver(
            width=self._maze_config.maze_width,
            height=self._maze_config.maze_height,
            entry=self._maze_config.maze_entry,
            exit=self._maze_config.maze_exit,
            perfect=self._maze_config.perfect,
            seed=self._next_seed(),
            algorithm=config.maze_algorithm_solv,
        )
    # FIN BLOQUE A MEJORAR #

    @property
    def maze_model(self) -> MazeModel:
        """Used for maze rendering(MazeRenderer)

        Returns:
            The created maze to render with MazeRenderer
        """
        return self._maze_model

    def on_config_change(self, maze_config: MazeConfig) -> None:
        """Update the maze-config related with this controller."""
        self._maze_config = maze_config
        self.generate_maze()

    def _next_seed(self) -> int:
        return self._rng.randint(1, 99)

    def _write_maze(self) -> Path:
        """Write the maze to disk and return the final path.
        Crea el directorio padre si no existe y usa ``\\n`` como fin de
        línea en todas las plataformas.

        Returns:
            Ruta del fichero escrito (``output_file`` de la config).
        Raises:
            OSError: Si no se puede crear o escribir el fichero.
        """
        path = Path(self._maze_config.output_file)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as f:
            f.write(self._build_output())
        return path

    def _build_output(self) -> str:
        """Build the exact content of the output file.

        Format:
            - One hexadecimal line per maze-grid line
            - One blank line
            - The entry point coordinates
            - The exit point coordinates
            - The shortest path
        """
        entry_point_x, entry_point_y = self._maze_model.entry_point
        exit_point_x, exit_point_y = self._maze_model.exit_point
        lines = [
            *self._maze_model.to_hex_grid(), "",
            f"{entry_point_x},{entry_point_y}",
            f"{exit_point_x},{exit_point_y}",
            self._shortest_path
        ]
        return "\n".join(lines) + "\n"

    def generate_maze(self) -> None:
        try:
            self._create_maze_generation_data()
            self._write_maze()
        except (MazeError, ValueError) as error:
            raise MazeError(f"Error during maze generation: {error}")

    def get_warnings(self) -> str | None:
        return self._maze_generator.last_warning

    @property
    def shortest_path(self) -> str:
        return self._shortest_path
