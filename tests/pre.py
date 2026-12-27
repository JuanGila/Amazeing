import curses
import os
import sys
from typing import TextIO

from models import Maze, Direction
from controllers.MazeController import MazeController
from config import AppConfig
from xe import MazeTerminalRenderer


def app(screen: "curses.window", maze: Maze, path: str,
        theme_name: str) -> None:
    curses.curs_set(0)
    curses.start_color()
    moves = {
        curses.KEY_UP: (Direction.NORTH, 0, -1),
        curses.KEY_DOWN: (Direction.SOUTH, 0, 1),
        curses.KEY_LEFT: (Direction.WEST, -1, 0),
        curses.KEY_RIGHT: (Direction.EAST, 1, 0),
    }
    renderer = MazeTerminalRenderer(screen, maze, theme_name)
    player = maze.entry
    show_path = False
    help_row = 2 * maze.height + 1

    while True:
        renderer.run(path if show_path else None, player)

        max_y, max_x = screen.getmaxyx()
        if help_row < max_y:
            text = "Flechas: mover | P: camino | Q: salir"
            if player == maze.exit:
                text = "¡Has llegado! Q: salir"
            screen.addstr(help_row, 0, text[:max_x - 1])
            screen.refresh()

        key = screen.getch()
        if key in (ord("q"), ord("Q")):
            break
        if key in (ord("p"), ord("P")):
            show_path = not show_path
        elif key in moves:
            direction, dx, dy = moves[key]
            x, y = player
            nx, ny = x + dx, y + dy
            if maze.is_inside(nx, ny) and not maze.has_wall(x, y, direction):
                player = (nx, ny)


def render(maze: Maze, path: str, theme_name: str,
           input_stream: TextIO = sys.stdin,
           output_stream: TextIO = sys.stdout) -> None:
    output_stream.flush()
    saved_in, saved_out = os.dup(0), os.dup(1)
    try:
        os.dup2(input_stream.fileno(), 0)
        os.dup2(output_stream.fileno(), 1)
        curses.wrapper(app, maze, path, theme_name)
    finally:
        os.dup2(saved_in, 0)
        os.dup2(saved_out, 1)
        os.close(saved_in)
        os.close(saved_out)


if __name__ == "__main__":
    app_config = AppConfig.from_file("config/config.txt")
    config = app_config.get_maze_config()
    m = MazeController(config)
    render(m.get_model(), m.get_shortest_path(), "obsidian")