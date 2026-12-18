from engine.game import Game
import curses
import time


def show_game(screen, game: Game):
    height = game.height
    width = game.width

    screen.keypad(True)
    screen.timeout(20)
    move_interval = 0.15
    last_move = time.monotonic()

    is_x_key_pressed = False

    apple_colors = {
        'red': 3,
        'green': 4,
        'blue': 5,
        'cyan': 6,
        'yellow': 7,
    }
    if curses.has_colors():
        curses.start_color()
        curses.init_pair(3, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(5, curses.COLOR_BLUE, curses.COLOR_BLACK)
        curses.init_pair(6, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(7, curses.COLOR_YELLOW, curses.COLOR_BLACK)

    while True:
        screen.erase()
        rows, cols = screen.getmaxyx()

        field_width = width * 2 + 2
        field_height = height + 2

        if rows < field_height + 3 or cols < field_width:
            screen.addstr(0, 0, "Please enlarge the terminal.")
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
                        curses.color_pair(1),
                    )
                for apple in game.apples:
                    x, y = apple.coordinates
                    cur_color = apple_colors[apple.color]
                    screen.addstr(
                        top + 1 + y,
                        left + 1 + x * 2,
                        "@",
                        curses.color_pair(cur_color) | curses.A_BOLD,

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

        if rows < field_height + 3 or cols < field_width:
            last_move = now
            continue

        if is_x_key_pressed and now - last_move >= move_interval:
            game.tick()
            last_move = now

            if game.is_over:
                screen.timeout(-1)
                return
