import random

data = input("Enter Numbers Separated by Space: ").split()
data = list(map(int, data))

selected = random.choice(data)

print("Randomly Selected Value:", selected)
