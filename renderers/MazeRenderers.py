"""Renderers del laberinto: solo dibujan, no leen teclas ni deciden nada.

AppRenderer crea un renderer nuevo cada vez que cambia el laberinto, el tema
o la configuración, y llama a ``run`` tantas veces como haga falta. Cada
``run`` prepara la paleta (solo la primera vez) y dibuja un fotograma.
"""
from __future__ import annotations
import curses
from abc import ABC, abstractmethod
from core import Maze, Direction, STEP
from config import (
    ColorType, MAZE_THEMES,
    AppRendererEnum, MazeThemeEnum
)


class MazeRenderer(ABC):
    """Interfaz común de los renderers del laberinto."""

    @abstractmethod
    def __init__(
        self, maze_window: object,
        maze_to_render: Maze, maze_theme: str
    ) -> None:
        """"""
        pass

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
        self,
        maze_window: curses.window,
        maze_to_render: Maze,
        maze_theme: MazeThemeEnum,
        app_renderer: AppRendererEnum
    ) -> None:
        self._maze_window = maze_window
        self.maze: Maze = maze_to_render
        self._maze_theme_type: MazeThemeEnum = maze_theme
        self._app_renderer_type: AppRendererEnum = app_renderer
        self._color_pairs: dict[int, int] = {}# Número de color de la terminal -> número de par de curses.
        self._is_maze_renderer_ready: bool = False
        self._is_path_being_rendered: bool = False

    @property
    def is_path_being_rendered(self) -> bool:
        return self._is_path_being_rendered

    @is_path_being_rendered.setter
    def is_path_being_rendered(self, rendering_state: bool):
        self._is_path_being_rendered = rendering_state

    def _setup_colors(self) -> None:
        """Carga la paleta del tema.

        Se ejecuta en el primer ``run``, cuando curses ya está arrancado
        (``curses.wrapper`` hace ``start_color``).
        """
        self._palette = MAZE_THEMES[self._maze_theme_type].get_palette(
            self._app_renderer_type
        )
        self._color_pairs = {}
        self._is_maze_renderer_ready = True

    def _pair_for(self, cell: ColorType) -> int:
        """Devuelve el par de curses para un tipo de casilla.

        El par se registra con ``init_pair`` la primera vez que se pide un
        color; después se reutiliza.
        """
        color = self._palette.get(cell)
        if color not in self._color_pairs:
            self._color_pairs[color] = len(self._color_pairs) + 1
            curses.init_pair(self._color_pairs[color], color, color)
        return curses.color_pair(self._color_pairs[color])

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
        max_y, max_x = self._maze_window.getmaxyx()
        for i, row in enumerate(canvas[:max_y]):
            for j, cell in enumerate(row[:(max_x - 1) // 2]):
                self._maze_window.addstr(i, j * 2, "  ", self._pair_for(cell))

    def _draw_player(self, player: tuple[int, int]) -> None:
        """Dibuja el jugador como ``@@`` en vídeo inverso."""
        max_y, max_x = self._maze_window.getmaxyx()
        x, y = player
        row, col = 2 * y + 1, (2 * x + 1) * 2
        if row < max_y and col + 2 < max_x:
            self._maze_window.addstr(row, col, "@@", curses.A_REVERSE)

    def render_colour_type(
        self, colour_type: ColorType, new_colour: str | int
    ) -> None:
        """Render the desired colour theme type.
        Returns:
            - None when nothing is being rendered on the window.
        """
        if not self._is_maze_renderer_ready:
            return None
        for cell in (ColorType.WALL, ColorType.OUTER):
            original = self._palette.get(cell)
            if original in self._color_pairs:
                curses.init_pair(
                    fg=new_colour, bg=new_colour,
                    pair_number=self._color_pairs[original]
                )
        self._maze_window.noutrefresh()

    def render_maze(
        self, path: str | None = None,
        player: tuple[int, int] | None = None,
    ) -> None:
        """Carga la paleta (solo la primera vez) y dibuja un fotograma."""
        if not self._is_maze_renderer_ready:
            self._setup_colors()
        self._maze_window.erase()
        self._draw_canvas(self._build_canvas(path))
        if player is not None:
            self._draw_player(player)
        self._maze_window.noutrefresh()


class MazeMinilibxRenderer(MazeRenderer):
    """Pendiente de implementar."""

    def __init__(self, maze: Maze, theme: str) -> None:
        self.maze = maze
        self._maze_theme = theme

    def run(
        self, path: str | None = None,
        player: tuple[int, int] | None = None,
    ) -> None:
        raise NotImplementedError
