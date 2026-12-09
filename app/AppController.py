from __future__ import annotations
from config import AppConfig
from renderers import AppRenderer
from themes import (
    MAZE_THEMES, MAZE_RENDERERS,
    MAZE_GEN_ALGORITHMS, MAZE_SOLV_ALGORITHMS
)
from controllers import MenuController, MazeController


class AppController:
    def __init__(self, app_config: AppConfig):
        self._app_config: AppConfig = app_config
        self._menu_controller: MenuController = MenuController(self)
        self._maze_controller: MazeController = MazeController(
            self._app_config.get_maze_config()
        )
        self._app_renderer: AppRenderer = AppRenderer(
            self._app_config.get_renderer_config()
        )

    # FUNCIONES RELATIVAS A APP-CONTROLLER
    def run_app(self) -> None:
        """Inicia la aplicación."""
        # 1 -> Generas la solucion del maze
        # self._maze_controller.generate_maze_solution()
        # 2 -> Renderizas el maze y despues el menu
        # self._app_renderer.render_app(self._app_config)

    def _notify_app_config_change(self) -> None:
        self._app_renderer.on_config_changed(
            self._app_config.get_renderer_config()
        )
        self._maze_controller.on_config_changed(
            self._app_config.get_maze_config()
        )

    # FUNCIONES RELATIVAS A MENU-CONTROLLER
    def display_maze(self) -> None:
        # MazeRenderer
        self._app_renderer.render_message("Displaying the maze...")
        #self._maze_renderer.render_maze(self.maze)

    def regenerate_maze(self) -> None:
        # MazeController
        self._app_renderer.render_message("Regenerating a new maze ...")
        # SE UTILIZARA CUANDO SE CAMBIE UN THEME POR EJEMPLO Y HAYA QUE MOSTRAR EL MAZE CON EL NUEVO THEME
        # self._maze_controller.generate_maze_solution()

    def select_maze_wall_color(self) -> None:
        # Implement the logic to select maze wall color.
        # MazeController
        self._app_renderer.render_message("Selecting maze wall color...")
        # SE ORDENA RECOMPONER/RENDERIZAR DE NUEVO EL MAZE, YA QUE SE HA CAMBIADO SU COLOR
        self._notify_app_config_change()

    def select_42_pattern_colour(self) -> None:
        # MazeController
        self._app_renderer.render_message("Displaying 42 pattern colour...")
        # Implement the logic to display the 42 pattern colour

    def _check_valid_option(self, choice: str, options: list[str]) -> bool:
        """Check if the user's choice is a valid option."""
        return choice.isdigit() and 0 <= int(choice) < len(options)

    def select_app_theme(self) -> None:
        """ OK-VALIDAR 
        CUIDADO, CADA VEZ QUE SE CAMBIA EL THEME HAY QUE EJECUTAR display_maze() con el nuevo tema y visualizarlo creo(con la opcion display-maze).
        """
        self._app_renderer.render_message("Selecting the theme ...")
        maze_themes: list[str] = MAZE_THEMES.keys()
        self._app_renderer.render_message(
            f"Selected theme: {self._app_config.maze_theme}"
        )
        self._app_renderer.render_message("Available Maze Themes:")
        for index, theme in enumerate(maze_themes):
            self._app_renderer.render_message(f"{index}: {theme}")
        choice = input("Select a theme: ").strip()
        while not self._check_valid_option(choice, maze_themes):
            self._app_renderer.render_message("Invalid choice. Please try again.")
            choice = input("Select a theme: ").strip()
        self._app_config.maze_theme = maze_themes[int(choice)]
        self._app_renderer.render_message(
            f"Selected theme: {self._app_config.maze_theme}"
        )
        # SE ORDENA RECOMPONER/RENDERIZAR DE NUEVO EL MAZE, YA QUE SE HA CAMBIADO SU THEME.
        self._app_renderer.on_config_changed()

    def select_app_renderer(self) -> None:
        """ OK-VALIDAR """
        self._app_renderer.render_message("Selecting the renderer ...")
        maze_renderers: list[str] = MAZE_RENDERERS.keys()
        self._app_renderer.render_message(
            f"Selected renderer: {self._app_config.maze_renderer_type}"
        )
        self._app_renderer.render_message("Available Maze Renderers:")
        for index, theme in enumerate(maze_renderers):
            self._app_renderer.render_message(
                f"{index}: {theme}"
            )
        choice = input("Select a renderer: ").strip()
        while not self._check_valid_option(choice, maze_renderers):
            self._app_renderer.render_message("Invalid choice. Please try again.")
            choice = input("Select a renderer: ").strip()
        self._app_config.maze_renderer_type = maze_renderers[int(choice)]
        self._app_renderer.render_message(
            f"Selected renderer: {self._app_config.maze_renderer_type}"
        )
        self._app_renderer.on_config_changed()# REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP

    def select_maze_gen_algorithm(self) -> None:
        """ OK-VALIDAR """
        self._app_renderer.render_message("Selecting maze generation algorithm...")
        maze_gen_algorithms: list[str] = MAZE_GEN_ALGORITHMS.keys()
        self._app_renderer.render_message(
            f"Selected algorithm: {self._app_config.maze_algorithm_gen}"
        )
        self._app_renderer.render_message("Available Maze Generation Algorithms:")
        for index, algorithm in enumerate(maze_gen_algorithms):
            self._app_renderer.render_message(
                f"{index}: {algorithm}"
            )
        choice = input("Select a generation algorithm: ").strip()
        while not self._check_valid_option(choice, maze_gen_algorithms):
            self._app_renderer.render_message("Invalid choice. Please try again.")
            choice = input("Select a generation algorithm: ").strip()
        self._app_config.maze_algorithm_gen = maze_gen_algorithms[int(choice)]
        self._app_renderer.render_message(
            f"Selected algorithm: {self._app_config.maze_algorithm_gen}"
        )
        self._app_renderer.on_config_changed()# ERROR, 	No hacer nada hasta regenerar.

    def select_maze_solv_algorithm(self) -> None:
        """ OK-VALIDAR """
        self._app_renderer.render_message("Selecting maze solving algorithm...")
        maze_solv_algorithms: list[str] = MAZE_SOLV_ALGORITHMS.keys()
        self._app_renderer.render_message(
            f"Selected algorithm: {self._app_config.maze_algorithm_solv}"
        )
        self._app_renderer.render_message("Available Maze Solving Algorithms:")
        for index, algorithm in enumerate(maze_solv_algorithms):
            self._app_renderer.render_message(
                f"{index}: {algorithm}"
            )
        choice = input("Select a solving algorithm: ").strip()
        while not self._check_valid_option(choice, maze_solv_algorithms):
            self._app_renderer.render_message("Invalid choice. Please try again.")
            choice = input("Select a solving algorithm: ").strip()
        self._app_config.maze_algorithm_solv = maze_solv_algorithms[int(choice)]
        self._app_renderer.render_message(
            f"Selected algorithm: {self._app_config.maze_algorithm_solv}"
        )
        self._app_renderer.on_config_changed()# ERROR, 	No hacer nada hasta regenerar.

    def set_entry_point(self) -> None:
        """ OK-VALIDAR """
        self._app_renderer.render_message("Setting entry point...")
        x, y = input(
            "Set the coordinates for the entry point(x,y): "
        ).strip().split(",", 2)
        valid_width = 0 <= x < self._app_config.maze_width
        valid_height = 0 <= y < self._app_config.maze_height
        while not valid_width and valid_height:
            self._app_renderer.render_message(
                "Invalid coordinates. Please try again."
            )
            x, y = input(
                "Set the coordinates for the entry point(x,y): "
            ).strip().split(",", 2)
        self._app_config.maze_entry = (x, y)
        self._app_renderer.on_config_changed()# REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP
        """ CUIDADO:
        HAY QUE VER SI SE HAN DE ABRIR O CERRAR CELDAS CUANDO SE ESTABLECE UN PUNTO DE ENTRADA EN WALLS CERRADOS
        NUNCA PODRA SER EL 42(LA SEED) O EL OTRO PUNTO(EL DE SALIDA) -> HACER EN model_validator de pydantic
        """

    def set_exit_point(self) -> None:
        """ OK-VALIDAR """
        self._app_renderer.render_message("Setting exit point...")
        x, y = input(
            "Set the coordinates for the exit point(x,y): "
        ).strip().split(",", 2)
        valid_width = 0 <= x < self._app_config.maze_width
        valid_height = 0 <= y < self._app_config.maze_height
        while not valid_width and valid_height:
            self._app_renderer.render_message(
                "Invalid coordinates. Please try again."
            )
            x, y = input(
                "Set the coordinates for the exit point(x,y): "
            ).strip().split(",", 2)
        self._app_config.maze_exit = (x, y)
        self._app_renderer.on_config_changed()# REVISAR SI ES NECESARIO DAR LA ORDEN DE RECOMPOSICION DE LA APP
        """ CUIDADO:
        HAY QUE VER SI SE HAN DE ABRIR O CERRAR CELDAS CUANDO SE ESTABLECE UN PUNTO DE SALIDA EN WALLS CERRADOS
        NUNCA PODRA SER EL 42(LA SEED) O EL OTRO PUNTO(EL DE ENTRADA) -> HACER EN model_validator de pydantic
        """

    def show_shortest_path(self) -> None:
        # MazeRenderer
        self._app_renderer.render_message("Showing the shortest path ...")
        # Implement the logic to show the shortest path from entry to exit

    def hide_shortest_path(self) -> None:
        # MazeRenderer
        self._app_renderer.render_message("Hiding the shortest path ...")
        # Implement the logic to hide the shortest path from entry to exit

    def exit_program(self) -> None:
        # AppController
        self._app_renderer.render_message("Exiting program ...")
        # self.running = False
        exit()

    # FUNCIONES RELATIVAS A MAZE-CONTROLLER
    # -- Themes REVISAR -----------------------------------------------
    def get_maze_theme(self) -> str:
        """Return the theme name stored in the configuration."""
        return self._require_config().maze_theme

    def set_maze_theme(self, maze_theme: str) -> None:
        """Change the theme name in the config and reload the theme."""
        self._require_config().maze_theme = maze_theme
        self._load_theme()

    @property
    def theme(self) -> MazeTheme | None:
        """Current theme object (``None`` without a configuration)."""
        return self._theme

    def _load_theme(self) -> None:
        # Import perezoso: mantiene el núcleo independiente de la app.
        from themes import MAZE_THEMES

        self._theme = MAZE_THEMES[self._require_config().maze_theme]