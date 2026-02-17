import random

data = input("Enter Numbers Separated by Space: ").split()
data = list(map(int, data))

n = int(input("Enter Number of Samples to Select: "))

samples = random.sample(data, n)

print("Random Unique Samples:", samples)
