class Update:
    def apply(self):
        pass


class AutomaticUpdate(Update):
    def apply(self):
        print("Update Installed Automatically")


class ManualUpdate(Update):
    def apply(self):
        print("User Approval Required for Update")


choice = int(input("1.Automatic Update  2.Manual Update: "))

if choice == 1:
    u = AutomaticUpdate()
else:
    u = ManualUpdate()

u.apply()
