class Notification:
    def send(self, message):
        pass

class Email(Notification):
    def send(self, message):
        print("Email:", message)

class SMS(Notification):
    def send(self, message):
        print("SMS:", message)
        
msg = input("Enter Message: ")
n = Notification()
n.send(msg)