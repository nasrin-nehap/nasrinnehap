
class College:

    def __init__(self,name,mark):
        self.name=name
        self.__mark=mark

    def disply(self):
        print(self.name)

    def get_data (self):
        return self.__mark

    def set_data(self):
        self.__mark=95


obj=College("anu",85)
obj.disply()
print(obj.get_data())
obj.set_data()
print(obj.get_data())