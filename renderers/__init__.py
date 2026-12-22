from .LogsRenderer import (
    LogsRenderer,
    LogsTerminalRenderer,
    LogsMinilibxRenderer,
)
from .MazeRenderers import (
    MazeRenderer,
    MazeMinilibxRenderer,
    MazeTerminalRenderer,
)
from .MenuRenderers import (
    MenuRenderer,
    MenuMinilibxRenderer,
    MenuTerminalRenderer,
)
from .AppRenderer import (
    AppRenderer,
    AppTerminalRenderer,
    AppMinilibxRenderer,
)

__all__ = [
    "LogsRenderer",
    "LogsTerminalRenderer",
    "LogsMinilibxRenderer",
    "MazeRenderer",
    "MazeMinilibxRenderer",
    "MazeTerminalRenderer",
    "MenuRenderer",
    "MenuTerminalRenderer",
    "MenuMinilibxRenderer",
    "AppRenderer",
    "AppTerminalRenderer",
    "AppMinilibxRenderer",
]
__version__ = "1.0.0"
__author__ = ("jgilaber", "pvivas-f")
__license__ = "MIT"
__doc__ = "ANOTAR/REVISAR"
__title__ = "renderers"
