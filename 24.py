class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def pay(self, amount):
        pass


class BankTransfer(Wallet):
    def pay(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Paid via Bank Transfer")
        else:
            print("Insufficient Balance")


class CardPayment(Wallet):
    def pay(self, amount):
        print("Paid via Card (No Wallet Deduction)")


balance = float(input("Enter Wallet Balance: "))
amount = float(input("Enter Payment Amount: "))
choice = int(input("1.Bank Transfer  2.Card Payment: "))

if choice == 1:
    w = BankTransfer(balance)
else:
    w = CardPayment(balance)

w.pay(amount)
