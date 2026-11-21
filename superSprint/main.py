import lib.g2d as g2d
import car,arena,oppenet
from datetime import datetime

_arena = arena.Arena()
car1 = car.Car((_arena.checkPoint[0])) 
oppenet1 = oppenet.Opponent(_arena.checkPoint)

START = datetime.now()
GIRI = 1
finished = False
final_time = None
current_map = 0

def tick():

    global finished, final_time

    g2d.clear_canvas()
    _arena.draw_map()
    _arena.draw_checkPoint()
    
    if not finished:   
        car1.move(g2d.current_keys())
        oppenet1.move()

    x,y = car1.pos()
    
    sx, sy, sw, sh = car1.sprite()
    g2d.draw_image("super-sprint.png", car1.pos(), (sx, sy), (sw, sh))

    ox,oy,ow,oh = oppenet1.sprite()
    g2d.draw_image("super-sprint.png", oppenet1.pos(), (ox, oy), (ow, oh))

    _arena.draw_tunnels(_arena.i_checkPoint)   # tunnel attivo per il giocatore
    _arena.draw_tunnels(oppenet1._i)           # tunnel attivo per l'avversario 


    if not finished:
        _arena.check_checkPoint(car1.pos())
        if not _arena.is_road(x,y):
            car1.newPos(_arena.get_checkPoint())        #checkpoint

        if _arena.giri_totali == GIRI:
            finished = True
            final_time = datetime.now() - START 

    g2d.set_color((0, 0, 0))
    if not finished:
        tempo = (datetime.now() - START).total_seconds()
        g2d.draw_text(f"Giro {_arena.giri_totali + 1}/{GIRI}   {tempo:.2f}s",(80, 10), 14)
        g2d.draw_text(f"Giro avversario {oppenet1.giri_totali + 1}/{GIRI}   {tempo:.2f}s",(400, 10), 14)
    else:
        secondi = final_time.total_seconds()
        g2d.set_color((0, 0, 0))
        g2d.draw_rect((120, 150), (272, 100))
        g2d.set_color((255, 255, 0))
        g2d.draw_text("GARA FINITA!", (256, 185), 28)
        g2d.draw_text(f"Tempo: {secondi:.2f}s", (256, 220), 22)
        g2d.draw_text("Spazio: riprova   N: prossima mappa", (256, 245), 12)

        if "Spacebar" in g2d.current_keys():
            restart()

        elif "n" in g2d.current_keys():
            load_map(current_map + 1)

def restart():
    global car1, oppenet1, _arena, START, finished, final_time,current_map
    _arena = arena.Arena(current_map)
    car1 = car.Car(_arena.checkPoint[-1])
    oppenet1 = oppenet.Opponent(_arena.checkPoint)
    START = datetime.now()
    finished = False
    final_time = None

def load_map(n):
    global current_map, _arena, car1, oppenet1, START, finished, final_time, exploding
    current_map = n % 7

    _arena = arena.Arena(current_map)

    car1 = car.Car(_arena.checkPoint[0])
    oppenet1 = oppenet.Opponent(_arena.checkPoint)
    
    START = datetime.now()
    finished = False
    final_time = None
    
g2d.init_canvas((_arena.MAP_W, _arena.VIEW_H), _arena.SCALE)

g2d.main_loop(tick)