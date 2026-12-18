from .apple import Apple


class LegendaryApple(Apple):
    _power = 5
    _type = 'legendary'
    _color = 'yellow'

    def __init__(self, x, y):
        """Создаёт легендарное яблоко в заданной клетке."""
        super().__init__(x, y)
