import statistics

data = input("Enter Numbers Separated by Space: ").split()
data = list(map(float, data))

median = statistics.median(data)

print("Median:", median)
