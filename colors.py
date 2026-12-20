"""Переиспользуемый набор ANSI-цветов для консоли."""
import os

RESET = "\033[0m"

# Обычные цвета
BLACK = "\033[30m"
RED = "\033[31m"
GREEN = "\033[32m"
BROWN = "\033[33m"  # тёмно-жёлтый, в консоли выглядит как коричневый
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

# Яркие цвета
BRIGHT_RED = "\033[91m"
BRIGHT_GREEN = "\033[92m"
YELLOW = "\033[93m"
BRIGHT_BLUE = "\033[94m"
BRIGHT_MAGENTA = "\033[95m"
BRIGHT_CYAN = "\033[96m"
BRIGHT_WHITE = "\033[97m"


def colorize(text: str, color: str) -> str:
    """Оборачивает текст в цвет и сбрасывает цвет после него."""
    return color + text + RESET


def enable_ansi() -> None:
    """Включает поддержку ANSI-цветов в консоли Windows."""
    os.system("")
