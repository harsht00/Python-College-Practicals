class Employee:
    def __init__(self, salary):
        self.__salary = 0
        self.set_salary(salary)
    def get_salary(self):
        return self.__salary
    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Salary cannot be negative")

e = Employee(30000)
print(e.get_salary())
e.set_salary(-1000)
print(e.get_salary())
