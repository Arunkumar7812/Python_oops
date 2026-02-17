class Ride:
    def __init__(self, distance):
        self.distance = distance

    def calculate_fare(self):
        pass


class EconomyRide(Ride):
    def calculate_fare(self):
        return self.distance * 8


class PremiumRide(Ride):
    def calculate_fare(self):
        return self.distance * 15


distance = float(input("Enter Distance (km): "))
choice = int(input("1.Economy  2.Premium: "))

if choice == 1:
    r = EconomyRide(distance)
else:
    r = PremiumRide(distance)

print("Total Fare:", r.calculate_fare())
