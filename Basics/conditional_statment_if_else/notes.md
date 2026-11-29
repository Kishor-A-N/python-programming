# Python Conditional Statements

## 1. What are Conditional Statements?

Conditional statements are used to make decisions in a Python program.

They execute different blocks of code depending on whether a condition is `True` or `False`.

For example:
- If a person is eligible, display an eligible message.
- If a person is not eligible, display a not eligible message.

Python provides the following conditional statements:

1. `if`
2. `if-else`
3. `if-elif-else`
4. Nested if
5. Match-case

---

## 2. if Statement

The `if` statement executes a block of code only when the given condition is True.

### Syntax

```python
if condition:
    statement
```

### Example

```python
age = 20

if age >= 18:
    print("Eligible to vote")
```

**Output:**

```text
Eligible to vote
```

**Explanation:**

- Python checks whether age is greater than or equal to 18.
- If the condition is True, the statement is executed.
- If False, the statement is skipped.

---

## 3. if-else Statement

The `if-else` statement is used when we have two possible outcomes.

- If the condition is True, the `if` block executes.
- If the condition is False, the `else` block executes.

### Syntax

```python
if condition:
    statement1
else:
    statement2
```

### Example

```python
age = int(input("Enter your age: "))

if age >= 18:
    print("Adult")
else:
    print("Minor")
```

**Output 1:**

```text
Enter your age: 20
Adult
```

**Output 2:**

```text
Enter your age: 15
Minor
```

---

## 4. if-elif-else Statement

The `if-elif-else` statement is used when we need to check multiple conditions.

- `if` checks the first condition.
- `elif` checks additional conditions.
- `else` executes when all previous conditions are False.

### Syntax

```python
if condition1:
    statement1
elif condition2:
    statement2
elif condition3:
    statement3
else:
    statement4
```

### Example

```python
marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")
```

**Output:**

```text
Enter marks: 85
Grade B
```

**Explanation:**

Python checks the conditions from top to bottom. Once a condition becomes True, its block executes and the remaining conditions are skipped.

---

## 5. Nested if Statement

A nested if means writing an `if` statement inside another `if` or `else` statement.

It is useful when we need to check one condition inside another condition.

### Syntax

```python
if condition1:
    if condition2:
        statement1
    else:
        statement2
else:
    statement3
```

### Example: Ticket Pricing System

```python
gender = input("Enter gender: ")
age = int(input("Enter age: "))

if gender == "female":
    print("Ticket is free")
else:
    if age < 5:
        print("Ticket is free")
    elif age >= 60:
        print("Ticket is discount")
    elif age < 12:
        print("Ticket is half")
    else:
        print("Ticket is full")
```

**Explanation:**

1. First, the program checks the gender.
2. If gender is female, the ticket is free.
3. Otherwise, it checks the age.
4. If age is below 5, the ticket is free.
5. If age is 60 or above, the ticket has a discount.
6. If age is below 12, the ticket is half price.
7. Otherwise, the ticket is full price.

---

# 6. Comparison Operators

Comparison operators are used to compare two values.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `a == b` |
| `!=` | Not equal to | `a != b` |
| `>` | Greater than | `a > b` |
| `<` | Less than | `a < b` |
| `>=` | Greater than or equal to | `a >= b` |
| `<=` | Less than or equal to | `a <= b` |

### Example

```python
a = 10
b = 20

print(a == b)
print(a != b)
print(a < b)
print(a > b)
print(a <= b)
print(a >= b)
```

**Output:**

```text
False
True
True
False
True
False
```

---

# 7. Logical Operators

Logical operators are used to combine multiple conditions.

Python provides three logical operators.

### 1. AND Operator

Returns True only when both conditions are True.

```python
age = 25

if age >= 18 and age <= 60:
    print("Eligible")
```

**Output:**

```text
Eligible
```

### 2. OR Operator

Returns True when at least one condition is True.

```python
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")
```

