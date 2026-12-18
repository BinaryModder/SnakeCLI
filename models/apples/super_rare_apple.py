from .apple import Apple


class SuperRareApple(Apple):
    _power = 3
    _type = 'superrare'
    _color = 'blue'

    def __init__(self, x, y):
        super().__init__(x, y)
