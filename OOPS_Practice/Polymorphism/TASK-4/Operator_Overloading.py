class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def __add__(self,acc):
        if not isinstance(acc,BankAccount):
            return NotImplemented
        return self.balance+acc.balance
    def __sub__(self,acc):
        if not isinstance(acc,BankAccount):
            return NotImplemented
        return self.balance-acc.balance
    def __eq__(self,acc):
        if not isinstance(acc,BankAccount):
            return NotImplemented
        elif(self.balance==acc.balance):
            return True
        else:
            return False

B1=BankAccount("Divya",5000)
B2=BankAccount("Rajesh",3000)
print(B1+B2)
print(B2-B1)
print(B1==B2)
B3=BankAccount("Alice",5000)
print(B1==B3)
try:
    print(B1 + 1000)
except TypeError as e:
    print("Error:", e)
