from .apple import Apple


class RareApple(Apple):
    _power = 2
    _type = 'rare'
    _color = 'green'

    def __init__(self, x, y):
        """Создаёт редкое яблоко в заданной клетке."""
        super().__init__(x, y)
