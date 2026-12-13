# Python Encapsulation --- Revision Notes

## 1. What is Encapsulation?

**Encapsulation** is an OOP concept that combines data (attributes) and
the methods that work on that data inside a class. It also controls how
an object's internal data is accessed and modified.

The main idea is to protect an object's data from invalid or unintended
changes.

### Example

``` python
class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def check_balance(self):
        return self.__balance
```

Here, `name` and `__balance` are attributes, while `deposit()` and
`check_balance()` are methods. They are grouped inside the `Bank` class.

------------------------------------------------------------------------

## 2. Public, Protected and Private Attributes

Python uses naming conventions to communicate how attributes should be
accessed.

### 2.1 Public attribute

A public attribute has no leading underscore. It can be accessed and
changed directly.

``` python
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Ravi")
print(student.name)       # Ravi
student.name = "Divya"    # Direct update is allowed
```

Use public attributes when direct access is appropriate.

### 2.2 Protected attribute: one leading underscore

A single leading underscore indicates that an attribute is intended for
internal use or for use by the class and its subclasses.

``` python
class Account:
    def __init__(self, balance):
        self._balance = balance

account = Account(5000)
print(account._balance)   # 5000
```

Important: - Python does not enforce protected access. - The attribute
keeps its original name: `_balance`. - The underscore is a convention
meaning: "Treat this as an internal implementation detail."

### 2.3 Private-style attribute: two leading underscores

A double leading underscore triggers **name mangling**.

``` python
class Bank:
    def __init__(self, balance):
        self.__balance = balance

account = Bank(5000)
# print(account.__balance)  # AttributeError
print(account._Bank__balance)  # 5000
```

Inside the class `Bank`, Python transforms `__balance` into
`_Bank__balance`.

Important: - Double underscore does not make data completely secure. -
Name mangling mainly helps avoid accidental access and name conflicts,
especially with subclasses. - The mangled name includes the class name.

### Quick comparison

  -----------------------------------------------------------------------
  Style                   Example                 Python behaviour
  ----------------------- ----------------------- -----------------------
  Public                  `balance`               Normal attribute;
                                                  direct access is
                                                  allowed

  Protected convention    `_balance`              Normal attribute;
                                                  underscore signals
                                                  internal use

  Private-style           `__balance`             Name-mangled, for
                                                  example
                                                  `_Bank__balance`
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 3. Name Mangling

Name mangling is the mechanism Python uses for identifiers that begin
with at least two underscores and do not end with two underscores.

For example, inside `Bank`:

``` python
self.__balance = 5000
```

is stored under the name:

``` python
self._Bank__balance
```

You can inspect the object's attributes with:

``` python
print(account.__dict__)
```

You may see:

``` text
{'_Bank__balance': 5000}
```

Name mangling is not encryption or a security boundary. It helps avoid
accidental name clashes.

------------------------------------------------------------------------

## 4. Getters and Setters

A **getter** is a method used to retrieve an attribute's value.

A **setter** is a method used to update an attribute's value, often
after validation.

``` python
class Bank:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
            return True
        print("Invalid balance")
        return False

account = Bank(5000)

print(account.get_balance())  # 5000

account.set_balance(8000)
print(account.get_balance())  # 8000

account.set_balance(-1000)    # Invalid balance
print(account.get_balance())  # Still 8000
```

### Why use getters and setters?

If `balance` were public, code could assign an invalid value directly:

``` python
account.balance = -1000
```

With a private-style attribute and a setter, updates can be validated
before they are accepted.

Remember: - Getter = read a value. - Setter = validate and update a
value. - A getter does not validate assignments; validation belongs in
the setter.

------------------------------------------------------------------------

## 5. Python `@property` Decorator

Python's `@property` lets you use getter and setter methods with
attribute-style syntax.

Instead of:

``` python
account.get_balance()
account.set_balance(8000)
```

you can write:

``` python
account.balance
account.balance = 8000
```

### Example

``` python
class Bank:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")

account = Bank(5000)

print(account.balance)  # Calls the getter

account.balance = 8000  # Calls the setter
print(account.balance)  # 8000

account.balance = -500  # Invalid balance
print(account.balance)  # Still 8000
```

### How it works

-   `@property` defines the getter.
-   `@balance.setter` defines the setter for that property.
-   Reading `account.balance` calls the getter.
-   Assigning `account.balance = value` calls the setter.

### Property name vs private variable name

These are two different names:

-   `balance` is the **property name**.
-   `__balance` is the **private-style storage attribute**.

The getter and setter must use the same property name.

For example, this is valid:

