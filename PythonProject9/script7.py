
class Account:
    def __init__(self, name, branch_code, balance):
        self.name = name
        self._branch_code = branch_code
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("deposited amount:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("withdraw amount:", amount)
        else:
            print("insufficient balance")

    def show_balance(self):
        print("account balance:", self.__balance)


class SavingsAccount(Account):
    def display_branch(self):
        print("branch code:", self._branch_code)



obj = SavingsAccount("anu", "BR12", 25000)
print("accountholder name:", obj.name)
obj.name = "anny"
print("Modified Name:", obj.name)
obj.display_branch()
obj.deposit(5000)
obj.withdraw(3000)
obj.show_balance()