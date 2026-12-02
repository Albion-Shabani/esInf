import g2d

def inscribed(pts, i):
    if i == 0:
        return
    g2d.set_color((20*i, 0,255-20*i))
    g2d.draw_polygon(pts)

    new_pts = []

    for j in range(len(pts)):
        p = pts[j]
        next_p = pts[(j+1) % len(pts)]

        x = p[0] + 1/5 * (next_p[0] - p[0])
        y = p[1] + 1/5 * (next_p[1] - p[1])

        new_pts.append((x, y))
    
    return inscribed(new_pts, i-1)

g2d.init_canvas((500,500))
pts = [
    (0, 0),     
    (500, 0),   
    (500, 500), 
    (0, 500)    
]
inscribed(pts,12)
g2d.main_loop()