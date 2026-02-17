class Ticket:
    def __init__(self, source, destination, distance):
        self.source = source
        self.destination = destination
        self.distance = distance

    def calculate_fare(self):
        pass


class Bus(Ticket):
    def calculate_fare(self):
        return self.distance * 5


class Train(Ticket):
    def calculate_fare(self):
        return self.distance * 3


source = input("Enter Source: ")
destination = input("Enter Destination: ")
distance = float(input("Enter Distance (km): "))

choice = int(input("1.Bus  2.Train: "))

if choice == 1:
    t = Bus(source, destination, distance)
else:
    t = Train(source, destination, distance)

print("Total Fare:", t.calculate_fare())
