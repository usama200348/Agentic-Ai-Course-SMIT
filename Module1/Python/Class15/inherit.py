# inhert parent class property in child class


class person:
    def __init__(self,fname,lname):
        self.firstname = fname
        self.lastname = lname

    def print_name(self):
        print(f'Full Name Is{self.firstname} {self.lastname}')


class student(person):
    # parent constructor
    def __init__(self, fname, lname,grade):
         super().__init__(fname,lname)
         self.grade = grade
#   Not a parent constuctor
    # def __init__(self, fname, lname):
    #     print(fname)
    def grading(self):
        print(f'Grade Of  Student {self.firstname} is {self.grade}')

a = student(' Usama','Sohail','B+')
a.print_name()
a.grading()


class teacher(person):
    def __init__(self, fname, lname):
        super().__init__(fname, lname)
    def print_teacher_name(self):
        print(f'Full Name Is{self.firstname} {self.lastname}')


teacher = teacher('Uzair','Khan')
teacher.print_teacher_name()