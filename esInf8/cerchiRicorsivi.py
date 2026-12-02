import g2d

def rec_ricles(p,r):
    x,y = p
    if r <= 5:
        return
    g2d.draw_circle((x,y),r)

    new_r = (r * (2 ** (1/2) -1))

    rec_ricles((x+r,y+r), new_r)
    rec_ricles((x+r,y-r), new_r)
    rec_ricles((x-r,y+r), new_r)
    rec_ricles((x-r,y-r), new_r)

g2d.init_canvas((500,500))
rec_ricles((250,250), 100)
g2d.main_loop()

