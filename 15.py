class Character:
    def __init__(self, health, power):
        self.health = health
        self.power = power

    def attack(self):
        pass


class Warrior(Character):
    def attack(self):
        damage = self.power * 2
        print("Warrior attacks with damage:", damage)


class Mage(Character):
    def attack(self):
        damage = self.power * 3
        print("Mage attacks with damage:", damage)


health = int(input("Enter Health: "))
power = int(input("Enter Power: "))

choice = int(input("1.Warrior  2.Mage: "))

if choice == 1:
    c = Warrior(health, power)
else:
    c = Mage(health, power)

c.attack()
