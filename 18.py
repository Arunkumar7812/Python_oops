class Patient:
    def __init__(self, name):
        self.name = name

    def treatment_cost(self):
        pass


class InPatient(Patient):
    def treatment_cost(self):
        days = int(input("Enter Number of Days Admitted: "))
        return days * 5000


class OutPatient(Patient):
    def treatment_cost(self):
        return 1500


name = input("Enter Patient Name: ")
choice = int(input("1.In-Patient  2.Out-Patient: "))

if choice == 1:
    p = InPatient(name)
else:
    p = OutPatient(name)

print("Treatment Cost:", p.treatment_cost())
