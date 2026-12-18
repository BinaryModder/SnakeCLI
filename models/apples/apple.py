class Apple:
    _power = 0
    _type = 'none'
    _color = 'none'

    def __init__(self, x, y):
        """Задаёт положение яблока на поле."""
        self.x = x
        self.y = y

    @property
    def coordinates(self):
        """Координаты яблока в формате (x, y)."""
        return self.x, self.y

    @property
    def power(self):
        """Число очков и сегментов за съеденное яблоко."""
        return self._power

    @property
    def type(self):
        """Название типа яблока для статистики."""
        return self._type

    @property
    def color(self):
        """Название цвета яблока для отрисовки."""
        return self._color
