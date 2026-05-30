class Collage:
    def __init__(self):
        print("parent constructor")

    def method1(self):
         print("parent class")


class Student(Collage):

    def __init__(self):
        super().__init__()
        print("child constructor")

    def method2(self):
        print("child class")



obj=Student()
obj.method1()
obj.method2()