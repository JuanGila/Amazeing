"""Configuration helpers kept for backward-compatible imports."""

from .AppConfig import (
    ConfigError, AppConfigParser, AppConfig
)

__all__ = ["ConfigError", "AppConfig", "AppConfigParser"]
__version__ = "1.0.0"