**Output:**

```text
Weekend
```

### 3. NOT Operator

Reverses the result of a condition.

```python
a = 10

if not a == 20:
    print("a is not 20")
```

**Output:**

```text
a is not 20
```

### Logical Operators Truth Table

| A | B | A and B | A or B |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

---

# 8. Membership Operators

Membership operators check whether a value exists in a sequence.

There are two membership operators:

- `in`
- `not in`

### Example

```python
fruits = ["apple", "banana", "orange"]

if "apple" in fruits:
    print("Apple is available")

if "mango" not in fruits:
    print("Mango is not available")
```

**Output:**

```text
Apple is available
Mango is not available
```

### Explanation

- `in`: Returns True if the specified value exists in a sequence.
- `not in`: Returns True if the specified value does not exist in a sequence.

---

# 9. Identity Operators

Identity operators check whether two variables refer to the same object in memory.

There are two identity operators:

- `is`
- `is not`

### Example

```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)
print(a is c)
print(a is not c)
```

**Output:**

```text
True
False
True
```

### Explanation

- `is`: Returns True if both variables refer to the same object.
- `is not`: Returns True if both variables refer to different objects.

**Important:**

- `==` checks whether two values are equal.
- `is` checks whether two variables refer to the same object.

---

# 10. Match-Case Statement (Switch-Case)

The `match-case` statement was introduced in Python 3.10.

It is used to compare a value against multiple possible patterns and execute the matching block of code.

It is similar to the switch-case statement in C, C++ and Java.

### Syntax

```python
match variable:
    case value1:
        statement1
    case value2:
        statement2
    case value3:
        statement3
    case _:
        default_statement
```

### Example 1: Day Selection

```python
day = int(input("Enter day number: "))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")
```

**Output:**

```text
Enter day number: 3
Wednesday
```

### Explanation

1. `match` checks the given variable.
2. `case` compares the variable with different values.
3. When a matching case is found, its statement executes.
4. `case _` acts as the default case when no other case matches.

### Example 2: Simple Calculator

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

match operator:
    case "+":
        print("Addition:", a + b)
    case "-":
        print("Subtraction:", a - b)
    case "*":
        print("Multiplication:", a * b)
    case "/":
        if b != 0:
            print("Division:", a / b)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid operator")
```

**Output:**

```text
Enter first number: 10
Enter second number: 5
Enter operator (+, -, *, /): +
Addition: 15
```

### Important Points

1. `match` is used to check a variable against different patterns.
2. `case` defines different possible matches.
3. `case _` is used as the default case.
4. Python 3.10 or later is required.
5. Unlike C switch statements, Python match-case does not require `break` after each case.
6. Match-case also supports advanced pattern matching.

---

# 11. Important Points to Remember

1. `if` is used to check a condition.
2. `else` executes when the if condition is False.
3. `elif` is used to check multiple conditions.
4. Nested if means an if statement inside another conditional block.
5. Python uses indentation to identify code blocks.
6. A colon (`:`) is required after if, elif, else, match and case.
7. Conditions generally evaluate to either True or False.
8. Logical operators help combine multiple conditions.
9. Only the first matching block executes in an if-elif-else chain.
10. Comparison operators are used to compare values.
11. Match-case is available from Python 3.10 onwards.

---

# 12. Difference Between Conditional Statements

| Statement | Purpose |
|---|---|
| if | Checks one condition |
| if-else | Checks one condition with two outcomes |
| if-elif-else | Checks multiple conditions |
| Nested if | Checks conditions inside other conditions |
| match-case | Matches a value against different patterns |

---

# 13. Conclusion

Conditional statements are one of the most important concepts in Python programming.

They help programs make decisions based on user input and different conditions.

They are widely used in:

- Login systems
- Ticket booking systems
- Student grading systems
- Age verification
- Banking applications
- Calculator programs
- Real-world decision-making programs

**Topic Completed: Python Conditional Statements.**
