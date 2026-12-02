import math

class Fastsin():
    def __init__(self):
        self.values = [math.sin(math.radians(i)) for i in range(360)]

    def eval(self,x:float):
        x %= 360
        i = int(x)
        f = x -i 
        j = (i+1) %360
        return (1-f) * self.values[i] + f*self.values[j]