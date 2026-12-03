# Python Functions

## 1. Introduction to Functions

A function is a reusable block of code that performs a specific task.

Instead of writing the same code repeatedly, we can define a function once and call it whenever required.

### Advantages of Functions
- Code reusability.
- Reduces code repetition.
- Makes programs easier to understand.
- Makes debugging easier.
- Divides large programs into smaller parts.

---

## 2. Types of Functions

Python functions are mainly divided into two types:

### 1. Built-in Functions

These are predefined functions provided by Python.

Examples:

```python
print("Hello Python")

a = [10, 20, 30, 40]

print(len(a))
print(sum(a))
print(max(a))
print(min(a))
print(sorted(a))
```

### Important Built-in Functions

| Function | Description |
|---|---|
| `print()` | Displays output. |
| `input()` | Takes input from the user. |
| `len()` | Returns the number of elements. |
| `type()` | Returns the data type. |
| `sum()` | Returns the sum of elements. |
| `max()` | Returns the maximum value. |
| `min()` | Returns the minimum value. |
| `sorted()` | Returns sorted elements. |
| `range()` | Generates a sequence of numbers. |
| `abs()` | Returns the absolute value. |
| `round()` | Rounds a number. |
| `int()` | Converts into an integer. |
| `float()` | Converts into a float. |
| `str()` | Converts into a string. |

### 2. User-defined Functions

These are functions created by programmers using the `def` keyword.

Example:

```python
def greet():
    print("Hello Python")

greet()
```

Output:

```text
Hello Python
```

---

## 3. Function Definition and Function Call

### Function Definition

A function definition means creating a function using the `def` keyword.

### Syntax

```python
def function_name():
    statements
```

Example:

```python
def display():
    print("Welcome to Python")
```

### Function Call

A function call means executing the function.

Example:

```python
def display():
    print("Welcome to Python")

display()
```

Output:

```text
Welcome to Python
```

**Note:** Defining a function does not execute it. We must call the function to execute its statements.

---

## 4. Function with Parameters

Parameters are variables specified inside the function definition.

They allow us to pass values into a function.

Example:

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

Output:

```text
30
```

Here:
- `a` and `b` are parameters.
- `10` and `20` are arguments.

---

## 5. Function with Return Statement

The `return` statement sends a value back to the function caller.

Example:

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

Output:

```text
30
```

### Difference Between print() and return

| print() | return |
|---|---|
| Displays output on the screen. | Sends a value back to the caller. |
| Does not return the displayed value. | Returns a value that can be stored. |
| Used for displaying information. | Used for returning results. |

---

## 6. Types of Function Arguments

### 1. Positional Arguments

Arguments are assigned according to their position.

```python
def student(name, age):
    print(name)
    print(age)

student("Kishor", 20)
```

Output:

```text
Kishor
20
```

### 2. Keyword Arguments

Arguments are passed using parameter names.

```python
def student(name, age):
    print(name)
    print(age)

student(age=20, name="Kishor")
```

Output:

```text
Kishor
20
```

### 3. Default Arguments

A default value is assigned to a parameter.

```python
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Kishor")
```

Output:

```text
Hello Student
Hello Kishor
```

### 4. Variable-Length Arguments (*args)

Used when the number of arguments is not fixed.

```python
def add(*numbers):
    print(sum(numbers))

add(10, 20)
add(10, 20, 30, 40)
```

Output:

```text
30
100
```

**Note:** `*args` collects positional arguments into a tuple.

---

## 7. Scope of Variables

Scope refers to the area of a program where a variable can be accessed.

Python has two important types of variable scope.

### 1. Local Variables

A variable declared inside a function is called a local variable.

It can normally be accessed only inside that function.

Example:

```python
def display():
    a = 10
    print(a)

display()
```

Output:

```text
10
```

### 2. Global Variables

A variable declared outside a function is called a global variable.

It can be accessed inside and outside functions.

Example:

```python
a = 100

def display():
    print(a)

display()

print(a)
```

Output:

```text
100
100
```

### Global Keyword

The `global` keyword allows us to modify a global variable inside a function.

Example:

```python
a = 10

def change():
    global a
    a = 50

change()

print(a)
```

Output:

```text
50
```

### Difference Between Local and Global Variables

| Local Variable | Global Variable |
|---|---|
| Declared inside a function. | Declared outside a function. |
| Accessible within its scope. | Accessible throughout the module, subject to scope rules. |
| Normally cannot be accessed outside its function. | Can be accessed inside and outside functions. |

---

## 8. Recursive Functions

Recursion is a programming technique in which a function calls itself.

A recursive function must have:

1. Base condition – stops the recursion.
2. Recursive call – function calls itself.

### Example 1: Factorial Using Recursion

Factorial means multiplying a number by all positive integers smaller than it.

Example:

```text
5! = 5 × 4 × 3 × 2 × 1

5! = 120
```

Python Program:

```python
def factorial(n):

    if n == 0 or n == 1:
        return 1

    else:
        return n * factorial(n - 1)

print(factorial(5))
```

Output:

```text
120
```

### Explanation

```text
factorial(5)
= 5 * factorial(4)
= 5 * 4 * factorial(3)
= 5 * 4 * 3 * factorial(2)
= 5 * 4 * 3 * 2 * factorial(1)
= 120
```

### Example 2: Fibonacci Series Using Recursion

Fibonacci series is a sequence in which each number is the sum of the previous two numbers.

Sequence:

```text
0, 1, 1, 2, 3, 5, 8, 13
```

Python Program:

```python
def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(7):
    print(fibonacci(i), end=" ")
```

Output:

```text
0 1 1 2 3 5 8
```

**Important:** A recursive function must have a proper base condition. Otherwise, it may result in a `RecursionError`.

---

## 9. Important Points to Remember

- `def` is used to define a function.
- A function executes only when it is called.
- Parameters are variables in a function definition.
- Arguments are values passed during a function call.
- `return` sends a value back to the caller.
- Local variables are declared inside functions.
- Global variables are declared outside functions.
- `global` allows modification of global variables.
- Recursion means a function calling itself.
- A base condition stops recursion.

---

## 10. Practice Programs

1. Add two numbers using a function.
2. Find the square of a number using a function.
3. Find the largest of three numbers using a function.
4. Check whether a number is even or odd using a function.
5. Find factorial using recursion.
6. Generate Fibonacci series using recursion.
7. Demonstrate local and global variables.
8. Create a function to calculate the sum of list elements.
9. Create a function to check whether a number is prime.
10. Create a function using default arguments.

---

## Conclusion

Functions are an important concept in Python programming. They help programmers write reusable, organized, and maintainable code.

Understanding function definitions, function calls, arguments, return statements, variable scope, and recursion provides a strong foundation for advanced Python programming.
