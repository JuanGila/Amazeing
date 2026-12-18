import curses
from collections import deque
from datetime import datetime


class LogsRenderer:
    def __init__(self, logs_window: curses.window):
        self._logs_window = logs_window
        self.messages = deque(maxlen=100)

    def add(self, message, level="INFO"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.messages.append(
            f"[{timestamp}] [{level}] {message}"
        )

    def render(self):
        self._logs_window.erase()
        self._logs_window.box()
        self._logs_window.addstr(0, 2, " LOGS ")
        height, width = self._logs_window.getmaxyx()
        visible = list(self.messages)[-(height - 2):]
        for i, message in enumerate(visible):
            self._logs_window.addnstr(
                i + 1, 2,
                message,
                width - 4
            )
        self._logs_window.noutrefresh()
