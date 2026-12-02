import g2d

def draw_square(center, side):
    x = center[0] - side / 2
    y = center[1] - side / 2
    g2d.draw_rect((x, y), (side, side))

def rec_squares(p,s,depth, skipdir):
    if depth == 0:
        return
    draw_square(p,s)

    new_s = s / 2
    new_depth = depth -1
    
    new_p = (p[0], p[1]+s/2 + new_s/2)
    rec_squares(new_p,new_s,new_depth,skipdir)
    new_p = (p[0], p[1]-s/2 - new_s/2)
    rec_squares(new_p,new_s,new_depth,skipdir)
    new_p = (p[0]-s/2 - new_s/2, p[1])
    rec_squares(new_p,new_s,new_depth,skipdir)
    new_p = (p[0]+s/2 + new_s/2, p[1])
    rec_squares(new_p,new_s,new_depth,skipdir)

    


g2d.init_canvas((400,400),2)
rec_squares((200,200), 120, 4, 0)
g2d.main_loop()

