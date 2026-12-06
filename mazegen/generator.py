"""Public maze generator façade."""

from __future__ import annotations

import random

from .algorithms import AlgorithmFactory, SUPPORTED_ALGORITHMS, BFS
from core import Maze, MazeError
from .pattern42 import Pattern42Placer


class MazeGenerator:
    """Generate perfect mazes and playable Pac-Man style boards."""

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        perfect: bool = False,
        seed: int | None = None,
        algorithm: str = "dfs",
        pattern42: bool = True,
    ) -> None:
        #No creo que haga falta un pydantic y a chuparla
        self._validate_arguments(
            width,
            height,
            entry,
            exit,
            seed,
            algorithm,
        )
        self.width: int = width
        self.height: int = height
        self.entry: tuple[int, int] = entry
        self.exit: tuple[int, int] = exit
        self.perfect: bool = perfect
        self.algorithm: str = algorithm
        self.pattern42_present: bool = False
        self.last_warning: str | None = None
        self._pattern42_enabled: bool = pattern42
        self._seed: int = (
            random.SystemRandom().randint(0, 2**32 - 1)
            if seed is None
            else seed
        )
        self._maze: Maze | None = None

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

    @property
    def seed(self) -> int:
        """Return the effective seed used by this generator."""
        return self._seed

    def generate(self) -> Maze:
        """Generate a maze and return it."""
        placement = Pattern42Placer.place(
            self.width,
            self.height,
            self.entry,
            self.exit,
            self._pattern42_enabled,
        )
        #No le veo mucho uso warings solo tendra algo si se omite 
        #el patron por falta de espacio pero no se usa mas
        warnings: list[str] = []
        if placement.warning is not None:
            warnings.append(placement.warning)
        if self.entry in placement.cells:
            raise MazeError(
                "La entrada no puede formar parte del patrón 42."
            )
        if self.exit in placement.cells:
            raise MazeError(
                "La salida no puede formar parte del patrón 42."
            )

        maze = Maze(
            self.width,
            self.height,
            self.entry,
            self.exit,
            placement.cells,
        )
        #ns si hay q iniciarla o simplemente pasar self._seed
        rng = random.Random(self._seed)
        algo = AlgorithmFactory.get_algorithm(maze, self.algorithm, rng, self.entry)
        algo.generate()
        if not self.perfect:
            if not algo.braid():
                warnings.append(
                    "No se pudieron crear dos rutas independientes entre "
                    "la entrada y la salida."
                )
        #ns si se usa siquiera
        maze.reset_visited()
        #inutil?
        #self._validate_maze(maze)

        self._maze = maze
        #ns q cojones es lo de placement.present
        self.pattern42_present = placement.present
        #nns si es buena la vdd
        self.last_warning = " | ".join(warnings) if warnings else None
        #Imprimir aqui o mas arriba
        return maze

    def get_maze(self) -> Maze:
        """Return the generated maze."""
        if self._maze is None:
            raise MazeError(
                "No maze created yet."
            )
        return self._maze

    def solve(self) -> str:
        """Return the shortest path from entry to exit."""
        if self._maze is None:
            raise MazeError(
                "No maze created yet."
            )
        #probar si se podria hacer base algorithm y usar el .solve y ya
        # aunq si metemos el A* siq rentaria tener una clase de resolutores.
        solver = BFS(self._maze, random.Random(self._seed), start=self.entry, finish=self.exit)
        return (solver.solve())


"""
    #esta entera creo q se puede ir
    def _validate_maze(self, maze: Maze) -> None:
        #imposibe que salte
        if not maze.is_fully_connected():
            raise MazeError(
                "La generación produjo celdas no conectadas fuera del "
                "patrón 42."
            )
        #ya se protege creo
        if maze.has_open_3x3():
            raise MazeError(
                "La generación produjo una zona abierta de 3x3."
            )
        #imposible tambien
        for position in maze.pattern42_cells:
            if not maze.get_cell(*position).is_fully_closed():
                raise MazeError(
                    "El patrón 42 contiene una celda que no está "
                    "totalmente cerrada."
                )
        if self.perfect and maze.count_loops() != 0:
            raise MazeError(
                "El laberinto perfecto contiene ciclos no permitidos."
            )
"""