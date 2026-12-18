# Python Inheritance --- Revision Notes

A beginner-friendly revision guide covering the inheritance topics
studied using a banking application.

## 1. What is inheritance?

**Inheritance** is an OOP feature that allows one class (the
child/derived class) to reuse and extend the attributes and methods of
another class (the parent/base class).

-   **Parent class:** the class whose features are inherited.
-   **Child class:** the class that inherits from another class.

Example:

``` python
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount


class SavingsAccount(BankAccount):
    pass
```

`SavingsAccount` inherits the constructor and `deposit()` method from
`BankAccount`.

``` python
account = SavingsAccount("Raju", 2000)
account.deposit(500)
print(account.balance)  # 2500
```

### Why use inheritance?

1.  **Code reusability:** write common functionality once.
2.  **Less duplication:** child classes can reuse parent methods.
3.  **Maintainability:** shared behavior can be updated in one place.
4.  **Extensibility:** child classes can add their own specialized
    behavior.

Use inheritance when there is a genuine **is-a** relationship. For
example, a savings account is a type of bank account.

------------------------------------------------------------------------

## 2. Single inheritance

Single inheritance means **one child class inherits from one parent
class**.

``` python
class BankAccount:
    def show_details(self):
        print("Common bank account details")


class SavingsAccount(BankAccount):
    pass
```

Here, `SavingsAccount` inherits from only one parent: `BankAccount`.

------------------------------------------------------------------------

## 3. Calling the parent constructor with `super()`

A child class may need to initialize the attributes defined by its
parent.

Use `super().__init__(...)` to call the parent constructor:

``` python
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance


class SavingsAccount(BankAccount):
    def __init__(self, name, balance):
        super().__init__(name, balance)
        self.account_type = "Savings"
```

``` python
s1 = SavingsAccount("Divya", 5000)
print(s1.name)          # Divya
print(s1.balance)       # 5000
print(s1.account_type)  # Savings
```

**Remember:** `super().__init__(name, balance)` initializes the parent
part of the child object. The child can then initialize its own
additional attributes.

### Private attributes and inheritance

If the parent uses a double-underscore attribute such as
`self.__balance`, Python name-mangles it. A child should not try to
access it directly as `self.__balance`.

Expose controlled access through a parent method or property:

``` python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def account_balance(self):
        return self.__balance


class SavingsAccount(BankAccount):
    def show_balance(self):
        return self.account_balance
```

------------------------------------------------------------------------

## 4. Method overriding

**Method overriding** happens when a child class defines a method with
the same name as a method in its parent.

Python uses the child implementation when that method is called on a
child object.

``` python
class BankAccount:
    def withdraw(self, amount):
        print("Normal withdrawal")


class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        print("Savings account withdrawal rules")
```

``` python
s1 = SavingsAccount()
s1.withdraw(500)  # Savings account withdrawal rules
```

### Reusing the parent implementation while overriding

Sometimes the child needs to add a special condition but still reuse the
parent's logic.

``` python
class BankAccount:
    def withdraw(self, amount):
        print("Performing the withdrawal")
        return True


class SavingsAccount(BankAccount):
    minimum_balance = 1000

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > 0 and self.balance - amount >= self.minimum_balance:
            return super().withdraw(amount)

        print("Minimum balance must be maintained")
        return False
```

The child checks its special rule first. If the rule passes,
`super().withdraw(amount)` calls the parent implementation.

**Important:** Return the parent's result when the caller needs to know
whether the operation succeeded.

------------------------------------------------------------------------

## 5. Class attributes for shared rules

A class attribute is defined directly inside a class and is shared by
its instances unless an instance overrides it.

For a simple learning example:

``` python
class SavingsAccount(BankAccount):
    INTEREST_RATE = 0.02
    MINIMUM_BALANCE = 1000
```

The interest rate is treated as a bank-defined rule, not something each
customer chooses while opening an account.

Real banking systems may store rates in product configuration or a
database, and rates can vary by product, balance tier, or other
conditions. The class attribute is a simplified teaching example.

------------------------------------------------------------------------

## 6. Five common types of inheritance

### 6.1 Single inheritance

One child inherits from one parent.

``` python
class BankAccount:
    pass

class SavingsAccount(BankAccount):
    pass
```

Structure: `BankAccount → SavingsAccount`

### 6.2 Multiple inheritance

One child inherits from **more than one parent**.

