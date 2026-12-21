from enum import StrEnum
from typing import Final


class LogMessageLevelEnum(StrEnum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"

DEFAULT_LOG_MESSAGE_LEVEL: Final[
    LogMessageLevelEnum
] = LogMessageLevelEnum.INFO
