class Employee:
    def __init__(self, name, basic):
        self.name = name
        self.basic = basic

    def calculate_salary(self):
        allowance = 0.2 * self.basic
        total = self.basic + allowance
        print("Final Salary:", total)


name = input("Enter Name: ")
basic = float(input("Enter Basic Salary: "))

e = Employee(name, basic)
e.calculate_salary()
