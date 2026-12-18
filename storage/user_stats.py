import json
from collections import Counter
from pathlib import Path

STATS_PATH = Path(__file__).resolve().parent.parent / "user_stats.json"
APPLE_TYPES = ("standart", "rare", "superrare", "epic", "legendary")


def load_stats() -> dict:
    """Загружает рекорд и счётчики яблок по типам."""
    try:
        with STATS_PATH.open(encoding="utf-8") as file:
            stats = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        stats = {}

    stats.setdefault("best_score", 0)
    stats.setdefault("total_apples", 0)
    counts = stats.setdefault("apples_by_type", {})
    for apple_type in APPLE_TYPES:
        counts.setdefault(apple_type, 0)
    return stats


def save_game_stats(score: int, apples_eaten: dict[str, int]) -> None:
    """Обновляет рекорд и счётчики яблок по итогам партии."""
    stats = load_stats()
    stats["best_score"] = max(stats["best_score"], score)

    totals = Counter(stats["apples_by_type"])
    totals.update(apples_eaten)
    stats["apples_by_type"] = totals
    stats["total_apples"] = totals.total()

    temp_path = STATS_PATH.with_suffix(".json.tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(stats, file, indent=4)
    temp_path.replace(STATS_PATH)