``` python
class BankAccount:
    pass

class LoanService:
    pass

class PremiumAccount(BankAccount, LoanService):
    pass
```

`PremiumAccount` inherits from both `BankAccount` and `LoanService`.

When multiple parents contain methods with the same name, Python's MRO
determines which implementation is found first.

### 6.3 Multilevel inheritance

A class inherits from a child class, creating an inheritance chain.

``` python
class BankAccount:
    pass

class SavingsAccount(BankAccount):
    pass

class StudentSavingsAccount(SavingsAccount):
    pass
```

Structure: `BankAccount → SavingsAccount → StudentSavingsAccount`

`StudentSavingsAccount` can inherit features from both `SavingsAccount`
and, through it, `BankAccount`.

### 6.4 Hierarchical inheritance

Multiple child classes inherit from the **same parent**.

``` python
class BankAccount:
    pass

class SavingsAccount(BankAccount):
    pass

class CurrentAccount(BankAccount):
    pass
```

Structure:

``` text
             BankAccount
              /       \
             /         \
   SavingsAccount   CurrentAccount
```

Both children reuse common parent functionality and can add their own
specialized features.

In our practice application: - `SavingsAccount` added a minimum-balance
rule and interest calculation. - `CurrentAccount` added a transaction
limit and a transaction-checking method that reused the inherited
`transfer()` method.

### 6.5 Hybrid inheritance

Hybrid inheritance combines two or more inheritance patterns, such as
hierarchical and multiple inheritance.

A simplified illustration:

``` python
class BankAccount:
    pass

class SavingsAccount(BankAccount):
    pass

class CurrentAccount(BankAccount):
    pass

class PremiumAccount(SavingsAccount, CurrentAccount):
    pass
```

This combines hierarchical inheritance with multiple inheritance.
Because both branches share `BankAccount`, Python's MRO determines a
consistent lookup order. This is an advanced design example; real
classes should be designed carefully to avoid confusing or conflicting
behavior.

------------------------------------------------------------------------

## 7. Method Resolution Order (MRO)

**MRO** stands for **Method Resolution Order**. It is the order Python
follows when searching for a method or attribute.

This is especially important in multiple and hybrid inheritance.

### 7.1 Basic MRO with multiple inheritance

``` python
class Bank:
    def show(self):
        print("Bank")


class Loan:
    def show(self):
        print("Loan")


class Customer(Bank, Loan):
    pass


c1 = Customer()
c1.show()
```

Output:

``` text
Bank
```

Why? Python searches the class and its parents in this order:

``` text
Customer → Bank → Loan → object
```

It finds `show()` in `Bank` first, so it executes that method.

You can inspect the order with:

``` python
print(Customer.mro())
print(Customer.__mro__)
```

Both show the MRO (one as a list and the other as a tuple).

### 7.2 The child class is searched first

``` python
class A:
    def display(self):
        print("A")


class B:
    def display(self):
        print("B")


class C(A, B):
    def display(self):
        print("C")


obj = C()
obj.display()
```

Output:

``` text
C
```

Python checks `C` first. Since it finds `display()` there, it does not
need to search `A` or `B`.

### 7.3 Parent order matters

``` python
class A:
    def display(self):
        print("A")


class B:
    def display(self):
        print("B")


class C(B, A):
    pass


obj = C()
obj.display()
```

Output:

``` text
B
```

The MRO is:

``` text
C → B → A → object
```

Changing the order of parent classes can therefore change which method
is selected.

------------------------------------------------------------------------

## 8. Understanding `super()` with MRO

A common misunderstanding is that `super()` always means "call my
immediate parent."

A more accurate explanation is:

**`super()` calls the next class in the MRO of the current object.**

Example:

``` python
class A:
    def show(self):
        print("A")
        super().show()


class B:
    def show(self):
        print("B")


class C(A, B):
    pass


obj = C()
obj.show()
```

Output:

``` text
A
B
```

MRO:

``` text
C → A → B → object
```

Step by step:

1.  `obj.show()` searches the MRO and finds `show()` in `A`.
2.  `A.show()` prints `A`.
3.  `super().show()` continues to the next class after `A` in the MRO of
    this `C` object.
4.  That next class is `B`, so `B.show()` prints `B`.

### Why doesn't `super()` fail inside A?

If you create `C`, the method is running on an object whose class is
`C`. Python uses `C`'s MRO, even though the method body is defined in
`A`.

