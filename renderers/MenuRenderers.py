from __future__ import annotations
from typing import (
    Any, Callable,
    TextIO, Protocol
)
import curses
from abc import ABC, abstractmethod
from controllers import MENU_OPTIONS


class MenuRenderer(ABC):

    @abstractmethod
    def initialize(self) -> None:
        pass

    @abstractmethod
    def close(self) -> None:
        pass

    @abstractmethod
    def render(self, state) -> None:
        pass

    @abstractmethod
    def get_choice(self) -> str:
        pass

    @abstractmethod
    def render_message(self, message: str) -> None:
        pass


# Esto se conecta con AppRenderer.
class _MenuRendererActions(Protocol):
    def exec_menu_choice(self, user_choice: int):
        ...


class MenuTerminalRenderer(MenuRenderer):
    def __init__(
        self, menu_window: curses.window,
        menu_render_actions: _MenuRendererActions
    ):
        self._selected_option = 0
        self._menu_window = menu_window
        self._menu_render_actions: _MenuRendererActions = menu_render_actions

    def render_claudia_para_menu(self):
        self.window.erase()
        self.window.box()
        self.window.addstr(0, 2, " MENU ")
        for i, option in enumerate(self.options):
            if i == self.selected:
                self.window.addstr(
                    2, 2 + i * 15,
                    f"> {option}",
                    curses.A_REVERSE
                )
            else:
                self.window.addstr(
                    2, 2 + i * 15,
                    f"  {option}"
                )
        self.window.noutrefresh()
    def render_claudia_para_maze(self):
        self.window.erase()
        self.window.box()
        self.window.addstr(0, 2, " MAZE ")
        # Aquí dibujarías tu laberinto
        self.window.addstr(2, 2, "###########")
        self.window.addstr(3, 2, "#S      # #")
        self.window.addstr(4, 2, "# ###    #")
        self.window.addstr(5, 2, "#     E  #")
        self.window.addstr(6, 2, "###########")
        self.window.noutrefresh()

    def run_menu_terminal(self) -> None:
        """Start the interactive terminal menu."""
        curses.wrapper(self._run_menu)

    def _run_menu(self, stdscr: curses.window) -> None:
        """Handle keyboard navigation and menu rendering."""
        curses.curs_set(0)
        stdscr.keypad(True)
        app_running: bool = True
        while app_running:
            stdscr.clear()
            height, width = stdscr.getmaxyx()
            title = "A-MAZE-ING"
            stdscr.addstr(1, max(0, (width - len(title)) // 2), title)
            for key, option in MENU_OPTIONS:
                y = 3 + key
                if y >= height - 2:
                    break
                x = 4
                text = f"  {option.label}"
                if key == self._selected_option:
                    text = f"> {option.label}"
                    stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(y, x, text[:max(0, width - x - 1)])
                if key == self._selected_option:
                    stdscr.attroff(curses.A_REVERSE)
            footer = "UP/DOWN: Navigate | ENTER: Select | ESC: Exit"
            stdscr.addstr(
                height - 1,
                0,
                footer[:max(0, width - 1)]
            )
            stdscr.refresh()
            key = stdscr.getch()
            if key == curses.KEY_UP:
                self._selected_option = (self._selected_option - 1) % len(MENU_OPTIONS)
            elif key == curses.KEY_DOWN:
                self._selected_option = (self._selected_option + 1) % len(MENU_OPTIONS)
            elif key in (curses.KEY_ENTER, 10, 13):
                # Temporarily leave curses before running normal input/print methods.
                curses.endwin()
                #MENU_OPTIONS[self._selected_option][1]()# reajustar, esto es incorrecto creo. HABRIA QUE LLAMAR EN EL PROTOCOL A LA FUNCION QUE RECIBE LA options.key ELEGIDA Y EJECUTAR SU FUNCION ASOCIADA
                stdscr.clear()
                #stdscr.refresh() - vibecoding
            elif key == 27:
                app_running = False

    def prompt(
        self, theme_name: str,
        algorithm: str, show_path: bool
    ) -> int | None:
        """Pide una opción válida.

        Returns:
            El número de opción elegido, o ``None`` si la entrada se
            ha cerrado inesperadamente.
        """
        while True:
            self.output_stream.write(
                self.render_menu(theme_name, algorithm, show_path) + "\n"
            )
            self.output_stream.write("> ")
            self.output_stream.flush()
            raw_line = self.input_stream.readline()
            if raw_line == "":
                self.output_stream.write("\n")
                return None
            text = raw_line.strip()
            try:
                choice = int(text)
            except ValueError:
                self._show_invalid_choice_message()
                continue
            if choice < 1 or choice > EXIT_PROGRAM_MENU_OPTION.key:
                self._show_invalid_choice_message()
                continue
            return choice

    def _show_invalid_choice_message(self) -> None:
        """Informa de una opción no válida sin terminar el programa."""
        self.output_stream.write(
            "Opción no válida. Introduce un número del 1 al "
            f"{EXIT_PROGRAM_MENU_OPTION.key}.\n"
        )


class MenuMinilibxRenderer(MenuRenderer):
    ...



"""Renderizador ASCII/ANSI portable para terminales."""

import os
import sys
from typing import Final

from mazegen import Direction, Maze, MazeError
from mazegen.solver import shortest_path

from ..themes import Theme, get_theme, paint

CELL_WIDTH: Final[int] = 3
PathCells = set[tuple[int, int]]

_STEP: Final[dict[str, tuple[int, int]]] = {
    "N": (0, -1),
    "E": (1, 0),
    "S": (0, 1),
    "W": (-1, 0),
}


def _colors_enabled() -> bool:
    """Indica si se pueden usar colores ANSI en la salida actual."""
    if "NO_COLOR" in os.environ:
        return False
    try:
        return bool(sys.stdout.isatty())
    except (AttributeError, OSError, ValueError):
        return False


def _path_cells(maze: Maze, path: str) -> PathCells:
    """Convierte una secuencia ``N/E/S/W`` en celdas visitadas."""
    x, y = maze.entry
    cells: PathCells = {(x, y)}
    for raw_step in path:
        step = raw_step.upper()
        delta = _STEP.get(step)
        if delta is None:
            raise MazeError(
                f"El camino contiene un movimiento no válido: "
                f"'{raw_step}'."
            )
        next_x = x + delta[0]
        next_y = y + delta[1]
        if not maze.is_inside(next_x, next_y):
            raise MazeError(
                "El camino sale del laberinto en la celda "
                f"({next_x},{next_y})."
            )
        x, y = next_x, next_y
        cells.add((x, y))
    return cells


class ConsoleRenderer:
    """Dibuja un laberinto con paredes, símbolos y colores ANSI.

    Args:
        use_color: Fuerza o desactiva el color. Si es ``None`` se
            detecta automáticamente a partir de ``NO_COLOR`` y de si
            la salida estándar es un TTY.
    """

    def __init__(self, use_color: bool | None = None) -> None:
        self.use_color = (
            _colors_enabled() if use_color is None else use_color
        )

    def render(
        self,
        maze: Maze,
        show_path: bool = False,
        theme_name: str = "midnight",
        path: str | None = None,
    ) -> str:
        """Devuelve el laberinto listo para imprimir.

        Args:
            maze: Laberinto que se quiere dibujar.
            show_path: Si debe superponerse el camino más corto.
            theme_name: Nombre del tema de colores.
            path: Camino opcional en formato ``N/E/S/W``. Si se omite
                y ``show_path`` es verdadero, se calcula con el solver.
        """
        theme = get_theme(theme_name)
        path_cells: PathCells = set()
        if show_path:
            if path is None:
                path = shortest_path(maze)
            path_cells = _path_cells(maze, path)

        lines: list[str] = [
            self._horizontal_line(maze, 0, Direction.NORTH, theme)
        ]
        for y in range(maze.height):
            lines.append(self._cells_line(maze, y, theme, path_cells))
            lines.append(
                self._horizontal_line(maze, y, Direction.SOUTH, theme)
            )
        return "\n".join(lines)

    def _horizontal_line(
        self,
        maze: Maze,
        y: int,
        direction: Direction,
        theme: Theme,
    ) -> str:
        """Dibuja una línea horizontal de muros."""
        parts: list[str] = [self._paint("+", theme.wall)]
        for x in range(maze.width):
            closed = maze.has_wall(x, y, direction)
            segment = "---" if closed else " " * CELL_WIDTH
            parts.append(self._paint(segment, theme.wall))
            parts.append(self._paint("+", theme.wall))
        return "".join(parts)

    def _cells_line(
        self,
        maze: Maze,
        y: int,
        theme: Theme,
        path_cells: PathCells,
    ) -> str:
        """Dibuja una fila de celdas con sus muros verticales."""
        parts: list[str] = []
        for x in range(maze.width):
            cell = maze.get_cell(x, y)
            west = "|" if cell.has_wall(Direction.WEST) else " "
            parts.append(self._paint(west, theme.wall))
            symbol, color = self._symbol(
                maze,
                x,
                y,
                theme,
                path_cells,
            )
            if color is None:
                parts.append(symbol)
            else:
                parts.append(self._paint(symbol, color))
            if x == maze.width - 1:
                east = "|" if cell.has_wall(Direction.EAST) else " "
                parts.append(self._paint(east, theme.wall))
        return "".join(parts)

    def _symbol(
        self,
        maze: Maze,
        x: int,
        y: int,
        theme: Theme,
        path_cells: PathCells,
    ) -> tuple[str, int | None]:
        """Devuelve el contenido de una celda y su color."""
        position = (x, y)
        if position == maze.entry:
            return " S ", theme.entry
        if position == maze.exit:
            return " E ", theme.exit
        if position in maze.pattern42_cells:
            return "###", theme.pattern
        if position in path_cells:
            return " * ", theme.path
        return " " * CELL_WIDTH, None

    def _paint(self, text: str, color: int) -> str:
        """Aplica color ANSI si está habilitado."""
        return paint(text, color, self.use_color)
