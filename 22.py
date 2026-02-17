class Package:
    def __init__(self, sender, receiver):
        self.sender = sender
        self.receiver = receiver

    def delivery_time(self):
        pass


class StandardDelivery(Package):
    def delivery_time(self):
        return "Delivery in 5 days"


class ExpressDelivery(Package):
    def delivery_time(self):
        return "Delivery in 2 days"


sender = input("Enter Sender Name: ")
receiver = input("Enter Receiver Name: ")
choice = int(input("1.Standard  2.Express: "))

if choice == 1:
    p = StandardDelivery(sender, receiver)
else:
    p = ExpressDelivery(sender, receiver)

print("Estimated Delivery:", p.delivery_time())
