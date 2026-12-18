import curses

from storage.user_settings import OPTIONS
from ui.colors import game_colors
from ui.game_screen import field_limits


class MainMenu:
    SETTINGS_FIELDS = (
        ("width", "Field width"),
        ("height", "Field height"),
        ("move_interval", "Move interval"),
        ("snake_color", "Snake color"),
        ("initial_apple_count", "Apples in start")
    )

    LOGO = [
        " ___  _  _   _   _  _ ___ ",
        r"/ __|| \| | /_\ | |/ / __|",
        r"\__ \| .` |/ _ \| ' <| _| ",
        r"|___/|_|\_/_/ \_\_|\_\___|",
    ]

    def __init__(self, window):
        self.window = window
        self.items = ["Play", "Settings", "Quit"]
        self.selected = 0
        self.accent = curses.A_BOLD
        self.highlight = curses.A_REVERSE | curses.A_BOLD
        self.window.keypad(True)

        try:
            curses.curs_set(0)
        except curses.error:
            pass

        if curses.has_colors():
            curses.start_color()
            curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
            curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_GREEN)
            self.accent = curses.color_pair(1) | curses.A_BOLD
            self.highlight = curses.color_pair(2) | curses.A_BOLD

    def center_text(self, row, text, style=curses.A_NORMAL):
        rows, cols = self.window.getmaxyx()
        if not 0 <= row < rows or cols < 2:
            return
        text = text[:cols - 2]
        column = (cols - len(text)) // 2
        self.window.addstr(row, column, text, style)

    def draw(self):
        self.window.erase()
        rows, cols = self.window.getmaxyx()

        if rows < 20 or cols < 40:
            self.center_text(0, "Please enlarge your terminal.")
            self.center_text(2, "Minimum size: 40 x 20")
            self.center_text(4, "Press Q to quit.")
            self.window.refresh()
            return

        top = (rows - 18) // 2
        for offset, line in enumerate(self.LOGO):
            self.center_text(top + 2 + offset, line, self.accent)

        self.center_text(top + 7, "Eat. Grow. Stay alive.", curses.A_DIM)
        self.center_text(top + 9, "----------------------------", self.accent)

        for index, item in enumerate(self.items):
            if index == self.selected:
                text = f"> {item:^18} <"
                style = self.highlight
            else:
                text = f"  {item:^18}  "
                style = curses.A_NORMAL
            self.center_text(top + 11 + index, text, style)

        self.center_text(
            top + 15, "UP / DOWN  Move    ENTER  Select", curses.A_DIM)
        self.center_text(top + 17, "by BinaryModder", curses.A_DIM)
        self.window.refresh()

    def start(self):
        while True:
            self.draw()
            key = self.window.getch()

            rows, cols = self.window.getmaxyx()
            if rows < 20 or cols < 40:
                continue

            if key == curses.KEY_UP:
                self.selected = (self.selected - 1) % len(self.items)
            elif key == curses.KEY_DOWN:
                self.selected = (self.selected + 1) % len(self.items)
            elif key in (10, 13, curses.KEY_ENTER):
                return self.selected

    def _draw_settings(self, settings, selected, colors, rows):
        top = (rows - 15) // 2
        self.center_text(top, "SETTINGS", self.accent)
        self.center_text(top + 1, "-" * 28, self.accent)

        for index, (field, label) in enumerate(self.SETTINGS_FIELDS):
            value = str(settings[field]).capitalize()
            line = f"  {label:<14} < {value:^7} >  "
            style = self.highlight if index == selected else curses.A_NORMAL
            self.center_text(top + 3 + index * 2, line, style)

        self.center_text(top + 13, "* * * * *",
                         colors[settings["snake_color"]])
        self.center_text(
            top + 16, "UP/DOWN  Move    LEFT/RIGHT  Change", curses.A_DIM
        )
        self.center_text(top + 14, "ENTER  Save    Q  Cancel", curses.A_DIM)

    def edit_settings(self, settings):
        edited = settings.copy()
        selected = 0
        colors = game_colors()
        window_size = None

        while True:
            self.window.erase()
            rows, cols = self.window.getmaxyx()
            if rows < 20 or cols < 40:
                self.center_text(0, "Enlarge window or press Q")
            else:
                if window_size != (rows, cols):
                    window_size = (rows, cols)
                    limits = field_limits(rows, cols)
                    for field, limit in limits.items():
                        edited[field] = min(edited[field], limit)
                self._draw_settings(edited, selected, colors, rows)

            self.window.refresh()
            key = self.window.getch()
            if key in (ord("q"), ord("Q"), 27):
                return None
            if rows < 20 or cols < 40:
                continue
            if key in (10, 13, curses.KEY_ENTER):
                return edited
            if key in (curses.KEY_UP, curses.KEY_DOWN):
                step = 1 if key == curses.KEY_DOWN else -1
                selected = (selected + step) % len(self.SETTINGS_FIELDS)
            elif key in (curses.KEY_LEFT, curses.KEY_RIGHT):
                field, _ = self.SETTINGS_FIELDS[selected]
                options = OPTIONS[field]
                step = 1 if key == curses.KEY_RIGHT else -1
                if field == "snake_color":
                    index = options.index(edited[field]) + step
                    edited[field] = options[index % len(options)]
                else:
                    value = edited[field] + step
                    if value in options and (field not in limits or value <= limits[field]):
                        edited[field] = value

    def show_message(self, title, message):
        while True:
            self.window.erase()
            rows, _ = self.window.getmaxyx()
            middle = rows // 2
            self.center_text(middle - 2, title, self.accent)
            self.center_text(middle, message)
            self.center_text(
                middle + 2, "Press any key to return", curses.A_DIM)
            self.window.refresh()
            if self.window.getch() != curses.KEY_RESIZE:
                return
