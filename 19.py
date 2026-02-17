class Model:
    def predict(self, data):
        pass


class LinearModel(Model):
    def predict(self, data):
        return sum(data) * 0.5


class MaxModel(Model):
    def predict(self, data):
        return max(data)


numbers = list(map(int, input("Enter numbers separated by space: ").split()))
choice = int(input("1.Linear Model  2.Max Model: "))

if choice == 1:
    m = LinearModel()
else:
    m = MaxModel()

print("Prediction Result:", m.predict(numbers))
