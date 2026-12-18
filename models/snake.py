class Snake:
    def __init__(self, x, y):
        """Создаёт змейку из одного сегмента с направлением вправо."""
        self.body = [(x, y)]
        self.direction = (1, 0)
        self.pending_grow = 0

    @property
    def head(self):
        """Координаты головы змейки в формате (x, y)."""
        return self.body[0]

    def change_direction(self, dx, dy):
        """Меняет направление, исключая разворот на 180 градусов."""
        if (dx, dy) not in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            return

        current_dx, current_dy = self.direction

        if (dx, dy) == (-current_dx, -current_dy):
            return

        self.direction = (dx, dy)

    def move(self):
        """Сдвигает змейку на клетку, сохраняя хвост при росте."""
        x, y = self.head
        dx, dy = self.direction

        self.body.insert(0, (x + dx, y + dy))

        if self.pending_grow > 0:
            self.pending_grow -= 1
        else:
            self.body.pop()

    def grow(self, amount):
        """Увеличивает число оставшихся ходов с ростом змейки."""
        self.pending_grow += amount
