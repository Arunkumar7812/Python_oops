class Reservation:
    def __init__(self, guests):
        self.guests = guests

    def allocate_table(self):
        pass


class RegularReservation(Reservation):
    def allocate_table(self):
        if self.guests <= 4:
            print("Regular Table Allocated")
        else:
            print("Table Not Available for Large Group")


class VIPReservation(Reservation):
    def allocate_table(self):
        print("VIP Table Allocated for", self.guests, "Guests")


guests = int(input("Enter Number of Guests: "))
choice = int(input("1.Regular  2.VIP: "))

if choice == 1:
    r = RegularReservation(guests)
else:
    r = VIPReservation(guests)

r.allocate_table()
