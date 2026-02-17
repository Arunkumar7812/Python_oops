class Student:
    def __init__(self, name, cgpa, year):
        self.name = name
        self.cgpa = cgpa
        self.year = year

    def check_eligibility(self):
        if self.cgpa >= 7 and self.year >= 3:
            print("Eligible for Placement")
        else:
            print("Not Eligible")


name = input("Enter Name: ")
cgpa = float(input("Enter CGPA: "))
year = int(input("Enter Year of Study: "))

s = Student(name, cgpa, year)
s.check_eligibility()
