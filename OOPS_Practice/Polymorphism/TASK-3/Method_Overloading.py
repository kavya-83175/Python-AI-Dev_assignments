class Calculator:
    def add(self,a,b,c=0):
        return a+b+c
    def mul(self,a,b,*args):
        k=1
        for items in args:
            k=k*items
        return a*b*k

cal1=Calculator()
print(cal1.add(2,5))
print(cal1.add(5,8,9))
# print(cal1.mul(5)) Atleast 2 arguments
print(cal1.mul(2,4))
print(cal1.mul(5,6,4,2,1,7,3,5))
