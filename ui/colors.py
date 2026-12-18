import curses

from storage.user_settings import SNAKE_COLORS


def game_colors() -> dict[str, int]:
    """Назначает цвета или обычный стиль для монохромного окна."""
    styles = dict.fromkeys(SNAKE_COLORS, curses.A_NORMAL)
    if not curses.has_colors():
        return styles

    curses.start_color()
    for pair, name in enumerate(SNAKE_COLORS, start=3):
        color = getattr(curses, f"COLOR_{name.upper()}")
        if pair < curses.COLOR_PAIRS and color < curses.COLORS:
            curses.init_pair(pair, color, curses.COLOR_BLACK)
            styles[name] = curses.color_pair(pair)
    return styles
