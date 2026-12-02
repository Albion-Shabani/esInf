def find_border(board,x,y,area=None,border0=None):
    if area is None:
        area = []

    if border0 is None:
        border0 = []

    sopra = sotto = destra = sinistra = None
    if (x,y) in area:
        return
    area.append((x,y))
    if x != 0:
        sopra = board[x-1][y]
        if sopra == 0 and (x-1,y) not in border0:
            border0.append((x-1,y))
        if sopra == 1 and (x-1,y) not in area:
            find_border(board,x-1,y,area,border0)

    if x != len(board)-1:
        sotto = board[x+1][y]
        if sotto == 0 and (x+1,y) not in border0:
            border0.append((x+1,y))
        if sotto == 1 and (x+1,y) not in area:
            find_border(board,x+1,y,area,border0)

    if y != 0:
        sinistra = board[x][y-1]
        if sinistra == 0 and (x,y-1) not in border0:
            border0.append((x,y-1))
        if sinistra == 1 and (x,y-1) not in area:
            find_border(board,x,y-1,area,border0)

    if y != len(board[x])-1:
        destra = board[x][y+1]
        if destra == 0 and (x,y+1) not in border0:
            border0.append((x,y+1))
        if destra == 1 and (x,y+1) not in area:
            find_border(board,x,y+1,area,border0)



map = []
with open("./esInf10/file.CSV", "r") as file:
    for riga in file:
        col = riga.strip().split(",")
        map.append([int(i) for i in col])

print(find_border(map,1,1))

