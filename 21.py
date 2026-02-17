class Subscription:
    def __init__(self, months):
        self.months = months

    def calculate_amount(self):
        pass


class BasicPlan(Subscription):
    def calculate_amount(self):
        return self.months * 199


class PremiumPlan(Subscription):
    def calculate_amount(self):
        return self.months * 499


months = int(input("Enter Number of Months: "))
choice = int(input("1.Basic Plan  2.Premium Plan: "))

if choice == 1:
    s = BasicPlan(months)
else:
    s = PremiumPlan(months)

print("Total Subscription Amount:", s.calculate_amount())
