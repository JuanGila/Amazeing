from enum import StrEnum
from typing import Final
from pydantic import BaseModel


class AppRendererEnum(StrEnum):
    """List of available maze renderers."""
    TERMINAL = "terminal"
    MINILIBX = "minilibx"


class RendererConfig(BaseModel):
    app_renderer: AppRendererEnum


APP_RENDERERS: tuple[AppRendererEnum, ...] = tuple(
    renderer.value for renderer in AppRendererEnum
)
DEFAULT_APP_RENDERER: Final[AppRendererEnum] = AppRendererEnum.TERMINAL
