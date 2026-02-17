class Authentication:
    def validate(self):
        pass


class PasswordAuth(Authentication):
    def validate(self):
        password = input("Enter Password: ")
        if password == "admin123":
            print("Login Successful")
        else:
            print("Invalid Password")


class OTPAuth(Authentication):
    def validate(self):
        otp = input("Enter 6-digit OTP: ")
        if len(otp) == 6:
            print("OTP Verified")
        else:
            print("Invalid OTP")


choice = int(input("1.Password  2.OTP: "))

if choice == 1:
    auth = PasswordAuth()
else:
    auth = OTPAuth()

auth.validate()
