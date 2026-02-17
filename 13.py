class Exam:
    def __init__(self, subject, max_marks):
        self.subject = subject
        self.max_marks = max_marks

    def evaluate(self, marks):
        pass


class RegularExam(Exam):
    def evaluate(self, marks):
        return min(marks, self.max_marks)


class GraceExam(Exam):
    def evaluate(self, marks):
        return min(marks + 5, self.max_marks)


subject = input("Enter Subject: ")
max_marks = int(input("Enter Maximum Marks: "))
marks = int(input("Enter Obtained Marks: "))

choice = int(input("1.Regular  2.With Grace: "))

if choice == 1:
    e = RegularExam(subject, max_marks)
else:
    e = GraceExam(subject, max_marks)

print("Final Marks:", e.evaluate(marks))
