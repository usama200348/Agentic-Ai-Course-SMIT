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



class vehicle:
    def __init__(self,model,brand,doors):
        self.model = model
        self.brand = brand
        self.__doors = doors #This Is a private Variable

    def __vaildate(self,doors):
        if doors < 2:
            raise ValueError('No Car Has Less THan 2 Doors')

    def describe(self):
        self.__vaildate(self.__doors)
        print(f'This {self.brand} car has {self.__doors} and has {self.model}')


v = vehicle(2020,'Toyota',4)
# v.__vaildate(1)
v.describe()