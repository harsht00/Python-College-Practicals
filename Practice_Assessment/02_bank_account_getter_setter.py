class BankAccount:
    def __init__(self, holder, balance):
        self.__holder = holder
        self.__balance = balance

    def get_holder(self):
        return self.__holder

    def get_balance(self):
        return self.__balance

    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Balance cannot be negative.")

account = BankAccount("Harsh", 5000)
print("Holder:", account.get_holder())
print("Balance:", account.get_balance())
account.set_balance(7500)
print("Updated balance:", account.get_balance())
account.set_balance(-100)
print("Final balance:", account.get_balance())
