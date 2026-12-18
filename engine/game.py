import random
from collections import Counter

from models.snake import Snake
from models.apples import Apple, RareApple, StandartApple, SuperRareApple, EpicApple, LegendaryApple


class Game:
    def __init__(self, width=30, height=15, initial_apple_count=1):
        self.width = width
        self.height = height
        self.snake = Snake(width // 2, height // 2)

        self.score = 0
        self.apples_eaten: Counter[str] = Counter()

        self.apples: list[Apple] = []

        self.add_apple(initial_apple_count)

        self.is_over = False

    def tick(self):
        if self.is_over:
            return

        x, y = self.snake.head
        dx, dy = self.snake.direction

        next_x, next_y = x + dx, y + dy
        if not (0 <= next_x < self.width and 0 <= next_y < self.height):
            self.is_over = True
            return

        next_head = (next_x, next_y)
        if next_head in set(self.snake.body):
            self.is_over = True

        for index, apple in enumerate(self.apples):
            if apple.coordinates == next_head:
                self.snake.grow(apple.power)
                self.score += apple.power
                self.apples_eaten[apple.type] += 1

                del self.apples[index]
                self.add_apple()
                break

        self.snake.move()

    def add_apple(self, count=1):
        for _ in range(count):
            position = self._get_free_position()
            if position is None:
                return None
            apple_chance = random.randint(1, 100)
            x, y = position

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

            self.apples.append(apple)

    def _get_free_position(self):
        occupied = set(self.snake.body)
        occupied.update(apple.coordinates for apple in self.apples)

        free_cells = [
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
            if (x, y) not in occupied
        ]

        if not free_cells:
            return None

        return random.choice(free_cells)
