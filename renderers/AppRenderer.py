"""
4. Los dos renderers
Aquí es donde está la parte interesante.
Opción A: terminal con curses
Es la opción que elegiría si quieres algo funcional, elegante y relativamente sencillo de mantener.

Puedes conseguir:
- Navegación con flechas.
- Selección con Enter.
- Salir con Escape.
- Colores.
- Opciones resaltadas.
- Panel de información del laberinto.
- Mensajes de estado.
- Submenús.
- Indicadores de selección.
- Una interfaz que se actualice sin limpiar toda la terminal constantemente.
Por ejemplo, podrías tener:
╔══════════════════════════════════════════════╗
║                 A-MAZE-ING                   ║
╠══════════════════════════════════════════════╣
║                                              ║
║  MAZE INFORMATION                            ║
║  Size: 20 x 15                               ║
║  Algorithm: Recursive Backtracker            ║
║  Theme: Neon                                 ║
║  Shortest Path: Visible                      ║
║                                              ║
╠══════════════════════════════════════════════╣
║                                              ║
║  > Generate New Maze                         ║
║    Display Maze                              ║
║    Select Maze Theme                         ║
║    Change Wall Colours                       ║
║    Set Entry Point                           ║
║    Set Exit Point                            ║
║    Configure 42 Pattern                      ║
║    Show Shortest Path                         ║
║    Hide Shortest Path                         ║
║    Exit                                      ║
║                                              ║
╠══════════════════════════════════════════════╣
║  ↑ ↓ Navigate       ENTER Select             ║
╚══════════════════════════════════════════════╝

Lo interesante es que puedes utilizar curses para dibujar tanto el menú como el propio laberinto en la terminal.

Una advertencia sobre tu implementación actual: no mezclaría curses.wrapper() con print() e input() dentro de las acciones. Tu código actual sale temporalmente de curses con curses.endwin(), pero no restaura correctamente la interfaz para continuar el ciclo.

Lo correcto sería que los mensajes, submenús y entradas también se gestionasen mediante el renderer de curses.
Opción B: MiniLibX
Esta es la opción que elegiría si buscas una experiencia visual realmente potente.

Y aquí tengo una propuesta: no haría una ventana para el laberinto y otra para el menú.

Haría una única ventana de MiniLibX con dos zonas:
A-MAZE-ING
(RUNNING)

MAZE VISUALIZATION · 20 × 15

ALGORITHM

Backtracker

PATH

Visible
MAZE CONTROLS

› Generate New Maze

Display Maze

Select Maze Theme

Change Wall Colours

Set Entry Point

Set Exit Point

Configure 42 Pattern

Show Shortest Path

Hide Shortest Path

Exit Program
↑ ↓ NAVIGATE     ENTER SELECT     ESC EXIT



Concepto visual de una ventana única con el laberinto y el menú integrados. Es una referencia de diseño, no una captura real de MiniLibX.

La ventana tendría:
- Zona izquierda: laberinto.
- Zona derecha: menú.
- Parte inferior: información y mensajes.
- Selector visual que se desplaza por las opciones.
- Animaciones opcionales al regenerar el laberinto.
En MLX, la navegación se realizaría mediante callbacks de teclado y eventos de ventana.

Por ejemplo:
def on_key_press(keycode, param):    if keycode == KEY_UP:        menu.move_up()    elif keycode == KEY_DOWN:        menu.move_down()    elif keycode == KEY_ENTER:        menu.select_current_option()    elif keycode == KEY_ESC:        menu.exit_program()    return 0


Es código ilustrativo: los nombres y firmas exactos dependerán de los bindings de MiniLibX que estés utilizando.

La diferencia fundamental con curses es que MLX funciona mediante un bucle de eventos. No debes bloquearlo con un input() esperando que el usuario introduzca información.
"""
from __future__ import annotations
import curses
from typing import (
    Any, Callable,
    TextIO, Protocol
)
from themes import MazeTheme, MAZE_THEMES
from config import (
    AppRendererEnum, RendererConfig, ThemeConfig
)
from . import (
    MenuRenderer, MenuTerminalRenderer, MenuMinilibxRenderer,
    MazeRenderer, MazeTerminalRenderer, MazeMinilibxRenderer,
)

