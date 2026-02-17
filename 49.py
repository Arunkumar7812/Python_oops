import statistics

data = input("Enter Numbers Separated by Space: ").split()
data = list(map(float, data))

std_dev = statistics.stdev(data)

print("Standard Deviation:", std_dev)
