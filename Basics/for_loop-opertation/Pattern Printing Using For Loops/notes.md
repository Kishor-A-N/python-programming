# Python Pattern Printing Using For Loops

## 1. Introduction

Pattern printing in Python is used to display different shapes and designs using symbols, numbers, or characters.

We can use:
- `for` loop
- `range()` function
- String multiplication (`*`)

## 2. Increasing Star Pattern

### Code

```python
num = 5

for i in range(0, num+1):
    print(i * '*')
```

### Output

```text
*
**
***
****
*****
```

### Explanation

- `num = 5` defines the maximum number of stars.
- `range(0, num+1)` generates numbers from 0 to 5.
- `i * '*'` repeats the star character according to the value of `i`.
- `print()` displays each row on a new line.

## 3. Decreasing Star Pattern

### Code

```python
num = 5

for i in range(num, 0, -1):
    print(i * '*')
```

### Output

```text
*****
****
***
**
*
```

### Explanation

The `range()` function takes three arguments:

```python
range(start, stop, step)
```

- `start = num` → Starts from 5.
- `stop = 0` → Stops before reaching 0.
- `step = -1` → Decreases the value by 1.

Therefore, the number of stars decreases in every iteration.

## 4. Square Star Pattern

### Code

```python
num = 5

for i in range(1, 6):
    print(5 * '*')
```

### Output

```text
*****
*****
*****
*****
*****
```

### Explanation

- `range(1, 6)` executes the loop 5 times.
- `5 * '*'` prints five stars in each iteration.
- Every iteration generates one row.

Therefore, the output is a square pattern with 5 rows and 5 columns.

## 5. Important Concepts

| Concept | Description |
|---|---|
| `for` loop | Repeats a block of code |
| `range()` | Generates a sequence of numbers |
| `print()` | Displays output |
| `'*'` | Represents a string |
| `i * '*'` | Repeats a string `i` times |
| `-1` | Decreases the sequence by 1 |

## 6. Difference Between Patterns

| Pattern | Range | Result |
|---|---|---|
| Increasing | `range(0, num+1)` | Stars increase |
| Decreasing | `range(num, 0, -1)` | Stars decrease |
| Square | `range(1, 6)` | Same number of stars in every row |

## 7. Practice Questions

1. Print an increasing star pattern with 10 rows.
2. Print a decreasing star pattern with 7 rows.
3. Print a square pattern using `#` instead of `*`.
4. Print the following number pattern:

```text
1
12
123
1234
12345
```

5. Print the following decreasing number pattern:

```text
12345
1234
123
12
1
```

## 8. Key Takeaways

- Pattern printing improves logical thinking.
- `range()` controls loop iterations.
- String multiplication simplifies pattern printing.
- Positive step values increase the sequence.
- Negative step values decrease the sequence.
- `for` loops can generate different shapes and designs.

**Next Topic:** Pattern Printing Using Nested For Loops.
