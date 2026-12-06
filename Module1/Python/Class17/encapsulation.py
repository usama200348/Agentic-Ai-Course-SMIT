# Setter Function Class
class shape:
    def __init__(self,name,sides):
        self.name = name
        self.__sides = sides

    def get_sides(self):
        return self.__sides
    def set_sides(self,sides):
        if sides !=1 and sides !=2:
            self.__sides = sides
        else:
            print("Side Can't Be 1 Or 2")   

s = shape('Triangle',3)
print(s.get_sides())

s.set_sides(2)
print(s.get_sides())