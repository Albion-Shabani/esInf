import lib.polar as polar
from actor import Actor

MAX_SPEED = 3

class Opponent(Actor):
    def __init__(self, waypoints):
        super().__init__()
        self._wps = waypoints
        self._i = 1                      # prossimo waypoint da raggiungere
        self._x, self._y = waypoints[0]   # parte dal primo punto (centro)
        self._max_speed = MAX_SPEED
        self.giri_totali = 0

    def get_i(self):
        return self._i
    
    def move(self):
        target = self._wps[self._i]
        pos = (self._x, self._y)

        if polar.dist(pos,target) < 15:
            self._i = (self._i + 1) % len(self._wps)
            target = self._wps[self._i]

            if self._i == 1:
                self.giri_totali += 1

        _, want = polar.to_polar(polar.vector(pos, target))             #angolo per andare al target
        diff = polar.coterminal(want - self._angle * self._rot)

        if diff > self._rot:
            self._angle += 1
        elif diff < -self._rot:
            self._angle -= 1

        if abs(diff) < 60:
            self._speed += 0.2
        else:
            self._speed -= 0.4

        self._speed = self.clamp(self._speed, 0, self._max_speed)
        self._x, self._y = polar.move_around(pos, self._speed,self._angle * self._rot)
            