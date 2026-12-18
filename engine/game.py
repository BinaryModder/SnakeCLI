
from models.snake import Snake
from models.apples import Apple, RareApple, StandartApple, SuperRareApple, EpicApple, LegendaryApple

import random


class Game:
    def __init__(self, width=30, height=15):
        self.width = width
        self.height = height
        self.snake = Snake(width // 2, height // 2)

        self.score = 0

        self.apples: list[Apple] = []

        self.add_apple()

        self.is_over = False

    def tick(self):
        if self.is_over:
            return

        x, y = self.snake.head
        dx, dy = self.snake.direction

        next_head = (x + dx, y + dy)
        if next_head in set(self.snake.body):
            self.is_over = True

        if len(self.apples) != 0:
            for i in range(len(self.apples)):
                if (self.apples[i].coordinates == next_head):
                    self.snake.grow(self.apples[i].power)
                    self.score += self.apples[i].power

                    del self.apples[i]
                    self.add_apple()
                    break
        self.snake.move()

        if not (0 <= x < self.width and 0 <= y < self.height):
            self.is_over = True

    def add_apple(self):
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
