class BankAccount:
    def __init__(self, balance):
        self.__balance = 0
        self.set_balance(balance)
    def get_balance(self):
        return self.__balance
    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Invalid balance")

account = BankAccount(5000)
print(account.get_balance())
account.set_balance(7500)
print(account.get_balance())
