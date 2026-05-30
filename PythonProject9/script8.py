class Account:
    def __init__(self,name,branch_code,balance):
        self.name = name
        self._branch_code = branch_code
        self.__balance = balance

    def deposit(self,amount):
        self.__balance += amount