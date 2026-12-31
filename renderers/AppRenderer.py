import curses
from typing import Protocol
from abc import ABC, abstractmethod 
from models import Maze
from .LogsRenderer import (
    LogsRenderer, LogsTerminalRenderer, LogsMinilibxRenderer,
)
from .MazeRenderers import (
    MazeRenderer, MazeTerminalRenderer, MazeMinilibxRenderer,
)
from .MenuRenderers import (
    MenuRenderer, MenuTerminalRenderer, MenuMinilibxRenderer,
)
from config import (
    AppRendererEnum, RendererConfig, ThemeConfig, MazeTheme,
    ColorType, LogMessageLevelEnum, DEFAULT_LOG_MSG_LEVEL, MAZE_THEMES,
)


class _AppRendererActions(Protocol):
    def exec_menu_choice_handler(self, user_choice: int) -> None:
        ...


class AppRenderer(ABC):
    @abstractmethod
    def __init__(
        self, theme_config: ThemeConfig,
        render_config: RendererConfig,
        app_render_actions: _AppRendererActions,
    ) -> None:
        """Initialize the renderer with the basic atributes.
        Args:
            theme_config (ThemeConfig): The config related with
                the maze-theme
            render_config (RendererConfig): The config related with
                the maze-renderer
            app_render_actions (_AppRendererActions): The actions that
                this renderer can do in the top-level component.
        """
        pass

    @abstractmethod
    def _create_windows(self) -> None:
        """Create the related renderer windows.
        Windows to be created:
            Maze-Window: Window that render the Maze.
            Menu-Window: Window that render the Menu.
            Logs-Window: Window that render the Logs.
        """
        pass

    @abstractmethod
    def _create_renderers(self) -> None:
        """Create the related renderers.
        Renderers to be created:
            Maze-Renderer: Renderer that manages the Maze rendering.
            Menu-Renderer: Renderer that manages the Menu rendering.
            Logs-Renderer: Renderer that manages the Logs rendering.
        """
        pass

    @abstractmethod
    def set_app_running(
        self, app_running_state: bool
    ) -> None:
        """Setter that sets the new value."""
        pass

    @abstractmethod
    def _update_maze_theme(self) -> None:
        """Update the related MazeTheme with the config."""
        pass

    @abstractmethod
    def on_config_change(
        self, new_maze_to_render: Maze,
        new_theme_config: ThemeConfig,
    ) -> None:
        """Apply updated configuration to the renderer.
        This method is called whenever the application's theme or
        rendering configuration changes.

        Args:
            new_maze_to_render (Maze): Updated maze for
                rendering
            new_theme_config (ThemeConfig): Updated visual theme.
        Note:
            Implementations must update their internal state and ensure
            subsequent rendering operations use the new configuration.
        """
        pass

    @abstractmethod
    def exec_menu_choice(self, user_choice: int) -> None:
        """Execute the action associated with a menu selection.

        Args:
            user_choice (int): Index or identifier of the selected
                menu option.
        Note:
            The concrete implementation is responsible for interpreting
            the selection and executing the corresponding action.
        """
        pass

    @abstractmethod
    def show_shortest_path(self) -> None:
        """Show the path using the appropiate renderer.
        MazeRenderer(pintara el color del tipo path preestablecido).
        """
        pass

    @abstractmethod
    def hide_shortest_path(self) -> None:
        """Hide the path using the appropiate renderer.
        MazeRenderer(pintara el color del tipo background).
        """
        pass

    @abstractmethod
    def render_theme_colour_type(
        self, colour_type: ColorType, new_colour: str | int
    ) -> None:
        """"""
        # render_colour_type en TerminalRenderer recibe un int
        # render_colour_type en MinilibxRenderer recibe un str
        pass

    @abstractmethod
    def render_message(
        self, message_to_render: str,
        render_message: bool = True,
        message_level: LogMessageLevelEnum = DEFAULT_LOG_MSG_LEVEL,
    ) -> None:
        """Display a message using the configured rendering backend.

        Args:
            message_to_render (str): Text content of the message.
            message_level (str): Severity/category/level of the message.
                Defaults to DEFAULT_LOG_MSG_LEVEL variable declared
                on LogsConfig file.
            render_message (bool): Whether the message should be
                displayed immediately. Defaults to True.
        Note:
            Implementations may use the message level to determine
            the message's visual style or presentation.
        """
        pass

    @abstractmethod
    def prompt_user(self, prompt_message: str) -> str | None:
        """Request input from the user.

        Args:
            prompt_message (str): The prompt message.
        Returns:
            The entered text, or None if input was cancelled.
        """
        pass

    @abstractmethod
    def render_app(self, stdscr: object) -> None:
        """Render and manage the application's visual interface.

        Args:
            stdscr (object): Rendering context or screen
                object provided by the underlying interface.
        Note:
            Concrete implementations must handle the application's
            rendering lifecycle and update the interface as required.
        """
        pass


