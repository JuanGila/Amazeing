from __future__ import annotations
from enum import Enum, auto
from dataclasses import dataclass
from types import MappingProxyType
from typing import Final, Mapping, Protocol


class MenuAction(Enum):
    """Enum representing the possible actions in a menu."""
    SELELCT_THEME_COLOR_MENU_OPTION = auto()
    SELECT_MAZE_THEME_MENU_OPTION = auto()
    SELECT_APP_RENDERER_MENU_OPTION = auto()
    SELECT_MAZE_GEN_ALGORITHM_MENU_OPTION = auto()
    SELECT_MAZE_SOLV_ALGORITHM_MENU_OPTION = auto()
    SET_ENTRY_POINT_MENU_OPTION = auto()
    SET_EXIT_POINT_MENU_OPTION = auto()
    SHOW_SHORTEST_PATH_MENU_OPTION = auto()
    HIDE_SHORTEST_PATH_MENU_OPTION = auto()
    REGENERATE_MAZE_MENU_OPTION = auto()
    EXIT_PROGRAM_MENU_OPTION = auto()


class MenuActions(Protocol):
    def select_theme_colour(self) -> None:
        ...

    def select_app_theme(self) -> None:
        ...

    def select_app_renderer(self) -> None:
        ...

    def select_maze_gen_algorithm(self) -> None:
        ...

    def select_maze_solv_algorithm(self) -> None:
        ...

    def select_entry_point(self) -> None:
        ...

    def select_exit_point(self) -> None:
        ...

    def show_shortest_path(self) -> None:
        ...

    def hide_shortest_path(self) -> None:
        ...

    def regenerate_maze(self) -> None:
        ...

    def exit_program(self) -> None:
        ...


@dataclass(frozen=True)
class MenuOption:
    """Represents an option on the menu."""
    key: int
    label: str
    action: MenuAction

    @classmethod
    def build_option(
        cls, key: int, label: str, action: MenuAction
    ) -> MenuOption:
        return cls(key, label, action)


SELELCT_THEME_COLOR_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=1, label="Select Maze Cell Color",
    action=MenuAction.SELELCT_THEME_COLOR_MENU_OPTION
)
SELECT_MAZE_THEME_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=2, label="Select Maze Theme",
    action=MenuAction.SELECT_MAZE_THEME_MENU_OPTION
)
SELECT_APP_RENDERER_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=3, label="Select Maze Renderer",
    action=MenuAction.SELECT_APP_RENDERER_MENU_OPTION
)
SELECT_MAZE_GEN_ALGORITHM_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=4, label="Select Maze Generation Algorithm",
    action=MenuAction.SELECT_MAZE_GEN_ALGORITHM_MENU_OPTION
)
SELECT_MAZE_SOLV_ALGORITHM_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=5, label="Select Maze Solution Algorithm",
    action=MenuAction.SELECT_MAZE_SOLV_ALGORITHM_MENU_OPTION
)
SET_ENTRY_POINT_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=6, label="Set Entry Point",
    action=MenuAction.SET_ENTRY_POINT_MENU_OPTION
)
SET_EXIT_POINT_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=7, label="Set Exit Point",
    action=MenuAction.SET_EXIT_POINT_MENU_OPTION
)
SHOW_SHORTEST_PATH_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=8, label="Show Shortest Path",
    action=MenuAction.SHOW_SHORTEST_PATH_MENU_OPTION
)
HIDE_SHORTEST_PATH_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=9, label="Hide Shortest Path",
    action=MenuAction.HIDE_SHORTEST_PATH_MENU_OPTION
)
REGENERATE_MAZE_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=10, label="Re-generate a new maze",
    action=MenuAction.REGENERATE_MAZE_MENU_OPTION
)
EXIT_PROGRAM_MENU_OPTION: MenuOption = MenuOption.build_option(
    key=11, label="Exit Program",
    action=MenuAction.EXIT_PROGRAM_MENU_OPTION
)
MENU_OPTIONS: Final[Mapping[int, MenuOption]] = MappingProxyType({
    item.key: item for item_name, item in globals().items()
    if item_name.endswith("_MENU_OPTION") and isinstance(item, MenuOption)
})
