# Duck Typing in Python

## 1. What is Duck Typing?

Duck typing is a programming concept in Python where an object's behaviour matters more than its actual class or type.

Python focuses on whether an object supports the required method or operation.

The principle is commonly described as:

"If it walks like a duck and quacks like a duck, treat it like a duck."

In programming terms, if an object has the required method, we can use that object.

## 2. Basic Example

```python
class Dog:
    def sound(self):
        print("Bark")


class Cat:
    def sound(self):
        print("Meow")


def make_sound(animal):
    animal.sound()


dog = Dog()
cat = Cat()

make_sound(dog)
make_sound(cat)
```

### Output

```text
Bark
Meow
```

### Explanation

- `Dog` and `Cat` are independent classes.
- Neither class inherits from the other.
- Both classes provide a `sound()` method.
- The common function calls `animal.sound()`.
- Python executes the appropriate method based on the object passed.

This is duck typing.

## 3. Why Do We Need Duck Typing?

Consider two classes:

```python
class Printer:
    def print_data(self):
        print("Printing data")


class Speaker:
    def print_data(self):
        print("Speaker displaying data")
```

Both classes have the same method name.

We can write one common function:

```python
def process(device):
    device.print_data()
```

Now:

```python
process(Printer())
process(Speaker())
```

We don't need inheritance between the classes.

**Main benefit:** Duck typing allows flexible and reusable code without requiring a common parent class.

## 4. Practical Example: Payment Processing System

Our polymorphism practice uses three payment methods:

- UPI
- Credit Card
- Cash

### UPI Payment

```python
class UPIPayment:
    def pay(self, amount):
        if amount > 0:
            print("Paid through UPI")
            return True
        else:
            print("Invalid amount")
            return False
```

### Credit Card Payment

```python
class CreditCardPayment:
    def pay(self, amount):
        if amount > 0:
            print("Paid through Credit Card")
            return True
        else:
            print("Invalid amount")
            return False
```

### Cash Payment

```python
class CashPayment:
    def pay(self, amount):
        if amount > 0:
            print("Paid through Cash")
            return True
        else:
            print("Invalid amount")
            return False
```

Notice that all three classes are independent.

There is no inheritance.

## 5. Common Payment Processing Function

```python
def process_payment(pay_method, amount):
    return pay_method.pay(amount)
```

### Creating objects

```python
obj1 = UPIPayment()
obj2 = CreditCardPayment()
obj3 = CashPayment()
```

### Processing payments

```python
process_payment(obj1, 500)
process_payment(obj2, 1000)
process_payment(obj3, 250)
```

### Output

```text
Paid through UPI
Paid through Credit Card
Paid through Cash
```

## 6. How Does Duck Typing Work Internally?

Consider:

```python
process_payment(obj1, 500)
```

Python:

1. Receives the UPI object.
2. Calls `pay_method.pay(500)`.
3. Finds the `pay()` method in the UPI object.
4. Executes the UPI payment implementation.

When we pass a Credit Card object, the same function calls the Credit Card implementation instead.

The function does not need to know the object's class.

## 7. What Happens If the Method Does Not Exist?

Example:

```python
class ChequePayment:
    def pay_cheque(self, amount):
        print("Paid using cheque")


process_payment(ChequePayment(), 500)
```

Output:

```text
AttributeError
```

Why?

Because `ChequePayment` doesn't have a `pay()` method.

Python attempts to access the requested method and raises an error when it cannot find it.

## 8. Important Rules

1. Inheritance is not required.
2. Different classes can provide the same method.
3. A common function can work with different objects.
4. Python focuses on the object's behaviour.
5. If the required method is missing, an error may occur at runtime.

## 9. Common Mistakes

### Mistake 1: Forgetting self

Incorrect:

```python
def pay(amount):
    pass
```

Correct:

```python
def pay(self, amount):
    pass
```

### Mistake 2: Checking every class separately

Unnecessary:

```python
if isinstance(payment, UPIPayment):
    payment.pay(amount)
elif isinstance(payment, CreditCardPayment):
    payment.pay(amount)
```

Better:

```python
payment.pay(amount)
```

The second approach relies on duck typing.

### Mistake 3: Thinking duck typing means no validation

Duck typing removes the need for explicit class-type checking. It does not remove input validation.

For example, we still need to validate whether the payment amount is positive.

## 10. Method Overriding vs Duck Typing

| Method Overriding | Duck Typing |
|---|---|
| Requires inheritance | Does not require inheritance |
| Child redefines parent method | Independent classes provide the required behaviour |
| Uses parent-child relationship | Focuses on object behaviour |
| Example: SavingsAccount and CurrentAccount | Example: UPI, Credit Card and Cash |

Both can support polymorphism in Python.

## 11. Practice Questions

1. What is duck typing?
2. Is inheritance required?
3. Why do we use a common function?
4. What happens if an object doesn't contain the required method?
5. Can two unrelated classes use the same method name?
6. What is the difference between duck typing and method overriding?

**Key takeaway:** In duck typing, Python cares about what an object can do, not which class it belongs to.