class AppTerminalRenderer(AppRenderer):
    """Renderer of the Applicacion."""
    def __init__(
        self, theme_config: ThemeConfig, render_config: RendererConfig,
        app_render_actions: _AppRendererActions, maze_to_render: Maze,
    ) -> None:
        if render_config.app_renderer is not AppRendererEnum.TERMINAL:
            raise Exception(
                "You have to create the renderer related "
                "to the renderer-type on app-config"
            )
        self._is_app_running: bool = False
        self._theme_config: ThemeConfig = theme_config
        self._render_config: RendererConfig = render_config
        self._renderer_actions: _AppRendererActions = app_render_actions
        self._maze_to_render: Maze = maze_to_render
        self._update_maze_theme()

    def _initialize_rendering_data(self) -> None:
        self._screen_height, self._screen_width = self._std_scr.getmaxyx()
        self._maze_scr_height: int = int(self._screen_height * 0.65)
        self._menu_scr_height: int = int(self._screen_height * 0.20)
        self._logs_scr_height: int = self._screen_height \
            - self._maze_scr_height - self._menu_scr_height
        self._create_windows()
        self._create_renderers()

    def _create_windows(self) -> None:
        self._maze_window: curses.window = curses.newwin(
            nlines=self._maze_scr_height,
            ncols=self._screen_width
        )
        self._menu_window: curses.window = curses.newwin(
            nlines=self._menu_scr_height,
            ncols=self._screen_width,
            begin_y=self._maze_scr_height,
            begin_x=0
        )
        self._logs_window: curses.window = curses.newwin(
            nlines=self._logs_scr_height,
            ncols=self._screen_width,
            begin_y=self._maze_scr_height + self._menu_scr_height,
            begin_x=0
        )

    def _create_renderers(self) -> None:
        self._logs_renderer: LogsRenderer = LogsTerminalRenderer(
            self._logs_window
        )
        self._menu_renderer: MenuRenderer = MenuTerminalRenderer(
            self._menu_window, menu_render_actions=self
        )
        self._maze_renderer: MazeRenderer = MazeTerminalRenderer(
            self._maze_window, self._maze_to_render,
            self._maze_theme.get_palette(self._render_config.app_renderer)
        )

    def set_app_running(self, app_running_state: bool) -> None:
        """Sets the new app-running-state."""
        self._is_app_running = app_running_state

    def _update_maze_theme(self) -> None:
        self._maze_theme: MazeTheme = MAZE_THEMES.get(
            self._theme_config.maze_theme
        )

    def on_config_change(
        self, new_maze_to_render: Maze,
        new_theme_config: ThemeConfig,
    ) -> None:
        self._theme_config = new_theme_config
        self._maze_to_render = new_maze_to_render
        self._update_maze_theme()
        self._maze_renderer.on_config_change(
            self._maze_to_render, self._maze_theme.get_palette(
                self._render_config.app_renderer
            )
        )

    def exec_menu_choice(self, user_choice: int) -> None:
        """Execute the action associated with a menu selection."""
        self._renderer_actions.exec_menu_choice_handler(user_choice)

    def show_shortest_path(self) -> None:
        if not self._maze_renderer.is_path_being_rendered:
            path_theme_colour_type_value = self._maze_theme.get_palette(
                self._render_config.app_renderer
            ).get(ColorType.PATH)
            self.render_theme_colour_type(
                ColorType.PATH, int(path_theme_colour_type_value)
            )

    def hide_shortest_path(self) -> None:
        if self._maze_renderer.is_path_being_rendered:
            bck_theme_colour_type_value = self._maze_theme.get_palette(
                self._render_config.app_renderer
            ).get(ColorType.BACKGROUND)
            self.render_theme_colour_type(
                ColorType.PATH, int(bck_theme_colour_type_value)
            )

    def render_theme_colour_type(
        self, colour_type: ColorType, new_colour: int
    ) -> None:
        """¿¿??"""
        self._maze_renderer.render_colour_type(colour_type, new_colour)

    def render_message(
        self, message_to_render: str, render_message: bool = True,
        message_level: LogMessageLevelEnum = DEFAULT_LOG_MSG_LEVEL,
    ) -> None:
        """Render a message in the interface."""
        self._logs_renderer.add_log_message(
            message_to_render, render_message, message_level
        )

    def prompt_user(self, prompt_message: str) -> str:
        """Request input from the user."""
        return self._logs_renderer.prompt_user(prompt_message)

    def render_app(self, stdscr: curses.window) -> None:
        """Render the aplication on terminal."""
        self._is_app_running = True
        self._std_scr: curses.window = stdscr
        self._initialize_rendering_data()
        curses.curs_set(0)
        self._std_scr.keypad(True)
        self._logs_renderer.add_log_message("Aplicacion iniciada ...")
        self._logs_renderer.add_log_message("Laberinto cargado ...")
        self._logs_renderer.add_log_message("Waiting instructions ...", True)
        while self._is_app_running:
            self._maze_renderer.render_maze()
            self._menu_renderer.render_menu()
            curses.doupdate()
            self.is_path_being_rendered = True
            key = self._std_scr.getch()
            if key == ord("q"):
                self._is_app_running = False
                continue
            self._menu_renderer.handle_key(key)


class AppMinilibxRenderer:
    """Renderer of the Applicacion."""
    def __init__(
        self, theme_config: ThemeConfig,
        render_config: RendererConfig,
        app_render_actions: _AppRendererActions
    ) -> None:
        if render_config.app_renderer is not AppRendererEnum.MINILIBX:
            raise Exception(
                "You have to create the renderer related "
                "to the renderer-type on app-config"
            )
        self._theme_config: ThemeConfig = theme_config
        self._render_config: RendererConfig = render_config
        self._renderer_actions: _AppRendererActions = app_render_actions

    def _create_renderers(self) -> None:
        self._menu_renderer: MenuRenderer = MenuMinilibxRenderer(
            self._menu_window, menu_render_actions=self
        )
        self._maze_renderer: MazeRenderer = MazeMinilibxRenderer(
            self._maze_window, maze_render_actions=self
        )
        self._logs_renderer: LogsRenderer = LogsMinilibxRenderer(
            self._logs_window, logs_render_actions=self
        )
        self._maze_theme: MazeTheme = MAZE_THEMES.get(
            self._theme_config.maze_theme
        )
