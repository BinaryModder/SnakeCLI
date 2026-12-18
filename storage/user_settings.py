import json
from pathlib import Path

SETTINGS_PATH = Path(__file__).resolve().parent.parent / "user_settings.json"
DEFAULT_SETTINGS = {"width": 30, "height": 30,
                    "snake_color": "green",
                    "move_interval": 15, "initial_apple_count": 1}
SNAKE_COLORS = ("green", "cyan", "blue", "red", "yellow", "magenta", "white")
OPTIONS = {
    "width": range(10, 101),
    "height": range(5, 101),
    "move_interval": range(1, 100),
    "initial_apple_count": range(1, 100),
    "snake_color": SNAKE_COLORS,
}


def load_settings() -> dict:
    """Загружает настройки и подставляет значения по умолчанию."""
    try:
        with SETTINGS_PATH.open(encoding="utf-8") as file:
            settings = json.load(file)
    except FileNotFoundError:
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS.copy()
    except (json.JSONDecodeError, UnicodeDecodeError):
        return DEFAULT_SETTINGS.copy()

    if not isinstance(settings, dict):
        return DEFAULT_SETTINGS.copy()
    for key, default in DEFAULT_SETTINGS.items():
        value = settings.get(key)
        if not isinstance(value, type(default)) or value not in OPTIONS[key]:
            settings[key] = default
    return settings


def save_settings(settings: dict) -> None:
    """Сохраняет настройки игры в JSON-файл."""
    temp_path = SETTINGS_PATH.with_suffix(".json.tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(settings, file, indent=4)
        file.write("\n")
    temp_path.replace(SETTINGS_PATH)
