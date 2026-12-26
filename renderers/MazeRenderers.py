"""Renderers del laberinto: solo dibujan, no leen teclas ni deciden nada.

AppRenderer crea un renderer nuevo cada vez que cambia el laberinto, el tema
o la configuración, y llama a ``run`` tantas veces como haga falta. Cada
``run`` prepara la paleta (solo la primera vez) y dibuja un fotograma.
"""
from __future__ import annotations
import curses
from abc import ABC, abstractmethod
from core import Maze, Direction, STEP
from config import AppRendererEnum, ColorType, MAZE_THEMES


class MazeRenderer(ABC):
    """Interfaz común de los renderers del laberinto."""

    @abstractmethod
    def render_maze(
        self, path: str | None = None,
        player: tuple[int, int] | None = None,
    ) -> None:
        """Prepara lo necesario (la primera vez) y dibuja un fotograma.

        Args:
            path: Camino más corto en formato N/E/S/W. Si es ``None`` no
                se pinta el camino.
            player: Posición ``(x, y)`` del jugador. Si es ``None`` no se
                dibuja.
        """


class MazeTerminalRenderer(MazeRenderer):
    """Dibuja el laberinto en la terminal con curses."""

    def __init__(
        self, screen: curses.window, maze: Maze, theme: str
    ) -> None:
        self.maze = maze
        self.theme = theme
        self.screen = screen
        self._ready: bool = False
        self.is_path_being_rendered: bool = False
        # Paleta del tema para terminal (se consulta con ``.get``).
        self._palette = None
        # Número de color de la terminal -> número de par de curses.
        self._pairs: dict[int, int] = {}

    @property
    def is_path_being_rendered(self) -> bool:
        return self.is_path_being_rendered

    @is_path_being_rendered.setter
    def is_path_being_rendered(self, value: bool):
        self.is_path_being_rendered = value

    def render_maze(
        self, path: str | None = None,
        player: tuple[int, int] | None = None,
    ) -> None:
        """Carga la paleta (solo la primera vez) y dibuja un fotograma."""
        if not self._ready:
            self._setup_colors()
        self.screen.erase()
        self._draw_canvas(self._build_canvas(path))
        if player is not None:
            self._draw_player(player)
        self.screen.noutrefresh()

    # -- Colores -------------------------------------------------------------
    def _setup_colors(self) -> None:
        """Carga la paleta del tema.

        Se ejecuta en el primer ``run``, cuando curses ya está arrancado
        (``curses.wrapper`` hace ``start_color``).
        """
        self._palette = MAZE_THEMES[self.theme].get_palette(
            AppRendererEnum.TERMINAL
        )
        self._pairs = {}
        self._ready = True

    def _pair_for(self, cell: ColorType) -> int:
        """Devuelve el par de curses para un tipo de casilla.

        El par se registra con ``init_pair`` la primera vez que se pide un
        color; después se reutiliza.
        """
        color = self._palette.get(cell)
        if color not in self._pairs:
            self._pairs[color] = len(self._pairs) + 1
            curses.init_pair(self._pairs[color], color, color)
        return curses.color_pair(self._pairs[color])

    # -- Construcción del lienzo ---------------------------------------------
    def _paint_path(self, canvas: list[list[ColorType]], path: str) -> None:
        """Pinta el camino más corto sobre el lienzo."""
        x, y = self.maze.entry
        for letter in path:
            dx, dy = STEP[letter]
            canvas[2 * y + 1 + dy][2 * x + 1 + dx] = ColorType.PATH
            x, y = x + dx, y + dy
            if (x, y) not in (self.maze.entry, self.maze.exit):
                canvas[2 * y + 1][2 * x + 1] = ColorType.PATH

    def _build_canvas(self, path: str | None) -> list[list[ColorType]]:
        """Convierte el laberinto en una matriz de colores."""
        maze = self.maze
        cols = 2 * maze.width + 1
        rows = 2 * maze.height + 1
        canvas = [[ColorType.WALL] * cols for _ in range(rows)]
        for y in range(maze.height):
            for x in range(maze.width):
                cr, cc = 2 * y + 1, 2 * x + 1  # fila y columna en el lienzo
                if (x, y) in maze.pattern42_cells:
                    canvas[cr][cc] = ColorType.SEED
                elif (x, y) == maze.entry:
                    canvas[cr][cc] = ColorType.START
                elif (x, y) == maze.exit:
                    canvas[cr][cc] = ColorType.END
                else:
                    canvas[cr][cc] = ColorType.FLOOR
                if not maze.has_wall(x, y, Direction.NORTH):
                    canvas[cr - 1][cc] = ColorType.FLOOR
                if not maze.has_wall(x, y, Direction.SOUTH):
                    canvas[cr + 1][cc] = ColorType.FLOOR
                if not maze.has_wall(x, y, Direction.EAST):
                    canvas[cr][cc + 1] = ColorType.FLOOR
                if not maze.has_wall(x, y, Direction.WEST):
                    canvas[cr][cc - 1] = ColorType.FLOOR
        # Marco exterior: primera/última fila y primera/última columna.
        for col in range(cols):
            canvas[0][col] = ColorType.OUTER
            canvas[rows - 1][col] = ColorType.OUTER
        for row in range(rows):
            canvas[row][0] = ColorType.OUTER
            canvas[row][cols - 1] = ColorType.OUTER
        if path is not None:
            self._paint_path(canvas, path)
        return canvas

    # -- Dibujo en pantalla --------------------------------------------------
    def _draw_canvas(self, canvas: list[list[ColorType]]) -> None:
        """Dibuja cada casilla como dos espacios con color de fondo."""
        max_y, max_x = self.screen.getmaxyx()
        for i, row in enumerate(canvas[:max_y]):
            for j, cell in enumerate(row[:(max_x - 1) // 2]):
                self.screen.addstr(i, j * 2, "  ", self._pair_for(cell))

    def _draw_player(self, player: tuple[int, int]) -> None:
        """Dibuja el jugador como ``@@`` en vídeo inverso."""
        max_y, max_x = self.screen.getmaxyx()
        x, y = player
        row, col = 2 * y + 1, (2 * x + 1) * 2
        if row < max_y and col + 2 < max_x:
            self.screen.addstr(row, col, "@@", curses.A_REVERSE)

    def render_colour_type(self, colour: int) -> None:
        """Render the desired colour theme type.
        Returns:
            - None when nothing is being rendered.
        """
        if not self._ready:
            return None
        for cell in (ColorType.WALL, ColorType.OUTER):
            original = self._palette.get(cell)
            if original in self._pairs:
                curses.init_pair(self._pairs[original], colour, colour)
        self.screen.noutrefresh()


class MazeMinilibxRenderer(MazeRenderer):
    """Pendiente de implementar."""

    def __init__(self, maze: Maze, theme: str) -> None:
        self.maze = maze
        self.theme = theme

    def run(
        self, path: str | None = None,
        player: tuple[int, int] | None = None,
    ) -> None:
        raise NotImplementedError
