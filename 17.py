class Bill:
    def __init__(self, units):
        self.units = units

    def calculate(self):
        pass


class ElectricityBill(Bill):
    def calculate(self):
        return self.units * 6


class WaterBill(Bill):
    def calculate(self):
        return self.units * 3


units = float(input("Enter Units Consumed: "))
choice = int(input("1.Electricity  2.Water: "))

if choice == 1:
    b = ElectricityBill(units)
else:
    b = WaterBill(units)

print("Total Bill:", b.calculate())
