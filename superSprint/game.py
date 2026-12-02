from datetime import datetime
import lib.g2d as g2d
from arena import Arena,TOTAL_MAP
from car import Car
from opponent import Opponent

MAX_GIRI = 3

class Game:
    def __init__(self):
        self._map = 0
        self._start_race()

    def _start_race(self):
        self._arena = Arena(self._map)
        self._car = Car(self._arena.checkPoint[0])
        self._opponent = Opponent(self._arena.checkPoint)
    
        self._start = datetime.now()
        self.giri = MAX_GIRI

        self.finished = False 
        self.player_finished = False

        self._final_time = None
        self._final_time_opponent = None
    
    def width(self):
        return self._arena.MAP_W
    
    def height(self):
        return self._arena.MAP_H

    def scale(self):
        return self._arena.SCALE
    
    def restart(self):
        self._start_race()

    def next_map(self):
        self._map = (self._map + 1) % TOTAL_MAP
        self._start_race()
    
    def winner(self):
        if self._final_time_opponent is None:
            return True

        return self._final_time < self._final_time_opponent
    
    def tick(self):
        g2d.clear_canvas()
        self._arena.draw_map()
        self._arena.draw_checkPoint()

        if not self.player_finished:
            self._car.move(g2d.current_keys())

        if self._opponent.giri_totali < self.giri:
            self._opponent.move()

            if self._opponent.giri_totali == self.giri:
                self._final_time_opponent = (datetime.now() - self._start).total_seconds()

        sx, sy, sw, sh = self._car.sprite()
        g2d.draw_image("./image/super-sprint.png", self._car.pos(), (sx, sy), (sw, sh))
    
        ox,oy,ow,oh = self._opponent.sprite(y=4)
        g2d.draw_image("./image/super-sprint.png", self._opponent.pos(), (ox, oy), (ow, oh))

        self._arena.draw_tunnels(self._arena.get_i_checkPoint())   # tunnel attivo per il giocatore
        self._arena.draw_tunnels(self._opponent.get_i())           # tunnel attivo per l'avversario 

        if not self.finished:
            self._arena.check_checkPoint(self._car.center())   # controliamo se la macchina ha preso il check point
            if not self._arena.is_road(self._car.center()):
                self._car.respawn(self._arena.get_checkPoint(),self._arena.get_checkPoint(1))        
    
            if self._arena.giri_totali == self.giri and not self.player_finished:
                self.player_finished = True
                self._final_time = (datetime.now() - self._start).total_seconds()

        g2d.set_color((0, 0, 0))

        if self._final_time is not None and self._final_time_opponent is not None:
            self.finished = True

        if not self.finished:
            tempo = (datetime.now() - self._start).total_seconds()
            tempo_giocatore = tempo if self._final_time is None else self._final_time
            tempo_avversario = tempo if self._final_time_opponent is None else self._final_time_opponent
            giro_giocatore = min(self._arena.giri_totali + 1, self.giri)
            giro_avversario = min(self._opponent.giri_totali + 1, self.giri)
            g2d.draw_text(f"Giro {giro_giocatore}/{self.giri}   {tempo_giocatore:.2f}s",(80, 10), 14)
            g2d.draw_text(f"Giro avversario {giro_avversario}/{self.giri}   {tempo_avversario:.2f}s",(400, 10), 14)
       
        else:
            g2d.set_color((0, 0, 0))
            g2d.draw_rect((120, 150), (272, 100))
            g2d.set_color((255, 255, 0))
            g2d.draw_text("GARA FINITA!", (256, 185), 28)
            g2d.draw_text(f"Tempo: {self._final_time:.2f}s\nTempo avversario: {self._final_time_opponent:.2f}", (256, 220), 22)
            g2d.draw_text("Spazio: riprova   N: prossima mappa", (256, 245), 12)

            if self.winner():
                g2d.set_color((0, 180, 0))
                g2d.draw_text("HAI VINTO!", (256, 265), 24)
            else:
                g2d.set_color((255, 0, 0))
                g2d.draw_text("HAI PERSO! HA VINTO L'AVVERSARIO!", (256, 265), 18)

            if "Spacebar" in g2d.current_keys():
                self.restart()
    
            elif "n" in g2d.current_keys():
                self.next_map()