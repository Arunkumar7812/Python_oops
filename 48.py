data = input("Enter Numbers Separated by Space: ").split()
data = list(map(float, data))

average = sum(data) / len(data)

print("Average:", average)
