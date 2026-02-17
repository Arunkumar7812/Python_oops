class Storage:
    def __init__(self, file_size):
        self.file_size = file_size

    def check_limit(self):
        pass


class FreePlan(Storage):
    def check_limit(self):
        if self.file_size <= 5:
            print("File Uploaded Successfully (Free Plan)")
        else:
            print("Storage Limit Exceeded (Max 5GB)")


class ProPlan(Storage):
    def check_limit(self):
        if self.file_size <= 100:
            print("File Uploaded Successfully (Pro Plan)")
        else:
            print("Storage Limit Exceeded (Max 100GB)")


file_size = float(input("Enter File Size (GB): "))
choice = int(input("1.Free Plan  2.Pro Plan: "))

if choice == 1:
    s = FreePlan(file_size)
else:
    s = ProPlan(file_size)

s.check_limit()
