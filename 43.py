import os

folder = input("Enter Directory Name to Create: ")

if not os.path.exists(folder):
    os.mkdir(folder)
    print("Directory Created Successfully")
else:
    print("Directory Already Exists")
