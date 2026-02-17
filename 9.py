class Student:
    def __init__(self):
        self.courses = []

    def register(self, course):
        if course in self.courses:
            print("Already Registered")
        else:
            self.courses.append(course)
            print("Registered Successfully")

s = Student()
course = input("Enter Course Name: ")
s.register(course)
