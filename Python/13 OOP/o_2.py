class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Deposit must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Withdrawn {amount}. Remaining balance: {self.__balance}")
            else:
                print("Insufficient balance.")
        else:
            print("Withdrawal must be positive.")

    @property
    def balance(self):
        return self.__balance

    def transfer(self, amount, other_account):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other_account.deposit(amount)
            print(f"Transferred {amount} to {other_account.owner}.")
        else:
            print("Transfer failed due to insufficient balance or invalid amount.")


acc1 = BankAccount("Abhishu", 500)
acc2 = BankAccount("Ram", 300)

acc1.deposit(100)
acc1.withdraw(200)
acc1.transfer(150, acc2)

print(f"{acc1.owner}'s balance:", acc1.balance)
print(f"{acc2.owner}'s balance:", acc2.balance)
