# Method Overriding in Python

## 1. What is Method Overriding?

Method overriding is an OOP concept in which a child class provides its own implementation of a method that is already defined in its parent class.

The method name should be the same in both classes.

**Why do we need it?**

Sometimes a parent class provides common functionality, but different child classes need different behaviours.

Instead of creating completely different method names, we override the parent's method.

## 2. Basic Example

```python
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()
```

### Output

```text
Dog barks
Cat meows
```

### Explanation

- `Animal` is the parent class.
- `Dog` and `Cat` are child classes.
- Both child classes inherit from `Animal`.
- Both override the `sound()` method.
- Python executes the method belonging to the actual object.

## 3. Method Overriding and Runtime Polymorphism

Runtime polymorphism means that the method implementation is determined at runtime based on the actual object's class.

Example:

```python
animals = [Dog(), Cat(), Dog()]

for animal in animals:
    animal.sound()
```

Output:

```text
Dog barks
Cat meows
Dog barks
```

The same method call:

```python
animal.sound()
```

produces different behaviours depending on the object.

This is runtime polymorphism.

## 4. Using super() in Method Overriding

`super()` allows a child class to access the next implementation in the method resolution order (MRO).

Example:

```python
class BankAccount:
    def account_info(self):
        print("Account details")


class SavingsAccount(BankAccount):
    def account_info(self):
        super().account_info()
        print("Account type: Savings")


obj = SavingsAccount()
obj.account_info()
```

Output:

```text
Account details
Account type: Savings
```

### Why use super()?

- Reuse parent functionality.
- Avoid unnecessary code duplication.
- Extend the parent's behaviour.

## 5. Practical Example: Bank Management System

### Parent class

```python
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            return True
        return False
```

### Savings Account

```python
class SavingsAccount(BankAccount):
    min_bal = 1000

    def withdraw(self, amount):
        if amount > 0 and self.balance - amount >= self.min_bal:
            return super().withdraw(amount)

        return False
```

### Current Account

```python
class CurrentAccount(BankAccount):
    transaction_limit = 10000

    def withdraw(self, amount):
        if amount > 0 and amount <= self.transaction_limit:
            return super().withdraw(amount)

        return False
```

### Demonstration

```python
accounts = [
    SavingsAccount("Raju", 2000),
    CurrentAccount("Divya", 15000)
]

for account in accounts:
    print(account.withdraw(500))
```

Both objects receive the same method call, but their withdrawal rules differ.

## 6. Important Rules

1. Method overriding requires inheritance.
2. The child class defines a method with the same name as the parent method.
3. The child can provide different behaviour.
4. `super()` can reuse parent functionality.
5. Python supports runtime polymorphism through method overriding.

## 7. Common Mistakes

### Mistake 1: Forgetting self

Incorrect:

```python
def withdraw(amount):
    pass
```

Correct:

```python
def withdraw(self, amount):
    pass
```

### Mistake 2: Printing instead of returning

Incorrect:

```python
def withdraw(self, amount):
    print(super().withdraw(amount))
```

Correct:

```python
def withdraw(self, amount):
    return super().withdraw(amount)
```

`print()` displays a value, whereas `return` passes the value back to the caller.

### Mistake 3: Accessing a parent's private variable directly

A child class should not directly access the parent's name-mangled private attribute such as `self.__balance`.

Use a property or an appropriate parent method.

## 8. Quick Revision

| Concept | Meaning |
|---|---|
| Parent class | Class whose functionality is inherited |
| Child class | Class that inherits from another class |
| Overriding | Child redefines parent's method |
| super() | Accesses the next implementation in MRO |
| Runtime polymorphism | Behaviour depends on actual object at runtime |

## 9. Practice Questions

1. What is method overriding?
2. Is inheritance required for method overriding?
3. What is runtime polymorphism?
4. Why do we use `super()`?
5. What happens if a child class doesn't override a parent method?
6. What is the difference between `self.withdraw()` and `super().withdraw()`?

**Key takeaway:** Method overriding allows different child classes to provide their own implementations of a common parent method.
