import lib.polar as polar

def clamp(v, vmin, vmax):
    return min(max(v, vmin), vmax)


class Opponent:
    def __init__(self, waypoints):
        self._wps = waypoints
        self._i = 1                      # prossimo waypoint da raggiungere
        self._x, self._y = waypoints[0]   # parte dal primo punto (centro)
        self._speed = 0
        self._angle = 0
        self._rot = 90 / 8         # gradi per passo
        self._max_speed = 6

        self.giri_totali = 0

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

        self._speed = clamp(self._speed, 0, self._max_speed)
        self._x, self._y = polar.move_around(pos, self._speed,self._angle * self._rot)
            
    def pos(self):
        return self._x, self._y
    
    def sprite(self):
        sprite_y, sprite_x = divmod(-self._angle % 32, 8)
        sprite_y += 4           # macchina rossa
        return (sprite_x * 16, sprite_y * 16, 16, 16)

import lib.g2d as g2d
import arena


