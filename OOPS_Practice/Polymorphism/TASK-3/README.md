# Task 3: Calculator – Method Overloading-like Behaviour in Python

## 1. Objective

Build a calculator that can perform addition and multiplication with a flexible number of arguments.

Through this task, we understand how Python handles situations similar to **method overloading**.

## 2. What is Method Overloading?

Method overloading means defining multiple methods with the same name but different parameter lists.

For example, in languages such as Java, we can define:

- `add(a, b)`
- `add(a, b, c)`
- `add(a, b, c, d)`

The language selects the appropriate method based on the arguments passed.

### Does Python support traditional method overloading?

**No.** Python does not support traditional method overloading based on different parameter counts.

If we define multiple methods with the same name in one class, the latest definition replaces the previous one.

Instead, Python provides flexible argument handling using:

1. Default arguments
2. Variable-length arguments (`*args`)

These techniques help us achieve similar behaviour.

---

## 3. Concept 1: Default Arguments

A default argument is a parameter that already has a value if the caller does not provide one.

### Example

```python
def add(a, b, c=0):
    return a + b + c
```

Here:
- `a` and `b` are required parameters.
- `c` is an optional parameter.
- If `c` is not provided, Python uses `0`.

### Function calls

```python
print(add(5, 10))
print(add(5, 10, 20))
```

Output:

```text
15
35
```

### Execution flow

**First call:**

```python
add(5, 10)
```

Python assigns:
- `a = 5`
- `b = 10`
- `c = 0` (default value)

Result: `5 + 10 + 0 = 15`

**Second call:**

```python
add(5, 10, 20)
```

Python assigns:
- `a = 5`
- `b = 10`
- `c = 20`

Result: `5 + 10 + 20 = 35`

### When is it useful?

Use default arguments when a function has a few optional parameters with sensible default values.

---

## 4. Concept 2: Variable-Length Arguments (`*args`)

Sometimes we don't know how many arguments the user will pass.

Python provides `*args` to handle a variable number of positional arguments.

### Example

```python
def multiply(a, b, *args):
    result = a * b

    for item in args:
        result = result * item

    return result
```

### What does `*args` do?

- `a` receives the first argument.
- `b` receives the second argument.
- `args` collects all remaining positional arguments into a tuple.

For example:

```python
multiply(2, 3, 4, 5)
```

Python assigns:

```text
a = 2
b = 3
args = (4, 5)
```

The loop processes each remaining value.

Calculation:

```text
2 * 3 = 6
6 * 4 = 24
24 * 5 = 120
```

Result: `120`

### Important points

- `*args` is a tuple.
- It allows a function to accept any number of additional positional arguments.
- In `multiply(a, b, *args)`, at least two arguments are required.
- The name `args` is conventional; the `*` is what matters.

---

## 5. Complete Task Implementation

```python
class Calculator:

    def add(self, a, b, c=0):
        return a + b + c

    def multiply(self, a, b, *args):
        result = a * b

        for item in args:
            result = result * item

        return result


cal = Calculator()

print(cal.add(5, 10))
print(cal.add(5, 10, 20))

print(cal.multiply(2, 3))
print(cal.multiply(2, 3, 4))
print(cal.multiply(2, 3, 4, 5))
```

### Expected output

```text
15
35
6
24
120
```

---

## 6. Difference Between Default Arguments and `*args`

| Feature | Default Arguments | `*args` |
|---|---|---|
| Purpose | Make specific parameters optional | Accept extra positional arguments |
| Number of values | Usually a fixed number of parameters | Variable number of extra values |
| Storage | Individual variables | Tuple |
| Example | `add(a, b, c=0)` | `multiply(a, b, *args)` |

### When should we use each?

- Use **default arguments** when you know which parameters are optional.
- Use **`*args`** when the number of additional arguments can vary.

---

## 7. Common Mistakes

1. **Forgetting the default value**

   `def add(a, b, c)` requires three arguments. To make `c` optional, use `c=0`.

2. **Forgetting to unpack `*args` conceptually**

   `args` is a tuple, not a single number. Use a loop to process its elements.

3. **Using the wrong class naming convention**

   Prefer `Calculator` over `calculator`. Python convention uses PascalCase for class names.

4. **Not returning the result**

   Use `return` when the caller needs to reuse the calculated result.

5. **Forgetting the minimum argument requirement**

   `multiply(a, b, *args)` requires at least two positional arguments.

---

## 8. Key Takeaways

- Python does not support traditional method overloading by defining multiple same-name methods with different signatures.
- Default arguments make selected parameters optional.
- `*args` accepts a variable number of positional arguments.
- `*args` stores extra positional arguments in a tuple.
- Both techniques help us implement flexible methods in Python.

## 9. Interview Questions

**Q1. Does Python support method overloading?**

No, not in the traditional sense of selecting different same-name methods based on parameter count or types.

**Q2. What happens if we define two methods with the same name in a class?**

The later definition replaces the earlier one.

**Q3. What is the difference between `*args` and a default argument?**

Default arguments provide predefined values for optional parameters, while `*args` collects additional positional arguments into a tuple.

**Q4. What is the type of `args` inside a function?**

Tuple.

**Q5. Can we use both default arguments and `*args` in one function?**

Yes, provided the parameter order follows Python's parameter rules.

---

