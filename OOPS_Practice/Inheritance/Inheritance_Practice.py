class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        if balance >= 0:
            self.__balance = balance
        else:
            raise ValueError("Initial balance cannot be negative")

    def deposite(self,amount):
        if(self.__balance>=0 and amount>0):
            self.__balance+=amount
            # print("Deposited Successfully")
            return True
        else:
            print("Invalid balance")
            return False
        
    def withdraw(self,amount):
        if(amount>0 and self.__balance>=amount):
            self.__balance-=amount
            # print("Withdraw Successful")
            return True
        else:
            print("Invalid Balance")
            return False
        
    def transfer(self,receiver,amount):
        if(amount>0 and self.__balance>=amount):
            self.withdraw(amount)
            if(receiver.deposite(amount)):
                return True
            else:
                self.deposite(amount)
                return False
        else:
            print("Invalid amount")
            return False

    def bio(self):
        print("-------Account Details--------")
        print("Account holder : ",self.name)
        print("Balance : ",self.account_balance)

    @property
    def account_balance(self):
        return self.__balance

    @account_balance.setter
    def account_balance(self,amount):
        if(amount>=0):
            self.__balance=amount
            return
        else:
            print("Invalid Balance")
            return


class SavingsAccount(BankAccount):
    interest=0.02
    minimum_balance=1000
    def __init__(self,name,balance):
        if(balance<self.minimum_balance):
            raise ValueError(f"Minimum balance should be {self.minimum_balance}")
        super().__init__(name,balance)

    def withdraw(self,amount):
        if(amount>0 and (self.account_balance-amount)>=self.minimum_balance):
            print(super().withdraw(amount))
            return 
        else:
            print("Insufficient Balance") 
            return

    def cal_interest(self):
        val=self.account_balance*self.interest
        print(f"Interest of {self.name} of balance {self.account_balance} is {val}")
        return 

class CurrentAccount(BankAccount):
    transaction_limit=10000
    def __init__(self,name,balance):
        super().__init__(name,balance)

    def check_transaction(self,acc,amount):
        if(amount>0 and amount<=self.transaction_limit):
            self.transfer(acc,amount)
            return
        else:
            print("Invalid amount")
            return


# B1=SavingsAccount('Divya',2000)
# # B1.bio()
# B1.cal_interest()
# B1.withdraw(500)
# # B1.bio()
# B2=CurrentAccount('Kavya',3000)
# B2.check_transaction(B1,200)
# B2.bio()

try:
    dum=SavingsAccount("'dummy'",500)
except ValueError as e:
    print(f"Invalid balance : {e}")

