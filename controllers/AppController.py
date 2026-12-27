#from __future__ import annotations
import curses
from errors import ConfigError
from config import (
    APP_RENDERERS, AUX_COLOR_OPTIONS,
    MAZE_GEN_ALGORITHMS as GEN_ALGORITHMS,
    MAZE_SOLV_ALGORITHMS as SOLV_ALGORITHMS,
    MazeAlgorithmGen, MazeAlgorithmSolv, ColorType, MAZE_THEMES,
    AppConfig, AppRendererEnum, MazeThemeEnum, COLOR_TYPE_MENU_MESSAGES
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
        self._create_app_renderers()

    def _create_app_renderers(self) -> None:
        if self._app_config.app_renderer is AppRendererEnum.TERMINAL:
            self._app_renderer: AppRenderer = AppTerminalRenderer(
                self._app_config.get_renderer_config(),
                self._app_config.get_theme_config(),
                self, self._maze_controller.maze_model,
            )
        elif self._app_config.app_renderer is AppRendererEnum.MINILIBX:
            self._app_renderer: AppRenderer = AppMinilibxRenderer(
                self._app_config.get_renderer_config(),
                self._app_config.get_theme_config(),
                self, self._maze_controller.maze_model,
            )
        else:
            raise NotImplementedError(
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
        self._app_renderer.on_config_change(
            self._maze_controller.maze_model,
            self._app_config.get_theme_config(),
            self._app_config.get_renderer_config()
        )

    def exec_menu_choice_handler(self, user_choice: int) -> None:
        self._menu_controller.handle_choice(MENU_OPTIONS[user_choice])

    def run_app(self) -> None:
        """Run the aplication."""
        # 1 -> Renderizado
        if self._app_config.app_renderer is AppRendererEnum.TERMINAL:
            curses.wrapper(self._app_renderer.render_app)
        if self._app_config.app_renderer is AppRendererEnum.MINILIBX:
            # minilibx.wrapper(self._app_renderer.render_app)
            raise NotImplementedError
        # 2 -> ¿ Se cierran aqui los recursos ?

    def _get_user_choice(
            self, message: str, options: list[str], prompt: str
        ) -> str:
            """"""
            user_choice: str = ""
            selected_valid_option: bool = False
            while not selected_valid_option:
                self._app_renderer.render_message(message)
                self._enumerate_options(options)
                choice: str | None = self._app_renderer.prompt_user(prompt)
                # debido posiblemente a si se hace clic en enter sin haber escrito nada creo ¿?
                if not self._check_option(choice, options):
                    continue
                user_choice = choice
                selected_valid_option = True
            return user_choice

    def _enumerate_options(self, items: list[str]) -> None:
        """Enumerate and render the available items/options."""
        for index, item in enumerate(items):
            self._app_renderer.render_message(f"{index}: {item}")

    def _check_option(
        self, choice: str | None, options: list[str]
    ) -> bool:
        """Check if the user's choice is a valid option."""
        if choice is None or not (
            choice.isdigit() and 0 <= int(choice) < len(options)
        ):
            self._app_renderer.render_message(
                "Invalid choice. Please try again."
            )
            return False
        return True

    def _select_theme_colour_type(self) -> ColorType:
        """Funcion que solicita el color del tipo de celda que desea cambiar para su posterior renderizado."""
        self._app_renderer.render_message("Selecting the colour type ...")
        available_colour_types: list[ColorType] = list(
            COLOR_TYPE_MENU_MESSAGES.keys()
        )
        user_choice: str = self._get_user_choice(
            "Available Colours Types: ",
            available_colour_types, "Select a type: "
        )
        return available_colour_types[int(user_choice)]

    def select_theme_colour(self) -> None:
        """OK-VALIDAR"""
        color_type: ColorType = self._select_theme_colour_type()
        self._app_renderer.render_message(
            COLOR_TYPE_MENU_MESSAGES.get(color_type)
        )
        renderer = self._app_config.app_renderer
        selected_colour = MAZE_THEMES[
            self._app_config.maze_theme
        ].get_palette(renderer).get(color_type)
        self._app_renderer.render_message(
            f"Selected {color_type} colour: {selected_colour}"
        )
        available_colours: list[int | str] = list(
            AUX_COLOR_OPTIONS.get(color_type).get_option_values(renderer)
        )
        user_choice: str = self._get_user_choice(
            f"Available {color_type.capitalize()} Colours:",
            available_colours, "Select a colour: "
        )
        new_selected_colour = available_colours[int(user_choice)]
        self._app_renderer.render_message(
            f"Selected colour: {new_selected_colour}"
        )
        if new_selected_colour is not selected_colour:
            self._app_renderer.render_theme_colour_type(
                color_type, int(new_selected_colour)
            )

    def select_app_theme(self) -> None:
        """"""
        self._app_renderer.render_message("Selecting the theme ...")
        selected_theme: MazeThemeEnum = self._app_config.maze_theme
        self._app_renderer.render_message(
            f"Selected theme: {selected_theme}"
        )
        maze_themes: list[MazeThemeEnum] = MAZE_THEMES.keys()
        user_choice: str = self._get_user_choice(
            "Available Maze Themes:", maze_themes, "Select a theme: "
        )
        self._app_config.maze_theme = maze_themes[int(user_choice)]
        new_selected_theme: MazeThemeEnum = self._app_config.maze_theme
        self._app_renderer.render_message(
            f"Selected theme: {new_selected_theme}"
        )
        if new_selected_theme is not selected_theme:
            raise NotImplementedError
            # self._notify_app_renderer_config_change()
            # SE UTILIZARA CUANDO SE CAMBIE UN THEME POR EJEMPLO Y HAYA QUE MOSTRAR EL MAZE CON EL NUEVO THEME
            # self.generate_maze()

    def select_app_renderer(self) -> None:
        """"""
        self._app_renderer.render_message("Selecting the renderer ...")
        selected_renderer: AppRendererEnum = self._app_config.app_renderer
        self._app_renderer.render_message(
            f"Selected renderer: {selected_renderer}"
        )
        app_renderers: list[AppRendererEnum] = list(APP_RENDERERS)
        user_choice: str = self._get_user_choice(
            "Available Maze Renderers:", app_renderers, "Select a renderer: "
        )
        self._app_config.app_renderer = app_renderers[int(user_choice)]
        new_selected_renderer: AppRendererEnum = self._app_config.app_renderer
        self._app_renderer.render_message(
            f"Selected renderer: {new_selected_renderer}"
        )
        if new_selected_renderer is not selected_renderer:
            # REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP
            self._notify_app_renderer_config_change()

    def select_maze_gen_algorithm(self) -> None:
        """"""
        self._app_renderer.render_message(
            "Selecting maze generation algorithm ..."
        )
        selected_gen_alg = self._app_config.maze_algorithm_gen
        self._app_renderer.render_message(
            f"Selected algorithm: {selected_gen_alg}"
        )
        gen_algorithms: list[MazeAlgorithmGen] = list(GEN_ALGORITHMS)
        user_choice: str = self._get_user_choice(
            "Available Maze Generation Algorithms:",
            gen_algorithms, "Select a generation algorithm: "
        )
        self._app_config.maze_algorithm_gen = gen_algorithms[int(user_choice)]
        new_selected_gen_alg: MazeAlgorithmGen = self._app_config.maze_algorithm_gen
        self._app_renderer.render_message(
            f"Selected algorithm: {new_selected_gen_alg}"
        )
        if new_selected_gen_alg is not selected_gen_alg:
            self._notify_app_maze_config_change()

    def select_maze_solv_algorithm(self) -> None:
        """"""
        self._app_renderer.render_message(
            "Selecting maze solving algorithm ..."
        )
        selected_solv_alg = self._app_config.maze_algorithm_solv
        self._app_renderer.render_message(
            f"Selected algorithm: {selected_solv_alg}"
        )
        solv_algorithms: list[MazeAlgorithmSolv] = list(SOLV_ALGORITHMS)
        user_choice: str = self._get_user_choice(
            "Available Maze Solving Algorithms:",
            solv_algorithms, "Select a solving algorithm: "
        )
        self._app_config.maze_algorithm_solv = solv_algorithms[int(user_choice)]
        new_selected_solv_alg: MazeAlgorithmSolv = self._app_config.maze_algorithm_solv
        self._app_renderer.render_message(
            f"Selected algorithm: {new_selected_solv_alg}"
        )
        if new_selected_solv_alg is not selected_solv_alg:
            self._notify_app_maze_config_change()

    def select_entry_point(self) -> None:
        """ OK-VALIDAR
        HAY QUE VER SI SE HAN DE ABRIR O CERRAR CELDAS CUANDO SE ESTABLECE UN PUNTO DE ENTRADA EN WALLS CERRADOS
        NUNCA PODRA SER EL 42(LA SEED) O EL OTRO PUNTO(EL DE SALIDA) -> HACER EN model_validator de pydantic
        """
        self._app_renderer.render_message("Setting entry point...")
        selected_point: tuple[int, int] = self._app_config.maze_entry
        self._app_renderer.render_message(
            f"Selected point: {selected_point}"
        )
        x, y = self._app_renderer.prompt_user(
            "Set the coordinates for the entry point (x,y): "
        ).split(",", 2)
        while not (
            0 <= int(x) < self._app_config.maze_width
            and 0 <= int(y) < self._app_config.maze_height
        ):
            self._app_renderer.render_message(
                "Invalid coordinates. Please try again."
            )
            x, y = self._app_renderer.prompt_user(
                "Set the coordinates for the entry point (x,y): "
            ).split(",", 2)
        self._app_config.maze_entry = (int(x), int(y))
        new_selected_point: tuple[int, int] = self._app_config.maze_entry
        self._app_renderer.render_message(
            f"Selected point: {new_selected_point}"
        )
        # REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP -> self._notify_app_maze_config_change()
        if new_selected_point is not selected_point:
            raise NotImplementedError

    def select_exit_point(self) -> None:
        """"""
        """ CUIDADO:
        HAY QUE VER SI SE HAN DE ABRIR O CERRAR CELDAS CUANDO SE ESTABLECE UN PUNTO DE SALIDA EN WALLS CERRADOS
        NUNCA PODRA SER EL 42(LA SEED) O EL OTRO PUNTO(EL DE ENTRADA) -> HACER EN model_validator de pydantic
        """
        self._app_renderer.render_message("Setting exit point...")
        selected_point: tuple[int, int] = self._app_config.maze_exit
        self._app_renderer.render_message(
            f"Selected point: {selected_point}"
        )
        x, y = self._app_renderer.prompt_user(
            "Set the coordinates for the exit point (x,y): "
        ).split(",", 2)
        while not (
            0 <= int(x) < self._app_config.maze_width
            and 0 <= int(y) < self._app_config.maze_height
        ):
            self._app_renderer.render_message(
                "Invalid coordinates. Please try again."
            )
            x, y = self._app_renderer.prompt_user(
                "Set the coordinates for the exit point (x,y): "
            ).split(",", 2)
        self._app_config.maze_exit = (int(x), int(y))
        new_selected_point: tuple[int, int] = self._app_config.maze_exit
        self._app_renderer.render_message(
            f"Selected point: {new_selected_point}"
        )
        # REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP -> self._notify_app_maze_config_change()
        if new_selected_point is not selected_point:
            raise NotImplementedError

    def show_shortest_path(self) -> None:
        self._app_renderer.render_message(
            "Showing the shortest path if we have to ..."
        )
        self._app_renderer.show_shortest_path()

    def hide_shortest_path(self) -> None:
        self._app_renderer.render_message(
            "Hiding the shortest path if we have to ..."
        )
        self._app_renderer.hide_shortest_path()

    def display_maze(self) -> None:
        # MazeRenderer -> INCORRECTO CREO. EL MAZE SIEMPRE SE RENDERIZA.
        self._app_renderer.render_message("Displaying the maze...")
        # self._maze_renderer.render_maze(self.maze)
        raise NotImplementedError

    def regenerate_maze(self) -> None:
        self._app_renderer.render_message("Regenerating a new maze ...")
        self._maze_controller.generate_maze()
        self._notify_app_renderer_config_change()

    def exit_program(self) -> None:
        self._app_renderer.render_message("Exiting program ...")
        self._app_renderer.set_app_running(False)

    # FUNCIONES RELATIVAS A MAZE-CONTROLLER
