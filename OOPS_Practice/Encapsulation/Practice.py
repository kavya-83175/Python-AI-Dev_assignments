class Bank:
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

# Python provides @property so we can access a method like an attribute
# Important: The name after @property and the name before .setter must match.
# When using @property, the getter and setter must use the same property name

    @property
    def account_balance(self):
        return self.__balance

# The getter gives controlled access without directly exposing the attribute for ordinary use, means can check conditions
#  before assigning using getters.

    @account_balance.setter
    def account_balance(self,amount):
        if(amount>=0):
            self.__balance=amount
            return
        else:
            print("Invalid Balance")
            return

B1=Bank("Raju",5000)
# B1.bio()
B1.deposite(200)
# B1.bio()
B2=Bank("Divya",2000)
B1.transfer(B2,2000)
# B1.bio()
# B2.bio()
B1.withdraw(5000)
B1.deposite(300)
# B1.set_balance(2000)
B1.account_balance=8000
B1.bio()


#Encapsulation:

# Private Variables:
# Python does something interesting.

# It creates a separate attribute named __balance on the object instead of modifying the original name-mangled attribute.

# The original balance remains unchanged.
# 2. How does Python handle it?
# Python internally changes the name __balance inside the class to _Bank__balance.


