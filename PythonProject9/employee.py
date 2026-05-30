class Employee:
    company = "FUTURA COMPANY"


    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


    @staticmethod
    def bonus(salary):
        return salary * 5


    def display(self):
        bonus_amount = Employee.bonus(self.salary)
        print("Company:", Employee.company)
        print("Employee Name:", self.name)
        print("Salary:", self.salary)
        print("Bonus:", bonus_amount)



emp1 = Employee("neha", 30000)
emp2 = Employee("sandra", 15000)


emp1.display()
print()
emp2.display()