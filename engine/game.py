from collections import Counter

from models.snake import Snake
from models.apples import Apple

from .apple_spawner import spawn_apples


class Game:
    def __init__(self, width=30, height=15, initial_apple_count=1):
        """Создаёт поле со змейкой в центре и размещает яблоки."""
        self.width = width
        self.height = height
        self.snake = Snake(width // 2, height // 2)

        self.score = 0
        self.apples_eaten: Counter[str] = Counter()

        self.apples: list[Apple] = []

        self.add_apple(initial_apple_count)

        self.is_over = False

    def tick(self):
        """Выполняет ход, проверяет столкновения и начисляет очки."""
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
            return

        apple_ate = False

        for index, apple in enumerate(self.apples):
            if apple.coordinates == next_head:
                self.snake.grow(apple.power)
                self.score += apple.power
                self.apples_eaten[apple.type] += 1

                del self.apples[index]
                apple_ate = True
                break

        self.snake.move()

        if apple_ate:
            self.add_apple()

    def add_apple(self, count=1):
        """Добавляет яблоки на поле, если для всех хватает места."""
        occupied = set(self.snake.body)
        occupied.update(apple.coordinates for apple in self.apples)
        apples = spawn_apples(self.width, self.height, occupied, count)
        for apple in apples:
            self.apples.append(apple)