# Esto se conecta con AppController.
class _AppRendererActions(Protocol):
    def exec_menu_choice_handler(self, user_choice: int):
        ...


class AppRenderer:
    """Renderer of the Applicacion."""
    def __init__(
        self, render_config: RendererConfig,
        theme_config: ThemeConfig,
        app_render_actions: _AppRendererActions,
    ) -> None:
        self._theme_config: ThemeConfig = theme_config
        self._render_config: RendererConfig = render_config
        self._renderer_actions: _AppRendererActions = app_render_actions
        self.create_app_windows()
        self.set_app_renderer_data()
        #self.logs = LogsRenderer(self.logs_window)

    # FUNCIONES RELATIVAS AL APP-RENDERER -> INIT
    def create_app_windows(self) -> None:
        self.maze_window = curses.newwin(
            nlines=self.maze_height,
            ncols=self.width
        )
        self.menu_window = curses.newwin(
            nlines=self.menu_height,
            ncols=self.width,
            begin_y=self.maze_height,
            begin_x=0
        )
        self.logs_window = curses.newwin(
            self.logs_height, self.width,
            self.maze_height + self.menu_height, 0
        )

    def set_app_renderer_data(self) -> None:
        if self._render_config.app_renderer is AppRendererEnum.TERMINAL:
            self._menu_renderer: MenuRenderer = MenuTerminalRenderer(
                self.menu_window, menu_render_actions=self
            )
            self._maze_renderer: MazeRenderer = MazeTerminalRenderer(
                self.maze_window, maze_render_actions=self
            )
        if self._render_config.app_renderer is AppRendererEnum.MINILIBX:
            self._menu_renderer: MenuRenderer = MenuMinilibxRenderer()
            self._maze_renderer: MazeRenderer = MazeMinilibxRenderer()
        self._maze_theme: MazeTheme = MAZE_THEMES.get(
            self._theme_config.maze_theme
        )

    # FUNCIONES RELATIVAS AL APP-RENDERER -> CONFIG
    def on_config_changed(
        self, new_theme_config: ThemeConfig,
        new_render_config: RendererConfig
    ) -> None:
        self._theme_config = new_theme_config
        self._render_config = new_render_config
        self.set_app_renderer_data()
        # revisar que hacer despues, ya que el maze y menu renderer tendran que ser notificados del cambio tambien(creo).

    def exec_menu_choice(self, user_choice: int) -> None:
        self._renderer_actions.exec_menu_choice_handler(user_choice)



    # FUNCIONES RELATIVAS AL APP-RENDERER -> GLOBAL-RENDERING
    def render_app(self) -> None:
        """Renderiza la aplicacion."""
        print("Rendering the application ...")
        self.render_maze()
        self.render_menu()

    def render_message(self, message_to_render: str) -> None:
        """Renderiza un mensaje en la interfaz.
        SE NECESITA SABER QUE RENDERER USA LA APLICACION(definido en render_config) -> ESTO SE HACE COMPRUEBA A LA HORA DE INICIALIZAR ESTA CLASE"""
        self._menu_renderer.render_message(message_to_render)
    def read_text(self) -> None:
        pass#INCORRECTO. AQUI INTERVIENE EL MENU, YA QUE LO QUE ESCRIBIMOS SON LOS TEXTOS RELACIONADOS CON LAS OPCIONES ELEGIDAS DEL PROPIO MENU UNICAMENTE.



    # FUNCIONES RELATIVAS AL MENU-RENDERER -> RENDERING
    def render_menu(self):
        self._menu_renderer.render_menu()

    # FUNCIONES RELATIVAS AL MAZE-RENDERER -> RENDERING
    def render_maze(self):
        self._maze_renderer.render_maze()