class Student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def method1(self):
        print(self.name)

    @classmethod
    def cls_method(cls):
        cls.school_name="BMH"
        print(cls.school_name)

    @staticmethod
    def add(a,b):
        print(a+b)

obj=Student("abc",85)
obj.method1()
Student.cls_method()
Student.add(34,67)