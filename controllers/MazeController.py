from __future__ import annotations
from pathlib import Path

from mazegen import MazeGenerator
from core import Maze as MazeModel, MazeError  # por si lo capturas fuera
from config import MazeConfig #volver a normal
from typing import Protocol, Any


class MazeActions(Protocol):
    def regenerate_maze(self) -> None:
        ...
    def write_maze(self) -> Path:
        ...
    def on_config_changed(self, **changes: Any) -> None:
        ...
    def get_model(self) -> MazeModel:
        ...
    def get_shortest_path(self) -> str:
        ...
    def get_warnings(self) -> str | None:
        ...


class MazeController:
    """App-level maze: config + theme + generator + output."""

    def __init__(self, maze_conf: MazeConfig) -> None:
        self._maze_config: MazeConfig = maze_conf
        self.regenerations = 0
        self._generate()
        self.write_maze()

    @staticmethod
    def get_logo(height: int, width: int) -> list[tuple[int, int]] | None:
        """Return the cells that draw the ``42`` logo, or ``None``.

        Devuelve ``None`` si el laberinto es demasiado pequeño
        (alto < 7 o ancho < 9). Ojo: el orden de argumentos es
        ``(height, width)``.
        """
        if height < 7 or width < 9:
            return None
        middlex, middley = width // 2, height // 2
        values: list[tuple[int, int]] = []
        logo_positions = [
            (-1, 0), (-2, 0), (-3, 0), (-3, -1), (-3, -2), (-1, 1), (-1, 2),
            (1, 0), (2, 0), (3, 0), (3, -1), (3, -2), (2, -2), (1, -2),
            (1, 1), (1, 2), (2, 2), (3, 2),
        ]
        for dx, dy in logo_positions:
            x = middlex + dx
            y = middley + dy
            if 0 <= x < width and 0 <= y < height:
                values.append((x, y))
        return values

    def _generate(self) -> None:
        generator = self._build_generator(self._current_seed())
        model = generator.generate()
        path = generator.solve()
        self._generator: MazeGenerator = generator
        self._model: MazeModel = model
        self._shortest_path: str = path

    def _build_generator(self, seed: int | None) -> MazeGenerator:
        cfg = self._maze_config
        return MazeGenerator(
            width=cfg.maze_width,
            height=cfg.maze_height,
            entry=cfg.maze_entry,
            exit=cfg.maze_exit,
            perfect=cfg.perfect,
            seed=seed,
            algorithm=cfg.maze_algorithm_gen,
        )
    #Aqui habria que meter el solver tmb pero si tuvieramos 2 diferentes, sino tira de BFS

    def get_warnings(self) -> str | None:
        return self._generator.last_warning

    def regenerate_maze(self) -> None:
        # nueva seed para que salga un laberinto distinto, igual tiene que devolver un string que es la solucion
        self.regenerations += 1
        try:
            self._generate()
        except (MazeError, ValueError):
            self.regenerations -= 1
            raise
        self.write_maze()

    def get_model(self) -> MazeModel: return self._model
    def get_shortest_path(self) -> str: return self._shortest_path


    def _current_seed(self) -> int | None:
        """Calcula la semilla de la siguiente generación."""
        if self._maze_config.maze_seed is None:
            return None
        return self._maze_config.maze_seed + self.regenerations

    def _to_hex_grid(self) -> list[str]:
        return ["".join(c.to_hex() for c in row) for row in self._model.grid]

    def _build_output(self) -> str:
        """Build the exact content of the output file.

        Formato: una fila hexadecimal por cada fila del laberinto, una
        línea vacía, la entrada, la salida y el camino más corto.
        """
        ex, ey = self._model.entry
        xx, xy = self._model.exit
        lines = [
            *self._to_hex_grid(), "", f"{ex},{ey}",
            f"{xx},{xy}", self._shortest_path
        ]
        return "\n".join(lines) + "\n"

    def write_maze(self) -> Path:
        path = Path(self._maze_config.output_file)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as f:
            f.write(self._build_output())
        return path

    def on_config_changed(self, **changes: Any) -> None:
        """Recieves any type of change and implements it into a dictionary,
        then searching for its values in _maze_config in order to change them,
        in error cases it raises a MazeError or ValueError
        """
        cfg = self._maze_config
        previous = {name: getattr(cfg, name) for name in changes}
        try:
            for name, value in changes.items():
                setattr(cfg, name, value)
            self._generate()
        except (MazeError, ValueError):
            for name, value in previous.items():
                setattr(cfg, name, value)
            raise
        self.write_maze()