But if you create an object directly from `A`:

``` python
a = A()
a.show()
```

Then `A`'s MRO is:

``` text
A → object
```

`object` does not have a `show()` method, so this call raises an
`AttributeError` after printing `A`.

This distinction is important: the same method body can have a different
next class in `super()` depending on the object's class and MRO.

------------------------------------------------------------------------

## 9. `self.method()` versus `super().method()`

  -----------------------------------------------------------------------
  Expression                          Meaning
  ----------------------------------- -----------------------------------
  `self.transfer(...)`                Looks up `transfer()` using the
                                      object's normal attribute lookup,
                                      starting from its class.

  `super().transfer(...)`             Looks up the next implementation
                                      after the current class in the
                                      object's MRO.
  -----------------------------------------------------------------------

For example, if `CurrentAccount` inherits `transfer()` from
`BankAccount`, it can call:

``` python
self.transfer(receiver, amount)
```

There is no need to define `transfer()` again in `CurrentAccount`.

Use `super().transfer(...)` when you specifically want to continue to
the next implementation in the MRO, often while overriding a method.

------------------------------------------------------------------------

## 10. Common mistakes to avoid

1.  **Forgetting `super().__init__()`** when the child needs the parent
    constructor to initialize its attributes.
2.  **Trying to access a parent's private attribute directly.** Use a
    public method or property instead.
3.  **Using `print()` instead of `return` when a method's result must be
    reused.** `print()` displays a value; `return` sends a value back to
    the caller.
4.  **Forgetting to return the parent method's result.** Prefer
    `return super().withdraw(amount)` when the caller needs the
    success/failure result.
5.  **Assuming `super()` always means the immediate parent.** It follows
    the next class in the MRO.
6.  **Assuming the parent order does not matter.** In multiple
    inheritance, parent order affects MRO.
7.  **Using inheritance when there is no genuine is-a relationship.**
    Inheritance should model a meaningful relationship, not just provide
    a way to reuse any method.

------------------------------------------------------------------------

## 11. Quick revision

  -----------------------------------------------------------------------
  Topic                               Remember
  ----------------------------------- -----------------------------------
  Inheritance                         Child reuses and extends parent
                                      functionality.

  Parent/base class                   Class being inherited from.

  Child/derived class                 Class that inherits.

  Single                              One parent, one child.

  Multiple                            One child, multiple parents.

  Multilevel                          Inheritance chain.

  Hierarchical                        Multiple children, one parent.

  Hybrid                              Combination of inheritance
                                      patterns.

  `super().__init__()`                Calls the next constructor
                                      implementation in the MRO.

  Method overriding                   Child supplies its own
                                      implementation of an inherited
                                      method.

  MRO                                 Order used to search for methods
                                      and attributes.

  `super()`                           Continues lookup at the next class
                                      in the MRO.
  -----------------------------------------------------------------------

## 12. Self-test questions

Try answering without looking at the notes.

1.  What is inheritance, and what are two benefits?
2.  What is the difference between single and multiple inheritance?
3.  What is hierarchical inheritance? Give a banking example.
4.  Why do we use `super().__init__()`?
5.  What is method overriding?
6.  What is the difference between `self.transfer()` and
    `super().transfer()`?
7.  What does MRO stand for?
8.  In `class C(A, B):`, which parent is searched first if `C` does not
    define the requested method?
9.  Why can `super()` inside a method defined in `A` call `B` when the
    object is an instance of `C(A, B)`?
10. What happens if `super().show()` cannot find `show()` later in the
    MRO?

## 13. Practice challenge

Build a small banking application with:

-   A `BankAccount` parent class containing the account holder,
    protected balance access through a property, deposit, withdrawal,
    transfer, and account details.
-   A `SavingsAccount` child class with a minimum-balance rule and
    interest calculation.
-   A `CurrentAccount` child class with a transaction limit and a method
    that checks and performs transfers.

Then test: - Valid and invalid deposits. - Valid and invalid
withdrawals. - A savings withdrawal that would break the minimum-balance
rule. - A current-account transaction within and above its limit. - A
transfer to another account. - Calling inherited methods directly on
child objects.

**Learning checkpoint:** You have studied the fundamentals of
inheritance, the five common inheritance patterns, method overriding,
`super()`, and MRO. The next useful step is to practise these concepts
independently and then explore how inheritance relates to polymorphism
and SOLID design.
