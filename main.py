import curses

from ui.menu import MainMenu
from ui.game_screen import field_limits, show_game
from engine.game import Game
from storage.user_settings import load_settings, save_settings
from storage.user_stats import load_stats, save_game_stats


def main(screen):
    """Открывает меню и сохраняет результаты каждой партии."""
    menu = MainMenu(screen)
    settings = load_settings()

    while True:
        selected = menu.start()

        match selected:
            case 0:
                limits = field_limits(*screen.getmaxyx())
                game = Game(
                    min(settings["width"], limits["width"]),
                    min(settings["height"], limits["height"]),
                    settings["initial_apple_count"],
                )
                show_game(screen, game,
                          settings["snake_color"], settings["move_interval"])
                save_game_stats(game.score, game.apples_eaten)
            case 1:
                edited = menu.edit_settings(settings)
                if edited is not None:
                    save_settings(edited)
                    settings = edited
            case 2:
                menu.show_stats(load_stats())
            case 3:
                return


if __name__ == "__main__":
    curses.wrapper(main)
