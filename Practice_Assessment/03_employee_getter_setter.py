class Employee:
    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary

    def get_name(self):
        return self.__name

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary >= 10000:
            self.__salary = salary
        else:
            print("Salary must be at least 10000.")

employee = Employee("Rahul", 30000)
print(employee.get_name(), employee.get_salary())
employee.set_salary(35000)
print("Updated salary:", employee.get_salary())
employee.set_salary(5000)
