M =[[-1, -1, 0, 2, 0, 0],
    [-1, -1, 0, 0, 0, 2],
    [0, 2, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 3, 0],
    [0, 0, 0, 7, 0, 0]]


class BoardGame():
    def __init__(self):
        self.matrix = M

    def play(self, point):
        x,y = point
        value = self.matrix[x][y]
        if value in [0, -1,-2]:
            return False
        return True

    def black_2x2(self,x=0, y=0):

        for i in range(len(self.matrix)-1):
            for j in range(len(self.matrix)-1):
                if self.matrix[i][j] == -1:
                    if self.matrix[i][j+1] == self.matrix[i+1][j] == self.matrix[i+1][j+1] == -1:
                        return True 


        return False

    def finished(self):
        pass

    def get_value(self,x,y):
        return self.matrix[x][y]


b = BoardGame()
print(b.black_2x2())