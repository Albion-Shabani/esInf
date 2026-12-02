import g2d
import BoardGame

b = BoardGame.BoardGame()

CELL = 100
N = 6

M =[[None, None, None, 2, None, None],
    [None, None, None, None, None, 2],
    [None, 2, None, None, None, None],
    [None, None, None, None, None, None],
    [None, None, None, None, 3, None],
    [None, None, None, 7, None, None]]

def draw_cell(i,j):
    if  M[i][j] == -1:
        g2d.set_color((0,0,0))
        g2d.draw_rect((j*100,i*100),(100,100))
    else:
        g2d.set_color((0,0,0),1)
        g2d.draw_rect((j*100,i*100),(100,100))
    if M[i][j] not in [-1,None]:
        g2d.draw_text(str(M[i][j]), (j*100+50,i*100+50), 50)

def cell_at(pos):
    x, y = pos
    r, c = int(y // CELL), int(x // CELL)
    if 0 <= r < N and 0 <= c < N:
        return r, c
    return None

def tick():
    g2d.clear_canvas()

    for i in range(N):
        for j in range(N):
            draw_cell(i,j)

    if g2d.mouse_clicked():
        pos = cell_at(g2d.mouse_pos())
        if pos is not None:
            M[pos[0]][pos[1]] = -1
    


g2d.init_canvas((600,600))
g2d.main_loop(tick)