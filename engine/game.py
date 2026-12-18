
from models.snake import Snake
from models.apples import Apple
from models.apples import StandartApple
from models.apples import RareApple


class Game:
    def __init__(self, width=30, height=15):
        self.width = width
        self.height = height
        self.snake = Snake(width // 2, height // 2)

        self.score = 0

        self.apples: list[Apple] = []

        self.apples.append(StandartApple(width//2, height//3))
        self.apples.append(RareApple(width//3, height//3))

        self.is_over = False

    def tick(self):
        if self.is_over:
            return

        x, y = self.snake.head
        dx, dy = self.snake.direction

        if len(self.apples) != 0:
            next_head = (x + dx, y + dy)
            for i in range(len(self.apples)):
                if (self.apples[i].coordinates == next_head):
                    for _ in range(self.apples[i].power):
                        self.snake.grow()
                    self.score += self.apples[i].power

                    del self.apples[i]
                    break
        self.snake.move()

        if not (0 <= x < self.width and 0 <= y < self.height):
            self.is_over = True
