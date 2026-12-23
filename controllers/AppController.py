from __future__ import annotations
import curses
from typing import Iterable
from themes import MAZE_THEMES
from errors import ConfigError
from config import (
    MAZE_GEN_ALGORITHMS as GEN_ALGORITHMS,
    MAZE_SOLV_ALGORITHMS as SOLV_ALGORITHMS,
    AppConfig, AppRendererEnum, MazeThemeEnum,
    MazeAlgorithmGen, MazeAlgorithmSolv, APP_RENDERERS,
)
from . import MenuController, MazeController, MENU_OPTIONS
from renderers import AppRenderer, AppTerminalRenderer, AppMinilibxRenderer


class AppController:
    def __init__(self, app_config: AppConfig):
        self._app_config: AppConfig = app_config
        self._menu_controller: MenuController = MenuController(self)
        self._maze_controller: MazeController = MazeController(
            self._app_config.get_maze_config()
        )
        self._set_app_renderers()

    def _set_app_renderers(self) -> None:
        if self._app_config.app_renderer is AppRendererEnum.TERMINAL:
            self._app_renderer: AppRenderer = AppTerminalRenderer(
                self._app_config.get_renderer_config(),
                self._app_config.get_theme_config(),
                render_actions=self
            )
        elif self._app_config.app_renderer is AppRendererEnum.MINILIBX:
            self._app_renderer: AppRenderer = AppMinilibxRenderer(
                self._app_config.get_renderer_config(),
                self._app_config.get_theme_config(),
                render_actions=self
            )
        else:
            raise ConfigError(
                "The given renderer on app-config is not implemented ..."
            )

    def _notify_app_config_change(self) -> None:
        self._notify_app_maze_config_change()
        self._notify_app_renderer_config_change()

    def _notify_app_maze_config_change(self) -> None:
        self._maze_controller.on_config_changed(
            self._app_config.get_maze_config()
        )

    def _notify_app_renderer_config_change(self) -> None:
        self._app_renderer.on_config_changed(
            self._app_config.get_theme_config(),
            self._app_config.get_renderer_config()
        )

    def exec_menu_choice_handler(self, user_choice: int) -> None:
        self._menu_controller.handle_choice(MENU_OPTIONS[user_choice])

    def run_app(self) -> None:
        """Run the aplication."""
        # 1 -> Generas la solucion del maze
        # self._maze_controller.generate_maze_solution()
        # 2 -> Renderizas el maze y despues el menu
        self._select_app_renderer()
        # 3 -> ¿ Se cierran aqui los recursos ?

    def _select_app_renderer(self) -> None:
        if self._app_config.app_renderer is AppRendererEnum.TERMINAL:
            curses.wrapper(self._app_renderer.render_app)
        if self._app_config.app_renderer is AppRendererEnum.MINILIBX:
            # minilibx.wrapper(self._app_renderer.render_app)
            pass

    def display_maze(self) -> None:
        # MazeRenderer
        self._app_renderer.render_message("Displaying the maze...")
        # self._maze_renderer.render_maze(self.maze)

    def regenerate_maze(self) -> None:
        # MazeController
        self._app_renderer.render_message("Regenerating a new maze ...")
        # SE UTILIZARA CUANDO SE CAMBIE UN THEME POR EJEMPLO Y HAYA QUE MOSTRAR EL MAZE CON EL NUEVO THEME
        # self._maze_controller.generate_maze_solution()

    def select_maze_wall_colour(self) -> None:
        # MazeController
        self._app_renderer.render_message("Selecting maze wall color ...")
        # SE ORDENA RECOMPONER/RENDERIZAR DE NUEVO EL MAZE, YA QUE SE HA CAMBIADO PARTE DE SU COLOR/THEME
        self._notify_app_config_change()

    def select_maze_seed_colour(self) -> None:
        # MazeController
        self._app_renderer.render_message("Displaying 42 pattern colour...")
        # Implement the logic to display the 42 pattern colour

    def _enumerate_options(self, items: Iterable[str]) -> None:
        """Enumerate and render the available items/options."""
        for index, item in enumerate(items):
            self._app_renderer.render_message(f"{index}: {item}")

    def _check_option(self, choice: str, options: Iterable[str]) -> bool:
        """Check if the user's choice is a valid option."""
        return choice.isdigit() and 0 <= int(choice) < len(options)

    def select_app_theme(self) -> None:
        """ OK-VALIDAR """
        user_choice: str | None = ""
        selected_valid_theme: bool = False
        selected_theme: str = self._app_config.maze_theme
        maze_themes: list[MazeThemeEnum] = MAZE_THEMES.keys()
        self._app_renderer.render_message("Selecting the theme ...")
        self._app_renderer.render_message(
            f"Selected theme: {selected_theme}"
        )
        while not selected_valid_theme:
            self._app_renderer.render_message("Available Maze Themes:")
            self._enumerate_options(maze_themes)
            user_choice = self._app_renderer.prompt_user("Select a theme: ")
            if user_choice is None or not self._check_option(
                user_choice, maze_themes
            ):
                self._app_renderer.render_message(
                    "Invalid choice. Please try again."
                )
                # debido posiblemente a si se hace clic en enter sin haber escrito nada creo ¿?
                continue
            selected_valid_theme = True
        self._app_config.maze_theme = maze_themes[int(user_choice)]
        new_selected_theme = self._app_config.maze_theme
        self._app_renderer.render_message(
            f"Selected theme: {new_selected_theme}"
        )
        # SE ORDENA RECOMPONER/RENDERIZAR DE NUEVO EL MAZE, YA QUE SE HA CAMBIADO SU THEME.
        if new_selected_theme is not selected_theme:
            self._notify_app_renderer_config_change()

    def select_app_renderer(self) -> None:
        """ OK-VALIDAR """
        user_choice: str | None = ""
        selected_valid_renderer: bool = False
        selected_renderer: AppRendererEnum = self._app_config.app_renderer
        app_renderers: list[AppRendererEnum] = list(APP_RENDERERS)
        self._app_renderer.render_message("Selecting the renderer ...")
        self._app_renderer.render_message(
            f"Selected renderer: {selected_renderer}"
        )
        while not selected_valid_renderer:
            self._app_renderer.render_message("Available Maze Renderers:")
            self._enumerate_options(app_renderers)
            user_choice = self._app_renderer.prompt_user(
                "Select a renderer: "
            )
            if user_choice is None or not self._check_option(
                user_choice, app_renderers
            ):
                self._app_renderer.render_message(
                    "Invalid choice. Please try again."
                )
                # debido posiblemente a si se hace clic en enter sin haber escrito nada creo ¿?
                continue
            selected_valid_renderer = True
        self._app_config.app_renderer = app_renderers[int(user_choice)]
        new_selected_renderer: AppRendererEnum = self._app_config.app_renderer
        self._app_renderer.render_message(
            f"Selected renderer: {new_selected_renderer}"
        )
        if new_selected_renderer is not selected_renderer:
            # REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP
            self._notify_app_renderer_config_change()

    def select_maze_gen_algorithm(self) -> None:
        """ OK-VALIDAR """
        user_choice: str | None = ""
        selected_valid_algorithm: bool = False
        selected_gen_alg: MazeAlgorithmGen = self._app_config.maze_algorithm_gen
        gen_algorithms: list[MazeAlgorithmGen] = list(GEN_ALGORITHMS)
        self._app_renderer.render_message(
            "Selecting maze generation algorithm ..."
        )
        self._app_renderer.render_message(
            f"Selected algorithm: {selected_gen_alg}"
        )
        while not selected_valid_algorithm:
            self._app_renderer.render_message(
                "Available Maze Generation Algorithms:"
            )
            self._enumerate_options(gen_algorithms)
            user_choice = self._app_renderer.prompt_user(
                "Select a generation algorithm: "
            )
            if user_choice is None or not self._check_option(
                user_choice, gen_algorithms
            ):
                self._app_renderer.render_message(
                    "Invalid choice. Please try again."
                )
                continue
            selected_valid_algorithm = True
        self._app_config.maze_algorithm_gen = gen_algorithms[int(user_choice)]
        new_selected_gen_alg: MazeAlgorithmGen = self._app_config.maze_algorithm_gen
        self._app_renderer.render_message(
            f"Selected algorithm: {new_selected_gen_alg}"
        )
        if new_selected_gen_alg is not selected_gen_alg:
            self._notify_app_maze_config_change()

    def select_maze_solv_algorithm(self) -> None:
        """ OK-VALIDAR """
        user_choice: str | None = ""
        selected_valid_algorithm: bool = False
        selected_solv_alg = self._app_config.maze_algorithm_solv
        solv_algorithms: list[MazeAlgorithmSolv] = list(SOLV_ALGORITHMS)
        self._app_renderer.render_message("Selecting maze solving algorithm ...")
        self._app_renderer.render_message(
            f"Selected algorithm: {selected_solv_alg}"
        )
        while not selected_valid_algorithm:
            self._app_renderer.render_message("Available Maze Solving Algorithms:")
            self._enumerate_options(solv_algorithms)
            user_choice = self._app_renderer.prompt_user(
                "Select a solving algorithm: "
            )
            if user_choice is None or not self._check_option(
                user_choice, solv_algorithms
            ):
                self._app_renderer.render_message("Invalid choice. Please try again.")
            selected_valid_algorithm = True
        self._app_config.maze_algorithm_solv = solv_algorithms[int(user_choice)]
        new_selected_solv_alg = self._app_config.maze_algorithm_solv
        self._app_renderer.render_message(
            f"Selected algorithm: {new_selected_solv_alg}"
        )
        self._notify_app_maze_config_change()

    def select_entry_point(self) -> None:
        """ OK-VALIDAR """
        """ CUIDADO:
        HAY QUE VER SI SE HAN DE ABRIR O CERRAR CELDAS CUANDO SE ESTABLECE UN PUNTO DE ENTRADA EN WALLS CERRADOS
        NUNCA PODRA SER EL 42(LA SEED) O EL OTRO PUNTO(EL DE SALIDA) -> HACER EN model_validator de pydantic
        """
        self._app_renderer.render_message("Setting entry point...")
        x, y = self._app_renderer.prompt_user(
            "Set the coordinates for the entry point(x,y): "
        ).strip().split(",", 2)
        valid_width = 0 <= x < self._app_config.maze_width
        valid_height = 0 <= y < self._app_config.maze_height
        while not valid_width and valid_height:
            self._app_renderer.render_message(
                "Invalid coordinates. Please try again."
            )
            x, y = self._app_renderer.prompt_user(
                "Set the coordinates for the entry point(x,y): "
            ).strip().split(",", 2)
        self._app_config.maze_entry = (x, y)
        # REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP -> self._notify_app_maze_config_change()

    def select_exit_point(self) -> None:
        """ OK-VALIDAR """
        self._app_renderer.render_message("Setting exit point...")
        x, y = self._app_renderer.prompt_user(
            "Set the coordinates for the exit point(x,y): "
        ).strip().split(",", 2)
        valid_width = 0 <= x < self._app_config.maze_width
        valid_height = 0 <= y < self._app_config.maze_height
        while not valid_width and valid_height:
            self._app_renderer.render_message(
                "Invalid coordinates. Please try again."
            )
            x, y = self._app_renderer.prompt_user(
                "Set the coordinates for the exit point(x,y): "
            ).strip().split(",", 2)
        self._app_config.maze_exit = (x, y)
        # REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP -> self._notify_app_maze_config_change()
        """ CUIDADO:
        HAY QUE VER SI SE HAN DE ABRIR O CERRAR CELDAS CUANDO SE ESTABLECE UN PUNTO DE SALIDA EN WALLS CERRADOS
        NUNCA PODRA SER EL 42(LA SEED) O EL OTRO PUNTO(EL DE ENTRADA) -> HACER EN model_validator de pydantic
        """

    def show_shortest_path(self) -> None:
        # MazeRenderer(pintara el color del tipo seed preestablecido)
        self._app_renderer.render_message("Showing the shortest path ...")
        # Implement the logic to show the shortest path from entry to exit

    def hide_shortest_path(self) -> None:
        # MazeRenderer(pintara el color del tipo background)
        self._app_renderer.render_message("Hiding the shortest path ...")
        # Implement the logic to hide the shortest path from entry to exit

    def exit_program(self) -> None:
        self._app_renderer.render_message("Exiting program ...")
        self._app_renderer.set_app_running(False)
        """PROBLEMA GRAVE, HAY QUE CERRAR TODOS LOS RECURSOS UTILIZADOS ANTES DE FINALIZAR LA APLICACION
        (ALOMEJOR SE PUEDE CREAR UN SETTER QUE ESTABLEZCA EN AppTerminalRenderer -> self._app_running = False)
        para que en la siguiente ejecucion se cierre todo y no haya que hacer de forma abrupta un exit() o similar.
        """

    # FUNCIONES RELATIVAS A MAZE-CONTROLLER
