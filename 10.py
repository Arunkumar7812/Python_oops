class Device:
    def turn_on(self):
        print("Device ON")

    def turn_off(self):
        print("Device OFF")

choice = int(input("1.ON  2.OFF: "))

d = Device()

if choice == 1:
    d.turn_on()
else:
    d.turn_off()
