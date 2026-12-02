import lib.polar as polar 
from actor import Actor

MAX_SPEED = 6

class Car(Actor):
    def __init__(self, pos):
        super().__init__()
        self._x, self._y = pos
        self._max_speed = MAX_SPEED

    def move(self, keys):
        if "ArrowRight" in keys and "ArrowLeft" not in keys:
            self._angle += 1
            self._speed -= 0.6
        if "ArrowLeft" in keys and "ArrowRight" not in keys:
            self._angle -= 1
            self._speed -= 0.6
        self._angle %= 32

        # velocità
        if "ArrowUp" in keys:
            self._speed += 0.3      # accelera
        elif "ArrowDown" in keys:
            self._speed -= 0.6      # frena
        else:
            self._speed -= 0.15     # attrito

        self._speed = self.clamp(self._speed, 0, self._max_speed)

        self._x, self._y = polar.move_around((self._x, self._y),self._speed,self._angle * self._rot)

    def respawn(self,point,target):        #la macchina e andata fuori pista e vera messe nell'ultimo checkpoint preso
        self._speed = 0

        _, want = polar.to_polar(polar.vector(point, target))

        self._x, self._y = point
        self._angle = round(want / self._rot) % 32
