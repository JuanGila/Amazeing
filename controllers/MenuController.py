from typing import Callable
from config import (
    MenuAction, MenuActions,
    MenuOption, MENU_OPTIONS
)


class MenuController:
    def __init__(self, menu_actions: MenuActions):
        self._menu_actions = menu_actions
        self._menu_action_handlers: dict[MenuAction, Callable[[], None]] = {
            MenuAction.SELELCT_THEME_COLOR_MENU_OPTION:
                self._menu_actions.select_theme_colour,
            MenuAction.SELECT_MAZE_THEME_MENU_OPTION:
                self._menu_actions.select_app_theme,
            MenuAction.SELECT_APP_RENDERER_MENU_OPTION:
                self._menu_actions.select_app_renderer,
            MenuAction.SELECT_MAZE_GEN_ALGORITHM_MENU_OPTION:
                self._menu_actions.select_maze_gen_algorithm,
            MenuAction.SELECT_MAZE_SOLV_ALGORITHM_MENU_OPTION:
                self._menu_actions.select_maze_solv_algorithm,
            MenuAction.SET_ENTRY_POINT_MENU_OPTION:
                self._menu_actions.select_entry_point,
            MenuAction.SET_EXIT_POINT_MENU_OPTION:
                self._menu_actions.select_exit_point,
            MenuAction.SHOW_SHORTEST_PATH_MENU_OPTION:
                self._menu_actions.show_shortest_path,
            MenuAction.HIDE_SHORTEST_PATH_MENU_OPTION:
                self._menu_actions.hide_shortest_path,
            MenuAction.REGENERATE_MAZE_MENU_OPTION:
                self._menu_actions.regenerate_maze,
            MenuAction.EXIT_PROGRAM_MENU_OPTION:
                self._menu_actions.exit_program
        }

    def handle_choice(self, user_choice: int) -> None:
        option: MenuOption = MENU_OPTIONS.get(user_choice)
        if option is None:
            raise ValueError(f"Invalid choice: {user_choice}\n")
        handler: Callable[[], None] = self._menu_action_handlers.get(
            option.action
        )
        raise ValueError(
            f"Unsupported menu action: {option.action}"
        ) if handler is None else handler()
