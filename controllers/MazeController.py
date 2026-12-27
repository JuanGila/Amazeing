from __future__ import annotations
from pathlib import Path
from random import Random
from errors import MazeError
from config import MazeConfig
from models import Maze as MazeModel
from generator import MazeGenerator


class MazeController:
    """App-level maze: config + theme + generator + output."""

    def __init__(self, maze_config: MazeConfig) -> None:
        self._maze_config: MazeConfig = maze_config
        self._current_alg_seed: int = self._maze_config.alg_seed
        self._maze_regenerations = 0
        self.generate_maze()

    @property
    def maze_model(self) -> MazeModel:
        """Used for maze rendering(MazeRenderer)

        Returns:
            The created maze to render with MazeRenderer
        """
        return self._maze_model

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
            seed=self._current_alg_seed,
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
            seed=self._current_alg_seed,
            algorithm=config.maze_algorithm_solv,
        )
    # FIN BLOQUE A MEJORAR #

    def on_config_changed(self, maze_config: MazeConfig) -> None:
        #SUJETO A REVISION. ES LA ULTIMA FUNCION QUE HAY QUE REVISAR DEL CILO on_config_changed() INICIADO EN AppController
        previous = (self._maze_config, self._maze_regenerations)
        self._maze_config = maze_config
        self._maze_regenerations = 0
        try:
            self._create_maze_generation_data()
        except (MazeError, ValueError):
            self._maze_config, self._maze_regenerations = previous
            raise
        self._write_maze()
    def _current_seed(self) -> int:#REVISAR SU USO, HABLAR CON PABLO.
        """Calcula la semilla de la siguiente generación."""
        if self.regenerations == 0:
            return self._maze_config.alg_seed
        new_seed = self._maze_config.alg_seed
        while new_seed == self._maze_config.alg_seed:
            new_seed = Random.randint(1, 99)
        self._maze_config.alg_seed = new_seed
        return new_seed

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

        Formato: una fila hexadecimal por cada fila del laberinto, una
        línea vacía, la entrada, la salida y el camino más corto.
        """
        xx, xy = self._maze_model.exit
        ex, ey = self._maze_model.entry
        lines = [
            *self._maze_model.to_hex_grid(), "",
            f"{ex},{ey}", f"{xx},{xy}",
            self._shortest_path
        ]
        return "\n".join(lines) + "\n"

    def generate_maze(self) -> None:
        # nueva seed para que salga un laberinto distinto, igual tiene que devolver un string que es la solucion
        self._current_alg_seed = Random.randint(1, 99)
        self._maze_regenerations += 1
        try:
            self._create_maze_generation_data()
        except (MazeError, ValueError):
            self._maze_regenerations -= 1
            raise
        self._write_maze()


    def get_warnings(self) -> str | None:
            return self._maze_generator.last_warning

    def get_shortest_path(self) -> str: return self._shortest_path