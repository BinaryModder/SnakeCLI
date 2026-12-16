
from models.snake import Snake


class Game:
    def __init__(self, width=30, height=15):
        self.width = width
        self.height = height
        self.snake = Snake(width // 2, height // 2)
        self.is_over = False

    def tick(self):
        if self.is_over:
            return

        self.snake.move()
        x, y = self.snake.head

        if not (0 <= x < self.width and 0 <= y < self.height):
            self.is_over = True
