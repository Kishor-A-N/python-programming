# Python Break and Continue Statements

## 1. Introduction

In Python, `break` and `continue` are loop control statements.

They are used to change the normal execution of loops (`for` and `while`).

There are two important statements:

1. `break` – Terminates the loop completely.
2. `continue` – Skips the current iteration and moves to the next iteration.

---

## 2. Break Statement

### Definition

The `break` statement is used to terminate a loop immediately when a particular condition is satisfied.

After executing `break`, the program comes out of the loop.

### Syntax

```python
for variable in sequence:
    if condition:
        break
```

### Example 1: Break in For Loop

```python
for i in range(1, 11):
    if i == 5:
        break
    print(i)
```

### Output

```text
1
2
3
4
```

### Explanation

- The loop starts from 1.
- Numbers are printed until 4.
- When `i == 5`, the `break` statement executes.
- The loop terminates immediately.

### Example 2: Break in While Loop

```python
i = 1

while i <= 10:
    if i == 6:
        break
    print(i)
    i += 1
```

### Output

```text
1
2
3
4
5
```

### Explanation

When `i` becomes 6, the condition becomes true and the loop terminates.

---

## 3. Continue Statement

### Definition

The `continue` statement is used to skip the current iteration of a loop and move to the next iteration.

Unlike `break`, it does not terminate the entire loop.

### Syntax

```python
for variable in sequence:
    if condition:
        continue
    statements
```

### Example 1: Continue in For Loop

```python
for i in range(1, 11):
    if i == 5:
        continue
    print(i)
```

### Output

```text
1
2
3
4
6
7
8
9
10
```

### Explanation

- The loop starts from 1.
- When `i == 5`, the `continue` statement executes.
- The print statement is skipped for 5.
- The loop continues with 6.
- The remaining numbers are printed.

### Example 2: Print Only Odd Numbers Using Continue

```python
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)
```

### Output

```text
1
3
5
7
9
```

### Explanation

- `i % 2 == 0` checks whether the number is even.
- If the condition is true, `continue` skips that iteration.
- Only odd numbers are printed.

---

## 4. Difference Between Break and Continue

| Break | Continue |
|---|---|
| Terminates the entire loop. | Skips only the current iteration. |
| Control moves outside the loop. | Control moves to the next iteration. |
| Used to stop a loop. | Used to skip selected iterations. |
| Works with `for` and `while` loops. | Works with `for` and `while` loops. |

### Visual Representation

**Break:**

```text
Start Loop
    |
Check Condition
    |
Condition True?
    |
   Break
    |
Exit Loop
```

**Continue:**

```text
Start Loop
    |
Check Condition
    |
Condition True?
    |
 Continue
    |
Next Iteration
```

---

## 5. Practical Example

### Example: Searching for a Number

```python
numbers = [10, 20, 30, 40, 50]

search = 30

for num in numbers:
    if num == search:
        print("Number found")
        break
    print(num)
```

### Output

```text
10
20
Number found
```

### Explanation

- The loop checks each number in the list.
- When the required number is found, `break` terminates the loop.
- There is no need to check the remaining elements.

---

## 6. Important Points

- `break` immediately terminates the nearest enclosing loop.
- `continue` skips the remaining statements in the current iteration.
- Both statements work with `for` and `while` loops.
- They are useful for controlling loop execution.
- In nested loops, `break` and `continue` affect only the nearest enclosing loop.

---

## 7. Practice Questions

Try solving these programs using `break` and `continue`.

1. Print numbers from 1 to 20, but stop when the number reaches 12.
2. Print numbers from 1 to 20, skipping multiples of 3.
3. Find a particular number in a list using `break`.
4. Print all odd numbers between 1 and 50 using `continue`.
5. Take numbers as input continuously and stop when the user enters 0.
6. Print numbers from 1 to 100, but skip numbers divisible by 5.
7. Write a program to find the first even number in a list using `break`.

---

## 8. Key Takeaways

- `break` is used to exit a loop.
- `continue` is used to skip the current iteration.
- Both are loop control statements.
- They help control the execution of `for` and `while` loops.

**Next Topic:** Python `pass` Statement.
