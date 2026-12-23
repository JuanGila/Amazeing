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
APP_RENDERERS: tuple[AppRendererEnum, ...] = tuple(
    renderer.value for renderer in AppRendererEnum
)
DEFAULT_APP_RENDERER: Final[AppRendererEnum] = AppRendererEnum.TERMINAL
