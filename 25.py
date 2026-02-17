class Inference:
    def process(self, data):
        pass


class RuleBased(Inference):
    def process(self, data):
        if data > 50:
            return "High"
        else:
            return "Low"


class MLBased(Inference):
    def process(self, data):
        return data * 0.8


value = float(input("Enter Input Value: "))
choice = int(input("1.Rule Based  2.ML Based: "))

if choice == 1:
    i = RuleBased()
else:
    i = MLBased()

print("Inference Result:", i.process(value))
