class Employee:
    def __init__(self):
        self.Emp_id = int(input("Enter ID:"))
        self.Emp_name = input("Enter Employee Name:")

    def display_Emp(self):
        print("Employe ID: ",self.Emp_id)
        print("Employee Name: ",self.Emp_name)

class Manager(Employee):
    def __init__(self):
        super().__init__()
        self.Dept = input("Enter Department name: ")
        self.Salary = int(input("Enter Salary: "))

    def display(self):
        print("Department: ",self.Dept)
        print("Salary: ",self.Salary)

m = Manager()
m.display_Emp()
m.display()
