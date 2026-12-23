import curses
from typing import Protocol
from abc import ABC, abstractmethod
from controllers import MENU_OPTIONS


class _MenuRendererActions(Protocol):
    def exec_menu_choice(self, user_choice: int):
        ...


class MenuRenderer(ABC):
    @abstractmethod
    def __init__(
        self, menu_window: object,
        menu_render_actions: _MenuRendererActions
    ) -> None:
        """Initialize the renderer with the basic atributes.
        Args:
            menu_window (object): The window that belongs to the renderer.
            menu_render_actions (_MenuRendererActions): The actions that
                this renderer can do in the top-level component.
        """
        pass

    @abstractmethod
    def render_menu(self) -> None:
        """Render and manage the menu visual interface."""
        pass

    @abstractmethod
    def handle_key(self, key: int) -> None:
        """Handles the selected menu option.
        Args:
            key (int): The selected keypad key.
        """
        pass


class MenuTerminalRenderer(MenuRenderer):
    def __init__(
        self, menu_window: curses.window,
        menu_render_actions: _MenuRendererActions
    ) -> None:
        self._selected_option: int = 0
        self._menu_window: curses.window = menu_window
        self._menu_render_actions: _MenuRendererActions = menu_render_actions

    def render_menu(self) -> None:
        """Draw the menu without handling keyboard input."""
        self._menu_window.erase()
        window_height, window_width = (
            self._menu_window.getmaxyx()
        )
        title = "A-MAZE-ING"
        self._menu_window.addstr(
            1, max(0, (window_width - len(title)) // 2), title
        )
        for key, option in MENU_OPTIONS:
            y = 3 + key
            if y >= window_height - 2:
                break
            x = 4
            text = f"  {option.label}"
            if key == self._selected_option:
                text = f"> {option.label}"
                self._menu_window.attron(curses.A_REVERSE)
            self._menu_window.addstr(y, x, text[:max(0, window_width - x - 1)])
            if key == self._selected_option:
                self._menu_window.attroff(curses.A_REVERSE)
        footer = "UP/DOWN: Navigate | ENTER: Select | ESC: Exit"
        self._menu_window.addstr(
            window_height - 1, 0, footer[:max(0, window_width - 1)]
        )
        self._menu_window.noutrefresh()

    def handle_key(self, key: int) -> None:
        """Handle keyboard navigation and selection."""
        if key == curses.KEY_UP:
            self._selected_option = (
                self._selected_option - 1
            ) % len(MENU_OPTIONS)
        elif key == curses.KEY_DOWN:
            self._selected_option = (
                self._selected_option + 1
            ) % len(MENU_OPTIONS)
        elif key in (curses.KEY_ENTER, 10, 13):
            self._menu_render_actions.exec_menu_choice(
                self._selected_option
            )


class MenuMinilibxRenderer(MenuRenderer):
    ...
