class Grading:
    def calculate_grade(self, marks):
        pass


class StandardGrading(Grading):
    def calculate_grade(self, marks):
        if marks >= 90:
            return "A"
        elif marks >= 75:
            return "B"
        elif marks >= 50:
            return "C"
        else:
            return "Fail"


class LenientGrading(Grading):
    def calculate_grade(self, marks):
        if marks >= 85:
            return "A"
        elif marks >= 65:
            return "B"
        elif marks >= 40:
            return "C"
        else:
            return "Fail"


marks = int(input("Enter Marks: "))
choice = int(input("1.Standard  2.Lenient: "))

if choice == 1:
    g = StandardGrading()
else:
    g = LenientGrading()

print("Grade:", g.calculate_grade(marks))
