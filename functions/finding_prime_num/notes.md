# Check Prime Number Using Function in Python

## 1. Introduction

A **prime number** is a number greater than 1 that has exactly two factors:

1. 1
2. The number itself.

Examples:

- Prime numbers: 2, 3, 5, 7, 11, 13, 17, 19.
- Non-prime numbers: 1, 4, 6, 8, 9, 10, 12.

**Note:** 1 is neither prime nor composite.

---

## 2. Python Program

```python
def prime_num(num):

    if num <= 1:
        print("It is not a prime number")

    else:
        for i in range(2, num):

            if num % i == 0:
                print("It is not a prime number")
                break

        else:
            print("It is a prime number")


n = int(input("Enter a number: "))
prime_num(n)
```

---

## 3. Explanation of the Program

### Step 1: Function Definition

```python
def prime_num(num):
```

- `def` is used to define a function.
- `prime_num` is the function name.
- `num` is the parameter that receives the number.

### Step 2: Check Whether the Number Is Less Than or Equal to 1

```python
if num <= 1:
    print("It is not a prime number")
```

Numbers less than or equal to 1 are not prime numbers.

### Step 3: Using for Loop

```python
for i in range(2, num):
```

The loop checks whether the number is divisible by any integer starting from 2 up to `num - 1`.

### Step 4: Using Modulus Operator

```python
if num % i == 0:
```

- `%` is the modulus operator.
- It returns the remainder after division.
- If the remainder is 0, the number is divisible by `i`.
- Therefore, the number is not prime.

### Step 5: Using break

```python
break
```

If a divisor is found, the loop stops immediately because the number is not prime.

### Step 6: for-else Statement

```python
else:
    print("It is a prime number")
```

The `else` block executes only when the `for` loop finishes normally without encountering a `break`.

Therefore, if no divisor is found, the number is prime.

### Step 7: Function Call

```python
n = int(input("Enter a number: "))
prime_num(n)
```

- `input()` accepts a number from the user.
- `int()` converts the input into an integer.
- `prime_num(n)` calls the function.

---

## 4. Example Outputs

### Example 1: Prime Number

```text
Enter a number: 7
It is a prime number
```

Explanation:

7 is divisible only by 1 and 7.

### Example 2: Non-Prime Number

```text
Enter a number: 10
It is not a prime number
```

Explanation:

10 is divisible by 2 and 5.

### Example 3: Number Less Than or Equal to 1

```text
Enter a number: 1
It is not a prime number
```

---

## 5. Important Concepts Used

| Concept | Purpose |
|---|---|
| `def` | Defines a function. |
| Function parameter | Receives the input value. |
| `if-else` | Checks conditions. |
| `for` loop | Checks possible divisors. |
| `range()` | Generates numbers from 2 to `num - 1`. |
| `%` | Checks the remainder. |
| `break` | Stops the loop when a divisor is found. |
| `for-else` | Executes else if the loop finishes without break. |
| `input()` | Accepts user input. |
| `int()` | Converts input into an integer. |

---

## 6. Important Concept: for-else in Python

Python allows us to use `else` with a `for` loop.

Syntax:

```python
for variable in sequence:

    if condition:
        break

else:
    statements
```

**Important:**

- If the loop encounters `break`, the `else` block will not execute.
- If the loop finishes normally without `break`, the `else` block executes.

In this program:

- If a divisor is found → `break` executes → Not prime.
- If no divisor is found → `else` executes → Prime.

---

## 7. Time Complexity

The current program checks divisors from 2 to `num - 1`.

- Best case: O(1), when the number is less than or equal to 1 or a divisor is found immediately.
- Worst case: O(n), when the number is prime.

An optimized approach checks divisors only up to the square root of the number, reducing the worst-case time complexity to O(√n).

---

## 8. Conclusion

This program demonstrates how to check whether a number is prime using a user-defined function.

It uses conditional statements, loops, the modulus operator, `break`, and the `for-else` concept.

It is a useful example for understanding how functions and loops work together in Python.
