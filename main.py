import curses

from ui.menu import MainMenu
from ui.game_screen import show_game
from engine.game import Game


def main(screen):
    menu = MainMenu(screen)

    while True:
        selected = menu.start()

        match selected:
            case 0:
                game = Game(30, 30)
                show_game(screen, game)
            case 1:
                menu.show_message("SETTINGS", "Settings are coming soon.")
            case 2:
                return


if __name__ == "__main__":
    curses.wrapper(main)
