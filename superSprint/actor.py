SPRITE_SIZE = 16

class Actor:
    def __init__(self):
        self._x = 0
        self._y = 0
        self._speed = 0
        self._angle = 0
        self._rot = 90 / 8       

    def pos(self):
        return self._x, self._y

    def sprite(self, x=0, y = 0):
        sprite_y, sprite_x = divmod(-self._angle % 32, 8)
        sprite_x += x
        sprite_y += y
        return (sprite_x * SPRITE_SIZE, sprite_y * SPRITE_SIZE, SPRITE_SIZE, SPRITE_SIZE)

    def clamp(self,value, vmin, vmax):
        return min(max(value, vmin), vmax)

    def center(self):
        half = SPRITE_SIZE / 2
        return self._x + half, self._y + half
