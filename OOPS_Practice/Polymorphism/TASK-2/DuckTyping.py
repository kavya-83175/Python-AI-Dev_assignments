class UPIPayment:
    def pay(self,amount):
        if(amount>0):
            print("Paid through UPI")
            return True
        else:
            print("Invalid amount")
            return False
class CreditCardPayment:
    def pay(self,amount):
            if(amount>0):
                print("Paid through Credit Card")
                return True
            else:
                print("Invalid amount")
                return False
class CashPayment:
    def pay(self,amount):
        if(amount>0):
            print("Paid through Cash")
            return True
        else:
            print("Invalid amount")
            return False

def process_payment(pay_method,amount):
    return pay_method.pay(amount)

obj1=UPIPayment()
obj2=CreditCardPayment()
obj3=CashPayment()
process_payment(obj1, 500)
process_payment(obj2, 0)
process_payment(obj3, 250)
