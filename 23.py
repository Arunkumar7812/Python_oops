class Attendance:
    def mark(self, student):
        pass


class ManualAttendance(Attendance):
    def mark(self, student):
        print(student, "marked present manually")


class BiometricAttendance(Attendance):
    def mark(self, student):
        print(student, "marked present using biometric")


student = input("Enter Student Name: ")
choice = int(input("1.Manual  2.Biometric: "))

if choice == 1:
    a = ManualAttendance()
else:
    a = BiometricAttendance()

a.mark(student)
