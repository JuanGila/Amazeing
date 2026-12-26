import curses
from datetime import datetime
from collections import deque
from abc import ABC, abstractmethod
from config import (
    LogMessageLevelEnum, DEFAULT_LOG_MSG_LEVEL
)


class LogsRenderer(ABC):

    @abstractmethod
    def __init__(self, logs_window: curses.window) -> None:
        """"""
        pass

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

    @abstractmethod
    def prompt_user(self, prompt_message: str) -> str | None:
        """Display a prompt and request user input.
        Args:
            prompt_message (str):"""
        pass


class LogsTerminalRenderer:
    """"""

    def __init__(self, logs_window: curses.window) -> None:
        self._logs_window: curses.window = logs_window
        self._log_messages: deque = deque(maxlen=100)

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
        self._logs_window.addstr(y=0, x=2, str=" LOGS ")
        height, width = self._logs_window.getmaxyx()
        visible = list(self._log_messages)[-(height - 2):]
        for i, message in enumerate(visible):
            self._logs_window.addnstr(
                y=i + 1, x=2, str=message, n=width - 4
            )
        self._logs_window.noutrefresh()# es posbile que haya que ejecutar curses.doupdate() en su lugar(revisar ciclo de ejecucion).

    def prompt_user(self, prompt_message: str) -> str | None:
        """Display a prompt and request user input."""
        self._logs_window.erase()
        self._logs_window.box()
        self._logs_window.addstr(0, 2, " INPUT ")
        height, width = self._logs_window.getmaxyx()
        prompt_y = 1
        prompt_x = 2
        self._logs_window.addnstr(
            prompt_y, prompt_x, prompt_message,
            n=max(0, width - prompt_x - 2)
        )
        input_y = 2
        if input_y >= height - 1:
            input_y = height - 2
        self._logs_window.addstr(input_y, prompt_x, "> ")
        self._logs_window.noutrefresh()
        curses.doupdate()
        curses.curs_set(1)
        try:
            raw_input = self._logs_window.getstr(
                input_y, prompt_x + 2,
                max(1, width - prompt_x - 4)
            )
        finally:
            curses.curs_set(0)
        # .strip() siempre devuelve un str, revisar en que casos esta funcion devuelve None(quizas cuando se da enter sin escribir nada).
        return raw_input.decode("utf-8").strip()


class LogsMinilibxRenderer(LogsRenderer):
    ...
