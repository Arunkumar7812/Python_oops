class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


choice = int(input("1.Circle  2.Rectangle: "))

if choice == 1:
    r = float(input("Enter Radius: "))
    c = Circle(r)
    print("Area:", c.area())

else:
    l = float(input("Enter Length: "))
    w = float(input("Enter Width: "))
    r = Rectangle(l, w)
    print("Area:", r.area())
