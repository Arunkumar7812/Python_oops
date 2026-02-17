import os

folder = input("Enter Directory Name to Check: ")

if os.path.exists(folder):
    print("Directory Exists")
else:
    print("Directory Does Not Exist")
