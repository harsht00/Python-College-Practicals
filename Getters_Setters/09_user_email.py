class User:
    def __init__(self, email):
        self.__email = ""
        self.set_email(email)
    def get_email(self):
        return self.__email
    def set_email(self, email):
        if "@" in email and "." in email.split("@")[-1]:
            self.__email = email
        else:
            print("Invalid email")

u = User("harsh@example.com")
print(u.get_email())
u.set_email("wrong-email")
print(u.get_email())
