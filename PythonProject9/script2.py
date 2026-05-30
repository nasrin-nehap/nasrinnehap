class Grandparent:
    def method1(self):
        print("Grandparent")

class Parent(Grandparent):
    def method2(self):
        print("Parent")

class Child(Parent):
    def method3(self):
        print("Child")

obj = Child()
obj.method1()
obj.method2()
obj.method3()