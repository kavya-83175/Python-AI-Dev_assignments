# Task 4: Operator Overloading in Python

## 1. Objective

Understand how to customize the behaviour of operators such as `+`, `-`, and `==` when working with our own class objects.

We implemented operator overloading using a `BankAccount` class.

## 2. What is Operator Overloading?

Operator overloading means giving additional meaning to existing operators when they are used with user-defined objects.

For example:

```python
a = 10
b = 20

print(a + b)  # 30
```

Here, `+` adds two integers.

But what happens when we write:

```python
acc1 + acc2
```

Python doesn't automatically know how to add two BankAccount objects.

We can define this behaviour using special methods (also called magic or dunder methods).

### Why is it useful?

- Makes objects easier to work with.
- Allows operators to work with user-defined classes.
- Makes code more readable.
- Provides flexibility when designing classes.

---

## 3. Important Special Methods

| Operator | Special method | Purpose |
|---|---|---|
| `+` | `__add__()` | Addition |
| `-` | `__sub__()` | Subtraction |
| `*` | `__mul__()` | Multiplication |
| `/` | `__truediv__()` | Division |
| `==` | `__eq__()` | Equality comparison |
| `!=` | `__ne__()` | Inequality comparison |
| `<` | `__lt__()` | Less-than comparison |
| `>` | `__gt__()` | Greater-than comparison |

### How does Python call these methods?

When we write:

```python
acc1 + acc2
```

Python internally calls:

```python
acc1.__add__(acc2)
```

Similarly:

```python
acc1 - acc2
```

Python calls:

```python
acc1.__sub__(acc2)
```

And:

```python
acc1 == acc2
```

Python calls:

```python
acc1.__eq__(acc2)
```

**Important:** The left-hand object is generally the object whose special method is called first.

---

## 4. Concept 1: `__add__()` – Addition

The `__add__()` method defines what happens when we use the `+` operator between objects.

### Example

```python
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def __add__(self, acc):
        return self.balance + acc.balance
```

Creating objects:

```python
B1 = BankAccount("Divya", 5000)
B2 = BankAccount("Rajesh", 3000)

print(B1 + B2)
```

Output:

```text
8000
```

### Execution flow

When we execute:

```python
B1 + B2
```

Python calls:

```python
B1.__add__(B2)
```

Inside the method:

- `self` refers to B1.
- `acc` refers to B2.
- `self.balance` = 5000.
- `acc.balance` = 3000.

Calculation:

```text
5000 + 3000 = 8000
```

The method returns `8000`.

**Important:** It returns a numeric result without modifying either account balance.

---

## 5. Concept 2: `__sub__()` – Subtraction

The `__sub__()` method defines the behaviour of the `-` operator.

### Example

```python
def __sub__(self, acc):
    return self.balance - acc.balance
```

Usage:

```python
print(B1 - B2)
print(B2 - B1)
```

Output:

```text
2000
-2000
```

The result depends on the order of the operands.

- `B1 - B2` means 5000 - 3000.
- `B2 - B1` means 3000 - 5000.

The original balances remain unchanged.

---

## 6. Concept 3: `__eq__()` – Equality

The `__eq__()` method defines how two objects should be compared using `==`.

### Example

```python
def __eq__(self, acc):
    return self.balance == acc.balance
```

Usage:

```python
B1 = BankAccount("Divya", 5000)
B2 = BankAccount("Rajesh", 3000)
B3 = BankAccount("Alice", 5000)

print(B1 == B2)
print(B1 == B3)
```

Output:

```text
False
True
```

Why?

- B1 and B2 have different balances.
- B1 and B3 have equal balances.

For this task, we compare account balances, not account names.

### Important point

Without a custom `__eq__()` implementation, Python's default equality comparison for ordinary user-defined objects generally checks object identity.

Two separately created objects with identical attribute values are not automatically considered equal.

---

## 7. Concept 4: `isinstance()`

What happens if we execute:

```python
print(B1 + 1000)
```

The integer `1000` does not have a `balance` attribute.

Without type checking, Python raises:

```text
AttributeError: 'int' object has no attribute 'balance'
```

To avoid this, we use `isinstance()`.

### Syntax

```python
isinstance(object, class)
```

It checks whether an object belongs to a particular class or one of its subclasses.

Example:

```python
print(isinstance(B1, BankAccount))  # True
print(isinstance(1000, BankAccount)) # False
```

### Why do we use it?

We want our operator methods to accept BankAccount objects, not arbitrary types.

---

## 8. Concept 5: `NotImplemented`

When an operator method receives an unsupported operand type, we can return `NotImplemented`.

Example:

```python
def __add__(self, acc):
    if not isinstance(acc, BankAccount):
        return NotImplemented

    return self.balance + acc.balance
```

