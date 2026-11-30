# Python While Loop

## 1. What is a While Loop?

A `while` loop is used to execute a block of code repeatedly as long as a given condition is `True`.

**Syntax:**

```python
while condition:
    # statements
    increment/decrement
```

- `while` – Keyword used to create a loop.
- `condition` – Checks whether the condition is True or False.
- Statements – Code executed repeatedly.
- Increment/Decrement – Updates the variable.

## 2. Example 1: Print Numbers from 10 to 1

```python
i = 10

while i >= 1:
    print(i)
    i -= 1
```

**Output:**
```text
10
9
8
7
6
5
4
3
2
1
```

**Explanation:**

1. Initially, `i = 10`.
2. The condition `i >= 1` is checked.
3. If the condition is True, the number is printed.
4. `i -= 1` decreases the value by 1.
5. The loop continues until the condition becomes False.

Here, `i -= 1` is called **decrement**.

## 3. Example 2: Infinite While Loop

```python
i = 1

while i >= 1:
    print(i)
    i += 1
```

**Explanation:**

1. Initially, `i = 1`.
2. The condition `i >= 1` is True.
3. The value is printed.
4. `i += 1` increases the value by 1.
5. The condition always remains True.

**Output:**

```text
1
2
3
4
5
...
```

This is called an **Infinite Loop** because the condition never becomes False.

To stop it, use a condition that eventually becomes False.

## 4. Example 3: Seat Booking System Using While Loop

```python
seat = 5

while seat > 0:
    print(f"{seat} seat available")

    booking = input("Do you want to book a seat? ").lower()

    if booking == "yes":
        ticket = int(input("Number of tickets: "))
        seat -= ticket
        print("Seat is booked")

    else:
        print("No seat is booked")

print("All seats are booked")
```

**Explanation:**

1. Initially, 5 seats are available.
2. The condition `seat > 0` checks whether seats are available.
3. The user is asked whether they want to book a seat.
4. If the user enters `yes`, the number of tickets is requested.
5. The booked tickets are subtracted from available seats.
6. The loop continues until all seats are booked.

**Example Output:**

```text
5 seat available
Do you want to book a seat? yes
Number of tickets: 2
Seat is booked

3 seat available
Do you want to book a seat? yes
Number of tickets: 3
Seat is booked

All seats are booked
```

**Important:** This is a basic demonstration. In a real booking program, validate that the requested ticket count is positive and does not exceed the available seats.

## 5. Increment and Decrement Operators

### Increment

Increases the value by 1.

```python
i = 1
i += 1
print(i)
```

Output:
```text
2
```

### Decrement

Decreases the value by 1.

```python
i = 10
i -= 1
print(i)
```

Output:
```text
9
```

## 6. Important Points to Remember

- A while loop executes as long as its condition is True.
- Always check the loop condition carefully.
- Update the variable inside the loop when necessary.
- If the condition never becomes False, an infinite loop occurs.
- Indentation is important in Python.
- A while loop is useful when the number of repetitions is not known in advance.

## 7. Difference Between For Loop and While Loop

| For Loop | While Loop |
|---|---|
| Used to iterate over a sequence or range. | Used to repeat code based on a condition. |
| Generally used when iterations are known. | Generally used when iterations are unknown. |
| Increment is usually handled automatically with `range()`. | Variable updates are generally written manually. |

## 8. Practice Questions

1. Print numbers from 1 to 10 using a while loop.
2. Print even numbers from 1 to 50.
3. Print odd numbers from 1 to 50.
4. Print numbers from 20 to 1.
5. Calculate the sum of numbers from 1 to 10.
6. Print the multiplication table of a given number.
7. Find the factorial of a number using a while loop.
8. Create a simple ATM withdrawal system using a while loop.
9. Create a ticket booking system using a while loop.
10. Reverse a number using a while loop.

---

**Conclusion:**

The `while` loop is an important looping concept in Python. It is useful for repeated operations such as counting, ticket booking, ATM systems, and menu-driven programs.
