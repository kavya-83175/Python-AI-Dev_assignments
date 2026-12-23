class BankAccount:
    def __init__(self, name, balance):
        self.name = name

        if balance >= 0:
            self.__balance = balance
        else:
            raise ValueError("Invalid Balance")

    # Getter
    @property
    def balance(self):
        return self.__balance

    # Setter
    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Invalid Balance")

    def account_info(self):
        print("-------Account Details----------")
        print("Acc Holder :", self.name)
        print("Acc Balance :", self.balance)

    def withdraw(self, amount):
        if (amount > 0 and self.balance >= amount):
            self.balance -= amount
            return True
        else:
            print("Invalid amount or insufficient balance")
            return False

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        else:
            print("Invalid amount")
            return False

    def transaction(self, receiver, amount):
        if amount <= 0:
            print("Invalid transaction amount")
            return False

        # Withdraw from sender
        if not self.withdraw(amount):
            return False

        # Deposit into receiver
        if receiver.deposit(amount):
            print("Transaction successful")
            return True

        # Restore sender's balance if deposit fails
        self.deposit(amount)
        print("Transaction failed")
        return False


class SavingsAccount(BankAccount):
    min_bal = 1000

    def __init__(self, name, balance):
        super().__init__(name, balance)

    # Method overriding
    def withdraw(self, amount):
        if amount > 0 and self.balance - amount >= self.min_bal:
            return super().withdraw(amount)
        else:
            print("Minimum balance of Rs.1000 must be maintained")
            return False

    # Method overriding
    def account_info(self):
        super().account_info()
        print("Acc Type : Savings Account")


class CurrentAccount(BankAccount):
    transaction_limit = 10000

    def __init__(self, name, balance):
        super().__init__(name, balance)

    # Method overriding
    def withdraw(self, amount):
        if amount > 0 and amount <= self.transaction_limit:
            return super().withdraw(amount)
        else:
            print("Transaction limit exceeded or invalid amount")
            return False

    # Method overriding
    def account_info(self):
        super().account_info()
        print("Acc Type : Current Account")


# --------------------------------
# Testing individual accounts
# --------------------------------

savings = SavingsAccount("Raju", 2000)
current = CurrentAccount("Divya", 15000)

print("\n--- Savings Withdrawal ---")
print(savings.withdraw(500))  # True

print("\n--- Current Withdrawal ---")
print(current.withdraw(12000))  # False
print(current.withdraw(5000))   # True


# --------------------------------
# Demonstrating Runtime Polymorphism
# --------------------------------

print("\n--- Runtime Polymorphism ---")

accounts = [
    SavingsAccount("Raju", 2000),
    CurrentAccount("Divya", 15000),
    SavingsAccount("Kiran", 5000)
]

for account in accounts:
    account.account_info()


# --------------------------------
# Testing Transaction
# --------------------------------

print("\n--- Account Transaction ---")

sender = SavingsAccount("Raju", 5000)
receiver = CurrentAccount("Divya", 3000)

sender.transaction(receiver, 1000)

print("\nSender Balance:", sender.balance)
print("Receiver Balance:", receiver.balance)
