import random

from colors import (
    BRIGHT_BLUE, BRIGHT_CYAN, BRIGHT_MAGENTA, BRIGHT_RED,
    BROWN, GREEN, YELLOW, colorize, enable_ansi,
)

TOYS = "o@0&"
TOY_COLORS = [BRIGHT_RED, BRIGHT_BLUE, BRIGHT_MAGENTA, BRIGHT_CYAN, YELLOW]


def tree(height: int) -> list[str]:
    """Рисует ёлку без цвета: звезда, ярусы и ствол."""
    width = 2 * height - 1
    lines = ["*".center(width)]
    for i in range(height):
        lines.append(("^" * (2 * i + 1)).center(width))
    lines.append("|||".center(width))
    return [line.rstrip() for line in lines]


def toys(lines: list[str], chance: float = 0.2) -> list[str]:
    """Случайно заменяет иголки '^' на игрушки."""
    result = []
    for line in lines:
        new_line = "".join(
            random.choice(TOYS) if ch == "^" and random.random() < chance else ch
            for ch in line
        )
        result.append(new_line)
    return result


def paint(lines: list[str]) -> list[str]:
    """Раскрашивает каждый символ ёлки."""
    colored = []
    for line in lines:
        parts = []
        for ch in line:
            if ch == "*":
                parts.append(colorize(ch, YELLOW))
            elif ch == "^":
                parts.append(colorize(ch, GREEN))
            elif ch in TOYS:
                parts.append(colorize(ch, random.choice(TOY_COLORS)))
            elif ch == "|":
                parts.append(colorize(ch, BROWN))
            else:
                parts.append(ch)
        colored.append("".join(parts))
    return colored


def build_tree(height: int = 7, chance: float = 0.2) -> str:
    """Главная функция: дерево -> игрушки -> покраска."""
    lines = tree(height)
    lines = toys(lines, chance)
    lines = paint(lines)
    return "\n".join(lines)


if __name__ == "__main__":
    enable_ansi()
    print(build_tree(9))
