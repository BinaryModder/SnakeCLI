import curses
import time

from engine.game import Game
from ui.colors import game_colors


def field_limits(rows, cols):
    """Вычисляет, сколько клеток помещается по ширине и высоте окна."""
    return {"width": (cols - 2) // 2, "height": rows - 5}


def show_game(screen, game: Game, snake_color="green", move_interval=15):
    """Ведёт партию с интервалом между ходами в сотых долях секунды."""
    height = game.height
    width = game.width
    field_width = width * 2 + 2
    field_height = height + 2
    colors = game_colors()
    snake_style = colors[snake_color]

    screen.keypad(True)
    screen.timeout(20)
    move_interval = move_interval / 100
    last_move = time.monotonic()

    is_x_key_pressed = False

    while True:
        screen.erase()
        rows, cols = screen.getmaxyx()
        too_small = rows < field_height + 3 or cols < field_width
        if too_small:
            if cols > 1:
                screen.addnstr(0, 0, "Enlarge window or press Q", cols - 1)
        else:
            top = (rows - field_height) // 2
            left = (cols - field_width) // 2
            if not is_x_key_pressed:
                start_message = "Press X key to start"
                center_y = top + field_height // 2
                center_x = left + (field_width - len(start_message)) // 2
                screen.addstr(center_y, center_x, start_message)

            else:
                for x, y in game.snake.body:
                    screen.addstr(
                        top + 1 + y,
                        left + 1 + x * 2,
                        "*",
                        snake_style,
                    )
                for apple in game.apples:
                    x, y = apple.coordinates
                    screen.addstr(
                        top + 1 + y,
                        left + 1 + x * 2,
                        "@",
                        colors[apple.color] | curses.A_BOLD,
                    )

            screen.addstr(top - 1, left, f'Score: {game.score}')

            border = "+" + "-" * (width * 2) + "+"
            screen.addstr(top, left, border)
            screen.addstr(top + height + 1, left, border)

            for row in range(height):
                screen.addstr(top + row + 1, left, "|")
                screen.addstr(
                    top + row + 1,
                    left + field_width - 1,
                    "|",
                )

            screen.addstr(
                top + field_height,
                left,
                "Q - Back to menu",
            )

        screen.refresh()
        key = screen.getch()

        if key in (ord("q"), ord("Q")):
            screen.timeout(-1)
            return
        elif key in (ord("x"), ord("X")):
            if not is_x_key_pressed:
                is_x_key_pressed = True
                last_move = time.monotonic()

        elif key == curses.KEY_LEFT:
            game.snake.change_direction(-1, 0)
        elif key == curses.KEY_RIGHT:
            game.snake.change_direction(1, 0)
        elif key == curses.KEY_UP:
            game.snake.change_direction(0, -1)
        elif key == curses.KEY_DOWN:
            game.snake.change_direction(0, 1)

        now = time.monotonic()

        if too_small:
            last_move = now
            continue

        if is_x_key_pressed and now - last_move >= move_interval:
            game.tick()
            last_move = now

            if game.is_over:
                screen.timeout(-1)
                return
