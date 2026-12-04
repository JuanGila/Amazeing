from te import MAZE_THEMES, MazeRendererEnum, ColorType


def pixel(color: int) -> str:
    """Un 'píxel': dos espacios con fondo de color y reset al final."""
    return f"\x1b[48;5;{color}m  \x1b[0m"


def ejercicio_1() -> None:
    print("Colores básicos (0 a 15):")
    print("".join(pixel(i) for i in range(16)))
    print()
    print("201 y 46 juntos:")
    print(pixel(201) + pixel(46))
    print()


def ejercicio_2(theme_name: str) -> None:
    palette = MAZE_THEMES[theme_name].get_palette(MazeRendererEnum.TERMINAL)
    print(f"Tema: {theme_name}")
    for color_type in ColorType:
        color = palette.get(color_type)
        print(f"  {color_type.value:<11} {color:>3} {pixel(color)}")
    print()


def ejercicio_3(maze: list[list[ColorType]], w: int, h: int, theme_name: str):
    palette = MAZE_THEMES[theme_name].get_palette(MazeRendererEnum.TERMINAL)
    for i in range(h):
        for j in range(w):
            print(pixel(palette.get(maze[i][j])), end="")
        print()


if __name__ == "__main__":
    ejercicio_1()
    ejercicio_2("midnight")
    ejercicio_2("ocean")
    h = 5
    w = 7
    maze = [[ColorType.FLOOR] * w for _ in range(h)]
    for i in range(h):
        maze[i][0] = ColorType.WALL
    for j in range(w):
        maze[0][j] = ColorType.WALL
    for i in range(h):
        maze[i][w - 1] = ColorType.WALL
    for j in range(w):
        maze[h - 1][j] = ColorType.WALL
    ejercicio_3(maze, w, h, "ocean")
