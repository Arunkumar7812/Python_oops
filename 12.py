class Food:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def final_price(self):
        pass


class VegFood(Food):
    def final_price(self):
        return self.price + (0.05 * self.price)


class NonVegFood(Food):
    def final_price(self):
        return self.price + (0.10 * self.price)


name = input("Enter Food Name: ")
price = float(input("Enter Price: "))

choice = int(input("1.Veg  2.Non-Veg: "))

if choice == 1:
    f = VegFood(name, price)
else:
    f = NonVegFood(name, price)

print("Final Bill:", f.final_price())
