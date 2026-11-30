class Employee:
    def __init__(self):
        self.eid = int(input("Enter ID: "))
        self.ename = input("Enter Name: ")
        self.__salary = int(input("Enter Salary: "))

    def get_salary(self):
        return self.__salary

    def set_salary(self):
        new_salary = int(input("Enter new salary:"))
        if new_salary > 0:
            self.__salary = new_salary
            print("New Salary is:",new_salary)
            
        else:
            print("Invalid Amount")

    def display(self):
        print("ID: ",self.eid)
        print("Name: ",self.ename)
        print("Salary:", self.__salary)

e = Employee()
e.display()
print("Current Salary:", e.get_salary())
e.set_salary()