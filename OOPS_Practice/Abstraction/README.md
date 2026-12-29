# Python Abstraction – Complete Revision Notes

## 1. What is Abstraction?

Abstraction is an OOP principle that hides internal implementation details and exposes only essential functionality to the user.

**Example: ATM**

When using an ATM, we:
- Insert a card.
- Enter a PIN.
- Select an amount.
- Receive cash.

We don't need to understand the internal banking server, database queries, or transaction processing.

That is abstraction.

### Benefits
- Hides implementation complexity.
- Provides a common interface.
- Enforces implementation requirements.
- Improves maintainability.
- Makes code easier to extend.

---

## 2. Abstraction in Python

Python provides the `abc` module to implement abstraction.

ABC stands for Abstract Base Class.

### Important components

```python
from abc import ABC, abstractmethod
```

- `ABC`: Used as a base class for abstract classes.
- `@abstractmethod`: Declares a method that concrete child classes must implement.

### Basic example

```python
from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPIPayment(Payment):

    def pay(self, amount):
        print("Payment through UPI")


class CardPayment(Payment):

    def pay(self, amount):
        print("Payment through Card")


upi = UPIPayment()
upi.pay(500)
```

Output:

```text
Payment through UPI
```

---

## 3. Abstract Class vs Normal Class

| Abstract class | Normal class |
|---|---|
| Inherits from ABC (or another abstract class) | Does not need ABC |
| Can contain abstract methods | Can contain normal methods |
| Cannot be instantiated while abstract methods remain | Can be instantiated |
| Defines a contract | Provides regular functionality |

Example:

```python
class Payment(ABC):

    @abstractmethod
    def pay(self):
        pass
```

This is not allowed:

```python
p = Payment()
```

Python raises `TypeError` because `Payment` has an unimplemented abstract method.

---

## 4. Why Do We Need Abstraction?

Consider a normal parent class:

```python
class Payment:

    def pay(self):
        pass
```

A child can inherit it without implementing `pay()`.

Python allows the child object to be created.

This can cause problems because the required functionality may be missing.

Using abstraction:

```python
class Payment(ABC):

    @abstractmethod
    def pay(self):
        pass
```

Now Python prevents instantiation until the abstract method is implemented.

**Main purpose:** Abstraction enforces a contract.

---

## 5. Abstract Class Can Contain Normal Methods

An abstract class can contain:
- Abstract methods.
- Normal methods.
- Constructors.
- Instance variables.
- Class variables.
- Static methods.
- Class methods.

Example:

```python
class Payment(ABC):

    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def pay(self):
        pass

    def payment_info(self):
        print("Amount:", self.amount)


class UPIPayment(Payment):

    def pay(self):
        print("Paid through UPI:", self.amount)


upi = UPIPayment(500)

upi.pay()
upi.payment_info()
```

Output:

```text
Paid through UPI: 500
Amount: 500
```

The child implements the abstract method and inherits the normal method.

---

## 6. Multiple Abstract Methods

An abstract class can contain multiple abstract methods.

Example:

```python
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass
```

A concrete child must implement all three methods.

```python
class Car(Vehicle):

    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

    def fuel_type(self):
        print("Petrol")
```

### Important rules

1. A child must implement all inherited abstract methods to become concrete.
2. If even one abstract method remains unimplemented, the child cannot be instantiated.
3. An abstract child can pass the remaining obligations to another child.
4. The final concrete child must implement all inherited abstract methods.

---

## 7. Abstract Method vs Normal Method

| Abstract method | Normal method |
|---|---|
| Declared using `@abstractmethod` | No abstractmethod decorator |
| Defines required behaviour | Contains actual implementation |
| Must be implemented by concrete child | Can be inherited directly |
| Usually contains `pass` | Contains executable logic |

---

## 8. Abstract Class vs Encapsulation

| Abstraction | Encapsulation |
|---|---|
| Hides implementation complexity | Protects data and controls access |
| Focuses on what an object does | Focuses on how data is accessed and modified |
| Uses abstract classes and methods | Uses access conventions, properties and methods |
| Example: abstract `withdraw()` contract | Example: private `__balance` |

Both principles help create well-structured applications.

---

## 9. Abstraction vs Inheritance

| Abstraction | Inheritance |
|---|---|
| Defines a contract | Allows code reuse |
| Hides implementation details | Establishes parent-child relationships |
| Uses abstract classes and methods | Uses class inheritance |
| Can enforce required methods | Can inherit existing methods |

They work together in Python.

---

# Practical Task 1 – Shape Calculator

### Objective

Implement abstraction using an abstract `Shape` class.

### Implementation

```python
from abc import ABC, abstractmethod
import math


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        if self.length > 0 and self.breadth > 0:
            return self.length * self.breadth
        return None


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        if self.radius > 0:
            return math.pi * self.radius ** 2
        return None


r1 = Rectangle(5, 10)
c1 = Circle(10)

print(r1.area())
print(c1.area())
```

### Output

```text
50
314.1592653589793
```

### Concepts covered

- Abstract base class.
- Abstract method.
- Method implementation in child classes.
- Method overriding.
- Runtime polymorphism through a common interface.
- Using `math.pi`.
- Returning calculated values instead of only printing them.

---

# Practical Task 2 – Student Repository System

### Objective

Understand how abstraction is used in backend architecture.

### Architecture