### What does `NotImplemented` mean?

It tells Python:

"My method cannot handle this operand type. Try another supported implementation if available."

It is not the same as `False`.

### Difference between `NotImplemented` and `False`

| NotImplemented | False |
|---|---|
| Indicates that this method does not support the operation for the given operand type. | Indicates a Boolean result of false. |
| Allows Python to try another implementation or fallback. | Provides a comparison result. |
| Commonly used in special methods. | Used in Boolean comparisons. |

### What happens with unsupported operands?

For:

```python
B1 + 1000
```

Execution flow:

1. Python calls `B1.__add__(1000)`.
2. `isinstance()` returns `False`.
3. The method returns `NotImplemented`.
4. Python tries the reflected operation on the other operand.
5. If neither operand supports the operation, Python raises `TypeError`.

For equality:

```python
B1 == "hello"
```

If `__eq__()` returns `NotImplemented`, Python can fall back to identity comparison, which returns `False` for these different objects.

### Expected behaviour

| Expression | Result |
|---|---|
| `B1 + 1000` | TypeError |
| `B1 - "hello"` | TypeError |
| `B1 == "hello"` | False |

These are expected behaviours, not implementation bugs.

---

## 9. Complete Task Implementation

```python
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def __add__(self, acc):
        if not isinstance(acc, BankAccount):
            return NotImplemented

        return self.balance + acc.balance

    def __sub__(self, acc):
        if not isinstance(acc, BankAccount):
            return NotImplemented

        return self.balance - acc.balance

    def __eq__(self, acc):
        if not isinstance(acc, BankAccount):
            return NotImplemented

        return self.balance == acc.balance


B1 = BankAccount("Divya", 5000)
B2 = BankAccount("Rajesh", 3000)
B3 = BankAccount("Alice", 5000)

print(B1 + B2)
print(B2 - B1)
print(B1 == B2)
print(B1 == B3)
print(B1 == "hello")

print(B1.balance)
print(B2.balance)
```

### Expected output

```text
8000
-2000
False
True
False
5000
3000
```

To test unsupported arithmetic operations without terminating the program, use `try-except`:

```python
try:
    print(B1 + 1000)
except TypeError as e:
    print("Error:", e)
```

---

## 10. Important Design Principle

Why should `acc1 + acc2` return a numeric result instead of modifying the original balances?

Because:

1. **Data integrity:** Original account balances remain unchanged.
2. **Predictability:** Addition should calculate a result, not secretly perform a transaction.
3. **Reusability:** We can store and reuse the returned result.

Remember:

- `acc1 + acc2` calculates a result.
- It does not transfer money.
- Operator overloading should not introduce unexpected side effects.

---

## 11. Common Mistakes

1. Forgetting to define the required special method.
2. Accessing an attribute of an unsupported object without type checking.
3. Confusing `NotImplemented` with `False`.
4. Modifying original objects when only a calculation is expected.
5. Comparing object names when the requirement is to compare balances.
6. Forgetting that subtraction depends on operand order.
7. Assuming `NotImplemented` prevents every error. Unsupported arithmetic operations can still raise `TypeError`.

---

## 12. Key Takeaways

- Operator overloading customizes operators for user-defined objects.
- Special methods implement operator behaviour.
- `__add__()` handles `+`.
- `__sub__()` handles `-`.
- `__eq__()` handles `==`.
- `isinstance()` checks operand types.
- `NotImplemented` tells Python that the current implementation cannot handle the operand.
- Operator overloading should avoid unexpected modifications to original objects.

---

## 13. Interview Questions

**Q1. What is operator overloading?**

Customizing the behaviour of operators for user-defined objects.

**Q2. Which method is called when we use `+` between objects?**

`__add__()`.

**Q3. What is the purpose of `__eq__()`?**

It defines equality comparison using `==`.

**Q4. What is the difference between `NotImplemented` and `False`?**

`NotImplemented` indicates unsupported operation handling; `False` is a Boolean result.

**Q5. Why do we use `isinstance()`?**

To verify whether an operand belongs to the expected class.

**Q6. Does operator overloading automatically modify the original objects?**

No. The behaviour depends on the implementation. In our task, the methods return new numeric results without modifying account balances.

**Q7. What happens if an unsupported type is passed to `__add__()`?**

Returning `NotImplemented` allows Python to try another implementation. If none works, Python raises `TypeError`.

---

## 14. Task Completion Checklist

- [x] Understood operator overloading.
- [x] Implemented `__add__()`.
- [x] Implemented `__sub__()`.
- [x] Implemented `__eq__()`.
- [x] Understood `isinstance()`.
- [x] Understood `NotImplemented`.
- [x] Tested unsupported operand types.
- [x] Verified original balances remain unchanged.

**Status: Task 4 – Operator Overloading Completed.**
