from __future__ import annotations
from enum import StrEnum
from typing import Final
from pydantic import BaseModel


class AppRendererEnum(StrEnum):
    """List of available maze renderers."""
    TERMINAL = "terminal"
    MINILIBX = "minilibx"


class RendererConfig(BaseModel):
    app_renderer: AppRendererEnum


RESET: Final[str] = "\x1b[0m"#sujeto a revision por renderer
MAZE_RENDERERS: Final[tuple[AppRendererEnum, ...]] = tuple(AppRendererEnum)
DEFAULT_MAZE_RENDERER: Final[AppRendererEnum] = AppRendererEnum.TERMINAL


