from .apple import Apple


class EpicApple(Apple):
    _power = 4
    _type = 'epic'
    _color = 'cyan'

    def __init__(self, x, y):
        """Создаёт эпическое яблоко в заданной клетке."""
        super().__init__(x, y)
