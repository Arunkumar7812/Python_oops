class Payment:
    def pay(self, amount):
        print("Payment Successful:", amount)


amount = float(input("Enter Amount: "))

p = Payment()
p.pay(amount)