``` python
@property
def account_balance(self):
    return self.__balance

@account_balance.setter
def account_balance(self, amount):
    if amount >= 0:
        self.__balance = amount
```

Then use:

``` python
account.account_balance
account.account_balance = 7000
```

You do not have to rename `__balance`.

------------------------------------------------------------------------

## 6. Complete Bank Example

This example brings together private-style data, validation, getters,
setters, deposits, withdrawals and transfers.

``` python
class Bank:
    def __init__(self, name, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount > 0 and self.__balance >= amount:
            self.__balance -= amount
            return True
        return False

    def transfer(self, receiver, amount):
        if amount <= 0 or self.__balance < amount:
            return False

        # First withdraw from the sender.
        if not self.withdraw(amount):
            return False

        # Then deposit into the receiver.
        if receiver.deposit(amount):
            return True

        # If the receiver's deposit fails, restore the sender's money.
        self.deposit(amount)
        return False

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")

    def show_details(self):
        print("Account holder:", self.name)
        print("Balance:", self.balance)


raju = Bank("Raju", 5000)
divya = Bank("Divya", 2000)

raju.deposit(200)
raju.transfer(divya, 1500)
raju.withdraw(500)

raju.show_details()
divya.show_details()

# Controlled update through the property setter:
raju.balance = 4000
print(raju.balance)
```

Note: This is a learning example, not production banking software. Real
financial transfers need stronger transaction handling, concurrency
controls and reliable persistence.

------------------------------------------------------------------------

## 7. Common Mistakes to Avoid

### Mistake 1: Checking the old value instead of the new value

Incorrect:

``` python
def set_balance(self, amount):
    if self.__balance >= 0:
        self.__balance = amount
```

Correct:

``` python
def set_balance(self, amount):
    if amount >= 0:
        self.__balance = amount
```

The setter must validate the incoming value (`amount`).

### Mistake 2: Thinking a single underscore makes an attribute inaccessible

``` python
self._balance = 5000
```

This attribute can still be accessed directly. The underscore is a
convention, not access enforcement.

### Mistake 3: Thinking double underscore provides complete security

`__balance` is name-mangled, not encrypted. It can still be accessed
through its mangled name.

### Mistake 4: Using different names for a property's getter and setter

Incorrect pairing:

``` python
@property
def balance(self):
    return self.__balance

@account_balance.setter
def balance(self, amount):
    self.__balance = amount
```

Correct pairing:

``` python
@property
def balance(self):
    return self.__balance

@balance.setter
def balance(self, amount):
    self.__balance = amount
```

### Mistake 5: Confusing getter and setter responsibilities

-   Getter reads/returns the value.
-   Setter validates and changes the value.

------------------------------------------------------------------------

## 8. Key Takeaways

1.  Encapsulation groups data and the methods that operate on it inside
    a class.
2.  Encapsulation helps control how an object's internal data is
    accessed and changed.
3.  Public attributes can be accessed directly.
4.  A single underscore (`_attribute`) signals intended internal use by
    convention.
5.  A double underscore (`__attribute`) triggers name mangling.
6.  Getters retrieve values; setters validate and update values.
7.  `@property` provides convenient attribute-style access while
    retaining getter/setter logic.
8.  The property name and private storage name can be different.
9.  Python's underscore conventions and name mangling do not provide
    absolute security.

------------------------------------------------------------------------

## 9. Self-Test Questions

Try answering these without looking at the notes.

1.  What is encapsulation, and why is it useful?
2.  What is the difference between `balance`, `_balance` and
    `__balance`?
3.  Does a single underscore prevent direct access?
4.  What is name mangling? What does `__balance` become inside `Bank`?
5.  What is the purpose of a getter?
6.  What is the purpose of a setter?
7.  Why should a setter validate the incoming `amount`?
8.  What does `@property` do?
9.  Why must the getter and setter use the same property name?
10. Is name mangling a security mechanism?

### Mini coding challenge

Create an `Employee` class with:

-   A public attribute `name`.
-   A private-style attribute `__salary`.
-   A getter using `@property`.
-   A setter that accepts only salaries greater than or equal to zero.
-   A method that displays the employee's name and salary.

Test a valid salary and an invalid negative salary.

------------------------------------------------------------------------

## 10. What Comes Next?

After practising this revision, move to the next OOP topic:
**Inheritance**.

Suggested learning order:

1.  Parent and child classes.
2.  Inheriting attributes and methods.
3.  `super()`.
4.  Method overriding.
5.  Types of inheritance.
6.  How encapsulation behaves with inheritance.

**Revision tip:** Do not only reread the examples. Close this README and
try rebuilding the `Bank` class from memory. If you can explain each
line and write it yourself, you understand the concept much better.
