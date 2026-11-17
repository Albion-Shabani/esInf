import lib.g2d as g2d
l = []

def tick():
    global l
    g2d.draw_image("./image/super-sprint-bg.png", (0, 0), (0, 64), (512,416))
    if g2d.mouse_clicked():
        l.append(g2d.mouse_pos())
        print(l)

g2d.init_canvas((512,416), 2.5)


g2d.main_loop(tick)