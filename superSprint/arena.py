import lib.g2d as g2d
import lib.polar as polar

TOTAL_MAP = 7

TUNNELS = {
    (4, 13): (272, 234, 358, 290),
    (4, 14): (144, 234, 228, 291),
    (6, 2): (357, 90, 419, 181),
}

class Arena():
    def __init__(self, n=0):
        self.MAP_W, self.MAP_H = 512, 480
        self.BAR = 64                  # altezza della striscia nera in alto
        self.VIEW_H = self.MAP_H - self.BAR      # 416
        self.SCALE = 2.5

        # per capire in quale mappa siamo
        row, col = divmod(n, 4)
        self.ox = col * (self.MAP_W)
        self.oy = row * (self.MAP_H)

        self.BG = g2d.load_image("./image/super-sprint-bg.png")
        self.bg_surf = g2d._loaded[self.BG]          # la Surface di pygame caricata da g2d
        self.checkPoint = None
        self.i_checkPoint = 1

        self.giri_totali = 0
        self.current_map = n
        
        self.set_up()

    def set_up(self):
        with open("config.txt", "r") as file:
            line = file.readlines()[self.current_map]
            l = [
                tuple(map(float, t.strip("\n ()").split(",")))
                for t in line.split("),")
            ]  
            self.checkPoint = l

    def draw_map(self):
        g2d.draw_image("./image/super-sprint-bg.png", (0, 0), (self.ox, self.oy+self.BAR), (self.MAP_W, self.VIEW_H))

    # funzione per le collizione 
    def is_road(self,point):
        x,y = point
        if self.in_tunnel(x, y):
            return True
        # True se il pixel (x, y) del canvas è asfalto
        x, y = int(x), int(y)
        if not (0 <= x < self.MAP_W and 0 <= y < self.VIEW_H):
            return False
        r, g, b = self.bg_surf.get_at((x+self.ox, y + self.oy + self.BAR))[:3]   # + BAR: salto la striscia nera
        return r == g == b and 80 <= r <= 200  

    def draw_checkPoint(self): 
        g2d.set_color((255,0,0))
        g2d.draw_circle((self.checkPoint[self.i_checkPoint]), 10)
    
    def get_checkPoint(self, next=0):
        return self.checkPoint[(self.i_checkPoint + next - 1) % len(self.checkPoint)]

    def get_i_checkPoint(self):
        return self.i_checkPoint

    def check_checkPoint(self, point):
        checkpoint = self.checkPoint[self.i_checkPoint]

        if polar.dist(point, checkpoint) < 20:
            if self.i_checkPoint == 0:
                self.giri_totali += 1
            self.i_checkPoint = (self.i_checkPoint + 1) % len(self.checkPoint)
            #print("Checkpoint preso!")

    def tunnel(self, idx):
        return TUNNELS.get((self.current_map, idx))

    def in_tunnel(self, x, y):
        t = self.tunnel(self.i_checkPoint)
        if not t:
            return False
        return t[0] <= x <= t[2] and t[1] <= y <= t[3]

    def draw_tunnels(self, idx):
        t = self.tunnel(idx)
        if t:
            g2d.draw_image("./image/super-sprint-bg.png", (t[0], t[1]),(self.ox + t[0], self.oy + self.BAR + t[1]),(t[2] - t[0], t[3] - t[1]))