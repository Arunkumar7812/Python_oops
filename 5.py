class Car:
    def drive(self):
        print("Car is driving")

class Bike:
    def drive(self):
        print("Bike is running")

choice = int(input("1.Car  2.Bike: "))

if choice == 1:
    v = Car()
else:
    v = Bike()

v.drive()
