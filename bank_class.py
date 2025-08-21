class BankAccount:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. Balance = {self.__balance}")
        else:
            print("Deposit must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. Balance = {self.__balance}")
        else:
            print("Invalid withdrawal or insufficient funds.")

    def get_account_details(self):
        return f"Account: {self.__account_number}, Balance: {self.__balance}"


acc = BankAccount("1001", 500)
acc.deposit(200)
acc.withdraw(100)
print(acc.get_account_details())

