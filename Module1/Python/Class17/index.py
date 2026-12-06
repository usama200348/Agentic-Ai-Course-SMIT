# Encapsulation
# What is Encapsulation
# Encapsulation is a securtiy level so our variable are secure in multiple classes 


class person():
    def __init__(self,name,age,gender) -> None:
        self.name = name
        self.__age = age #Private Variable __are encapsulate
        self.__gender = gender
    def describe(self):
        print(f'{self.name} Age is {self.__age}')
    def get_age(self):
        return self.__age

p = person('Usama',23,'Male')
print(p.name)
# print(p.__age) #This is a prive variable soo that's why it is given an error only accessible in class only
# printing the age inside the class
print(p.get_age())
p.describe()



