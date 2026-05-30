from abc import ABC, abstractmethod


class College(ABC):

    @abstractmethod
    def department(self):
        pass

    @abstractmethod
    def teachers(self):
        pass

class Student(College):

    def department(self):
        print("department")

    def teachers(self):
        print("teachers")

    def demo(self):
        print("demo")

obj=Student()
obj.teachers()
obj.department()
obj.demo()
