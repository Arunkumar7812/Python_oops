import random

data = input("Enter Numbers Separated by Space: ").split()
data = list(map(int, data))

random.shuffle(data)

print("Shuffled List:", data)
