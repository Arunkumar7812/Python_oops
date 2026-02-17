class Sensor:
    def interpret(self, value):
        pass


class TemperatureSensor(Sensor):
    def interpret(self, value):
        print("Temperature:", value, "°C")


class PressureSensor(Sensor):
    def interpret(self, value):
        print("Pressure:", value, "Pa")


value = float(input("Enter Sensor Value: "))
choice = int(input("1.Temperature  2.Pressure: "))

if choice == 1:
    s = TemperatureSensor()
else:
    s = PressureSensor()

s.interpret(value)