```text
StudentRepository (Abstract Class)
          |
     --------------
     |      |     |
   SQLite Mongo PostgreSQL
     |      |     |
     --------------
          |
     StudentService
```

### Step 1: Abstract Repository

```python
from abc import ABC, abstractmethod

class StudentRepository(ABC):

    @abstractmethod
    def save_student(self, student):
        pass

    @abstractmethod
    def get_student(self, student_id):
        pass
```

This defines the contract for all student repositories.

### Step 2: SQLite Implementation

```python
class SQLiteStudentRepository(StudentRepository):

    def __init__(self):
        self.students = []

    def save_student(self, student):
        self.students.append(student)
        print("Saved:", student)

    def get_student(self, student_id):
        for student in self.students:
            if student["id"] == student_id:
                return student
        return None
```

### Step 3: MongoDB Implementation

```python
class MongoDBStudentRepository(StudentRepository):

    def __init__(self):
        self.collection = []

    def save_student(self, student):
        self.collection.append(student)
        print("Inserted:", student)

    def get_student(self, student_id):
        for student in self.collection:
            if student["id"] == student_id:
                return student
        return None
```

Note: These examples simulate database repositories using Python lists. They do not connect to real SQLite or MongoDB databases.

### Step 4: Service Class

```python
class StudentService:

    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def register_student(self, student):
        self.repository.save_student(student)

    def find_student(self, student_id):
        return self.repository.get_student(student_id)
```

### Step 5: Test SQLite

```python
sqlite_repo = SQLiteStudentRepository()

sqlite_service = StudentService(sqlite_repo)

sqlite_service.register_student({
    "id": 101,
    "name": "Kavya"
})

print(sqlite_service.find_student(101))
```

### Step 6: Switch to MongoDB

```python
mongo_repo = MongoDBStudentRepository()

mongo_service = StudentService(mongo_repo)

mongo_service.register_student({
    "id": 201,
    "name": "Ravi"
})

print(mongo_service.find_student(201))
```

### What did we learn?

The `StudentService` class remains unchanged when switching repository implementations.

This is possible because the service depends on the repository contract rather than a specific database implementation.

---

## 10. Dependency Injection

Dependency Injection means providing an object or dependency to a class from outside instead of creating that dependency inside the class.

Without dependency injection:

```python
class StudentService:

    def __init__(self):
        self.repository = SQLiteStudentRepository()
```

Problem: The service is tightly coupled to SQLite.

With dependency injection:

```python
class StudentService:

    def __init__(self, repository):
        self.repository = repository
```

Usage:

```python
service = StudentService(SQLiteStudentRepository())
```

Or:

```python
service = StudentService(MongoDBStudentRepository())
```

The service doesn't need modification.

### Important distinction

- Abstraction: Defines what operations must be provided.
- Dependency Injection: Supplies the required object from outside.
- Inheritance: Allows concrete repositories to implement the abstract contract.

Together, these concepts create flexible software architecture.

---

## 11. Connection to SOLID Principles

Our repository example demonstrates the **Dependency Inversion Principle (DIP)**.

DIP states:

- High-level modules should not depend on low-level modules.
- Both should depend on abstractions.
- Abstractions should not depend on details.
- Details should depend on abstractions.

In our example:

- High-level module: `StudentService`.
- Low-level modules: SQLite and MongoDB repositories.
- Abstraction: `StudentRepository`.

The service depends on the abstraction, not a concrete database.

---

## 12. Important Interview Questions

**Q1. What is abstraction?**

Hiding implementation details and exposing essential functionality.

**Q2. What is ABC in Python?**

ABC stands for Abstract Base Class. It is used to define abstract classes.

**Q3. What is `@abstractmethod`?**

A decorator used to declare a method that concrete child classes must implement.

**Q4. Can an abstract class have a constructor?**

Yes. Abstract classes can have constructors and instance variables.

**Q5. Can an abstract class contain normal methods?**

Yes. Normal methods can be inherited by child classes.

**Q6. Can we create an object of an abstract class?**

Not while it has unimplemented abstract methods.

**Q7. What happens if a child does not implement every abstract method?**

It remains abstract and cannot be instantiated.

**Q8. Why do we use abstraction in backend development?**

To define common interfaces and separate business logic from implementation details.

**Q9. What is Dependency Injection?**

Passing dependencies from outside instead of creating them inside a class.

**Q10. Which SOLID principle is demonstrated by the repository example?**

Dependency Inversion Principle (DIP).

---

## 13. Key Points to Remember

- Abstraction hides implementation complexity.
- `ABC` is used to create abstract base classes.
- `@abstractmethod` declares required methods.
- Concrete child classes must implement all inherited abstract methods.
- Abstract classes can have constructors and normal methods.
- Abstraction and inheritance work together.
- Dependency Injection improves flexibility.
- Repository abstraction is useful in backend development.
- DIP encourages depending on abstractions rather than concrete implementations.

---

## 14. Completion Checklist

- [x] Understood abstraction.
- [x] Learned ABC and `@abstractmethod`.
- [x] Understood abstract vs normal classes.
- [x] Learned abstract and normal methods in one class.
- [x] Practiced multiple abstract methods.
- [x] Implemented Shape Calculator.
- [x] Implemented Student Repository abstraction.
- [x] Understood Dependency Injection.
- [x] Connected abstraction to SOLID – DIP.

**Next learning goal:** Practice designing abstract classes independently and then learn how to apply all four OOP pillars together in a larger project.
