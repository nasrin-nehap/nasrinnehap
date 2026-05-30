class flower:
    def method1(self):
        print("flower")

class rose(flower):
    def method2(self):
        print("rose")

class jasmine(flower):
    def method3(self):
        print("jasmine")

obj1 = rose()
obj2 = jasmine()


obj1.method1()
obj1.method2()
obj2.method3()