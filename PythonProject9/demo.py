
class Student:
    school_name="AWH"

    def __init__(self,name,mark,):
        self.name=name
        self.mark=mark

        def method1(self):
            print("hello",self.name,self.mark)

    def method1(self):
        print("hello",self.name,self.mark)


obj=Student("abc",85)
obj.method1()
obj.method1()
obj1=Student("xyz",95)
obj1.method1()