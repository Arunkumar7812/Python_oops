class DrivingMode:
    def control(self, speed):
        pass


class EcoMode(DrivingMode):
    def control(self, speed):
        print("Eco Mode Activated. Speed Reduced to", speed * 0.8)


class SportMode(DrivingMode):
    def control(self, speed):
        print("Sport Mode Activated. Speed Increased to", speed * 1.2)


speed = float(input("Enter Current Speed: "))
choice = int(input("1.Eco Mode  2.Sport Mode: "))

if choice == 1:
    d = EcoMode()
else:
    d = SportMode()

d.control(speed)
