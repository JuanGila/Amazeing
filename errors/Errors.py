
from typing import override


class ConfigError(ValueError):
    """Raised when the app-config cannot be created by _AppConfigParser."""
    @override
    def __str__(self) -> str:
        if not self.args:
            return f"Unknown Config Error: {self.__class__.__name__}"
        return f"Config Error {self.__class__.__name__}: {self.args[0]}"


class MazeError(Exception):
    """Raised when a maze cannot be built, generated or solved."""
    @override
    def __str__(self) -> str:
        if not self.args:
            return f"Unknown Maze Error: {self.__class__.__name__}"
        return f"Maze Error {self.__class__.__name__}: {self.args[0]}"
