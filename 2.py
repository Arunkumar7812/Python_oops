class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn")
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print("Current Balance:", self.balance)


balance = float(input("Enter Initial Balance: "))
account = BankAccount(balance)

choice = int(input("1.Deposit  2.Withdraw  3.Show Balance: "))

if choice == 1:
    amt = float(input("Enter Deposit Amount: "))
    account.deposit(amt)

elif choice == 2:
    amt = float(input("Enter Withdraw Amount: "))
    account.withdraw(amt)

else:
    account.show_balance()
