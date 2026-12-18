import random
from models.apples import StandartApple, RareApple, SuperRareApple, EpicApple, LegendaryApple, Apple


def get_free_pos(occupied, width, height):
    """Возвращает координаты случайной свободной клетки или None."""
    free_cells = [
        (x, y)
        for y in range(height)
        for x in range(width)
        if (x, y) not in occupied
    ]

    if not free_cells:
        return None

    return random.choice(free_cells)


def spawn_apples(width, height, occupied, count=1,) -> list[Apple]:
    """Создаёт яблоки и отмечает занятые ими клетки в occupied."""
    apples: list[Apple] = []
    for _ in range(count):
        position = get_free_pos(occupied, width, height)
        if position is None:
            return []
        apple_chance = random.randint(1, 100)
        x, y = position
        occupied.add(position)
        if apple_chance <= 60:
            apple = StandartApple(x, y)
        elif apple_chance <= 85:
            apple = RareApple(x, y)
        elif apple_chance <= 95:
            apple = SuperRareApple(x, y)
        elif apple_chance <= 99:
            apple = EpicApple(x, y)
        else:
            apple = LegendaryApple(x, y)

        apples.append(apple)
    return apples
