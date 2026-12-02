

class AppController:
    def __init__(self,
        app_config: AppConfig,
        menu_controller: MenuController, maze_controller: MazeController
    ):
        self._app_config: AppConfig = app_config
        self._menu_controller: MenuController = menu_controller
        self._maze_controller: MazeController = maze_controller
        self._maze_renderer: MazeRenderer = MazeRenderer(app_config.maze_renderer_type)
        self._menu_renderer: MenuRenderer = MenuRenderer(app_config.maze_renderer_type)
        self._app_renderer: AppRenderer = AppRenderer(
            self._maze_renderer, self._menu_renderer
        )

    def run(self):
        print("App is running...")