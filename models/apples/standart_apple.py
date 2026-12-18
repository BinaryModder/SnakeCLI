from .apple import Apple


class StandartApple(Apple):
    _power = 1
    _type = 'standart'
    _color = 'red'

    def __init__(self, x, y):
        """Создаёт обычное яблоко в заданной клетке."""
        super().__init__(x, y)
