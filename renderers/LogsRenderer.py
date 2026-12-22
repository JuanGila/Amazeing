import curses
from datetime import datetime
from collections import deque
from abc import ABC, abstractmethod
from config import (
    LogMessageLevelEnum, DEFAULT_LOG_MSG_LEVEL
)


class LogsRenderer(ABC):
    @abstractmethod
    def add_log_message(
        self, log_message: str,
        render_message: bool = False,
        message_level: LogMessageLevelEnum = DEFAULT_LOG_MSG_LEVEL,
    ) -> None:
        """Add log message to the log_messages deque.

        Args:
            log_message (str):
            render_message (bool):
            message_level (LogMessageLevelEnum):
        """
        pass

    @abstractmethod
    def render_log_messages(self) -> None:
        """Render the log messages of the screen."""
        pass


class LogsTerminalRenderer:
    def __init__(self, logs_window: curses.window):
        self._logs_window = logs_window
        self._log_messages = deque(maxlen=100)

    def add_log_message(
        self, log_message: str,
        render_message: bool = False,
        message_level: LogMessageLevelEnum = DEFAULT_LOG_MSG_LEVEL
    ) -> None:
        timestamp = datetime.now().strftime("%H:%M:%S")
        self._log_messages.append(
            f"[{timestamp}] [{message_level}] {log_message}"
        )
        if render_message:
            self.render_log_messages()

    def render_log_messages(self) -> None:
        self._logs_window.erase()
        self._logs_window.box()
        self._logs_window.addstr(0, 2, " LOGS ")
        height, width = self._logs_window.getmaxyx()
        visible = list(self._log_messages)[-(height - 2):]
        for i, message in enumerate(visible):
            self._logs_window.addnstr(
                i + 1, 2,
                message,
                width - 4
            )
        self._logs_window.noutrefresh()


class LogsMinilibxRenderer(LogsRenderer):
    ...
