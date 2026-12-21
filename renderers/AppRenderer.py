from __future__ import annotations
import curses
from abc import ABC, abstractmethod
from typing import (
    Any, Callable,
    TextIO, Protocol
)
from themes import MazeTheme, MAZE_THEMES
from config import (
    AppRendererEnum, RendererConfig, ThemeConfig,
    LogMessageLevelEnum, DEFAULT_LOG_MESSAGE_LEVEL
)
from . import (
    LogsRenderer, LogsTerminalRenderer, LogsMinilibxRenderer,
    MazeRenderer, MazeTerminalRenderer, MazeMinilibxRenderer,
    MenuRenderer, MenuTerminalRenderer, MenuMinilibxRenderer,
)


class AppRenderer(ABC):
    @abstractmethod
    def __init__(self,
        theme_config: ThemeConfig,
        render_config: RendererConfig,
        app_render_actions: _AppRendererActions,
    ) -> None:
        pass
    @abstractmethod
    def on_config_changed(self,
        new_theme_config: ThemeConfig,
        new_render_config: RendererConfig
    ) -> None:
        """Apply updated configuration to the renderer.
        This method is called whenever the application's theme or
        rendering configuration changes.

        Args:
            new_theme_config (ThemeConfig): Updated visual theme.
            new_render_config (RendererConfig): Updated rendering
                behavior settings.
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
    def render_message(self,
        message_to_render: str,
        render_message: bool=True,
        message_level: LogMessageLevelEnum=DEFAULT_LOG_MESSAGE_LEVEL,
    ) -> None:
        """Display a message using the configured rendering backend.

        Args:
            message_to_render (str): Text content of the message.
            message_level (str): Severity or category of the message.
                Defaults to DEFAULT_LOG_MESSAGE_LEVEL variable declared
                on LogsConfig file.
            render_message (bool): Whether the message should be
                displayed immediately. Defaults to True.
        Note:
            Implementations may use the message level to determine
            the message's visual style or presentation.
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


# Esto se conecta con AppController.
class _AppRendererActions(Protocol):
    def exec_menu_choice_handler(self, user_choice: int) -> None:
        ...


class AppTerminalRenderer(AppRenderer):
    """Renderer of the Applicacion."""
    def __init__(self,
        theme_config: ThemeConfig,
        render_config: RendererConfig,
        app_render_actions: _AppRendererActions,
    ) -> None:
        if render_config.app_renderer is not AppRendererEnum.TERMINAL:
            raise Exception("LOCO !! CREA EL RENDRER QUE CORRESPONDE EN BASE A LA CONFIG")
        self._theme_config: ThemeConfig = theme_config
        self._render_config: RendererConfig = render_config
        self._renderer_actions: _AppRendererActions = app_render_actions

    # FUNCIONES RELATIVAS AL APP-RENDERER -> INIT
    def initialize_rendering_data(self) -> None:
        # Distribución vertical
        self._screen_height, self._screen_width = self._std_scr.getmaxyx()
        self._maze_scr_height: int = int(self._screen_height * 0.65)
        self._menu_scr_height: int = int(self._screen_height * 0.20)
        self._logs_scr_height: int = self._screen_height \
            - self._maze_scr_height - self._menu_scr_height
        self._create_windows()
        self._set_renderer_data()

    def _create_windows(self) -> None:
        self._maze_screen: curses.window = curses.newwin(
            nlines=self._maze_scr_height,
            ncols=self._screen_width
        )
        self._menu_screen: curses.window = curses.newwin(
            nlines=self._menu_scr_height,
            ncols=self._screen_width,
            begin_y=self._maze_scr_height,
            begin_x=0
        )
        self._logs_screen: curses.window = curses.newwin(
            nlines=self._logs_scr_height,
            ncols=self._screen_width,
            begin_y=self._maze_scr_height + self._menu_scr_height,
            begin_x=0
        )

    def _set_renderer_data(self) -> None:
        self._menu_renderer: MenuRenderer = MenuTerminalRenderer(
            self._menu_screen, menu_render_actions=self
        )
        self._maze_renderer: MazeRenderer = MazeTerminalRenderer(
            self._maze_screen, maze_render_actions=self
        )
        self._logs_renderer: LogsRenderer = LogsTerminalRenderer(
            self._logs_screen, logs_render_actions=self
        )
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
        self._set_renderer_data()
        # revisar que hacer despues, ya que el maze y menu renderer tendran que ser notificados del cambio tambien(creo).

    def exec_menu_choice(self, user_choice: int) -> None:
        self._renderer_actions.exec_menu_choice_handler(user_choice)

    def render_message(self,
        message_to_render: str,
        render_message: bool=True,
        message_level: LogMessageLevelEnum=DEFAULT_LOG_MESSAGE_LEVEL,
    ) -> None:
        """Render a message in the interface."""
        self._logs_renderer.add_log_message(
            message_to_render, render_message, message_level
        )

    def render_app(self, stdscr: curses.window) -> None:
        """Render the aplication."""
        self._std_scr: curses.window = stdscr
        self.initialize_rendering_data()
        curses.curs_set(0)
        self._logs_renderer.add_log_message("Aplicacion iniciada")
        self._logs_renderer.add_log_message("Laberinto cargado")
        self._logs_renderer.add_log_message(
            "Waiting instructions ...", render_message=True
        )
        while True:
            self._maze_renderer.render_maze()
            self._menu_renderer.render_menu()
            curses.doupdate()
            key = self._std_scr.getch()
            if key == ord("q"):
                break
            elif key == ord("1"):
                self._logs_renderer.add_log_message("Iniciando laberinto")
            elif key == ord("2"):
                self._logs_renderer.add_log_message("Reiniciando laberinto", "WARNING")
            elif key == ord("3"):
                self._logs_renderer.add_log_message("Saliendo de la aplicacion")


class AppMinilibxRenderer:
    """Renderer of the Applicacion."""
    def __init__(self,
        theme_config: ThemeConfig,
        render_config: RendererConfig,
        app_render_actions: _AppRendererActions,
    ) -> None:
        if render_config.app_renderer is not AppRendererEnum.MINILIBX:
            raise Exception("LOCO !! CREA EL RENDRER QUE CORRESPONDE EN BASE A LA CONFIG")
        self._theme_config: ThemeConfig = theme_config
        self._render_config: RendererConfig = render_config
        self._renderer_actions: _AppRendererActions = app_render_actions

    # FUNCIONES RELATIVAS AL APP-RENDERER -> INIT
    def _set_renderer_data(self) -> None:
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
        self._set_renderer_data()
        # revisar que hacer despues, ya que el maze y menu renderer tendran que ser notificados del cambio tambien(creo).

    def exec_menu_choice(self, user_choice: int) -> None:
        self._renderer_actions.exec_menu_choice_handler(user_choice)