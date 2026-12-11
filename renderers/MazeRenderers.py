from __future__ import annotations
import curses
from abc import ABC, abstractmethod
from typing import (
    Any, Callable,
    TextIO, Protocol
)


# Esto se conecta con AppRenderer.
class _MazeRendererActions(Protocol):
    def a():
        ...


class MazeRenderer(ABC):
    @abstractmethod
    def initialize(self) -> None:
        pass

    @abstractmethod
    def render(self, maze) -> None:
        pass

    @abstractmethod
    def close(self) -> None:
        pass

class MazeMinilibxRenderer(MazeRenderer):
    ...

class MazeTerminalRenderer(MazeRenderer):
    ...

