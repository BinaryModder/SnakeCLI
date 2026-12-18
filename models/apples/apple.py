class Apple:
    _power = 0
    _type = 'none'
    _color = 'none'

    def __init__(self, x, y):
        self.x = x
        self.y = y

    @property
    def coordinates(self):
        return self.x, self.y

    @property
    def power(self):
        return self._power

    @property
    def type(self):
        return self._type

    @property
    def color(self):
        return self._color
