# Python For Loop

## 1. Introduction to For Loop

A **for loop** in Python is used to execute a block of code repeatedly for each item in a sequence.

A sequence can be:
- List
- String
- Tuple
- Dictionary
- Set
- Range

### Syntax

```python
for variable in sequence:
    # statements
```

### Example

```python
for i in range(1, 6):
    print(i)
```

**Output:**
```text
1
2
3
4
5
```

---

## 2. For Loop Using Range()

The `range()` function generates a sequence of numbers.

### Syntax

```python
range(start, stop, step)
```

| Parameter | Description |
|---|---|
| start | Starting number |
| stop | Ending limit (excluded) |
| step | Difference between numbers |

### Example 1: Print numbers from 1 to 10

```python
for i in range(1, 11):
    print(i)
```

### Example 2: Print even numbers

```python
for i in range(2, 21, 2):
    print(i)
```

### Example 3: Reverse counting

```python
for i in range(10, 0, -1):
    print(i)
```

---

## 3. For Loop with List

A for loop can access each element of a list one by one.

```python
cities = ["bengaluru", "mysuru", "huballi", "mandya"]

for city in cities:
    print(city)
```

**Output:**
```text
bengaluru
mysuru
huballi
mandya
```

**Explanation:**
- `cities` is a list.
- `city` takes each element from the list.
- `print(city)` displays each city.

---

## 4. Enumerate() Function

The `enumerate()` function is used to access both the index and value of elements in a sequence.

### Syntax

```python
enumerate(sequence)
```

### Example

```python
cities = ["bengaluru", "mysuru", "huballi", "mandya"]

for index, city in enumerate(cities):
    print(f"City {index + 1}: {city}")
```

**Output:**
```text
City 1: bengaluru
City 2: mysuru
City 3: huballi
City 4: mandya
```

**Explanation:**
- `index` represents the position of the element.
- `city` represents the actual element.
- `index + 1` starts numbering from 1 instead of 0.

### Enumerate with Start

```python
for index, city in enumerate(cities, start=1):
    print(index, city)
```

---

## 5. Multiplication Table Using For Loop

A for loop can be used to generate multiplication tables.

```python
for j in range(1, 11):
    print(f"3 X {j} = {3*j}")
```

**Output:**
```text
3 X 1 = 3
3 X 2 = 6
3 X 3 = 9
3 X 4 = 12
3 X 5 = 15
3 X 6 = 18
3 X 7 = 21
3 X 8 = 24
3 X 9 = 27
3 X 10 = 30
```

**Explanation:**
- `range(1, 11)` generates numbers from 1 to 10.
- `j` stores each number.
- `3*j` calculates multiplication.

---

## 6. For Loop with Append()

The `append()` method is used to add elements to a list.

```python
name = "*"
namm = []

for i in range(1, 7):
    namm.append(name)
    print(namm)
```

**Output:**
```text
['*']
['*', '*']
['*', '*', '*']
['*', '*', '*', '*']
['*', '*', '*', '*', '*']
['*', '*', '*', '*', '*', '*']
```

**Explanation:**
- `namm = []` creates an empty list.
- `append(name)` adds `*` to the list.
- Every iteration adds one more `*`.
- `print(namm)` displays the updated list.

---

## 7. For Loop with String

A for loop can access each character of a string.

```python
name = "python"

for letter in name:
    print(letter)
```

**Output:**
```text
p
y
t
h
o
n
```

**Explanation:**
- `name` contains a string.
- `letter` takes each character one by one.
- `print(letter)` displays each character.

---

## 8. Counting Vowels Using For Loop

A for loop can be used to count vowels in a given name or sentence.

```python
vowels = "aeiouAEIOU"

name = input("Enter name: ")
count = 0

for letter in name:
    if letter in vowels:
        count += 1

print("Total vowels:", count)
```

**Example Output:**
```text
Enter name: Kishor
Total vowels: 2
```

**Explanation:**
1. `vowels` stores uppercase and lowercase vowels.
2. `name` accepts input from the user.
3. `count = 0` initializes the counter.
4. The for loop checks every character.
5. `if letter in vowels` checks whether the character is a vowel.
6. `count += 1` increases the count by one.
7. Finally, the total number of vowels is printed.

---

## 9. Difference Between For Loop and While Loop

| For Loop | While Loop |
|---|---|
| Used to iterate over a sequence. | Used to repeat while a condition is true. |
| Commonly used when the number of iterations is known. | Commonly used when the number of iterations is unknown. |
| Uses `for` keyword. | Uses `while` keyword. |
| Automatically moves to the next item. | Requires manual updates when using a counter. |

### For Loop

```python
for i in range(1, 6):
    print(i)
```

### While Loop

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

Both produce the same output.

---

## 10. Important Points to Remember

1. A for loop is used for iteration.
2. Python uses indentation to identify the loop body.
3. `range()` generates a sequence of numbers.
4. The ending value of `range()` is excluded.
5. `enumerate()` provides both index and value.
6. `append()` adds elements to a list.
7. A for loop can iterate through strings, lists, tuples and other iterables.
8. A loop variable changes automatically during each iteration.

---

## 11. Practice Questions

Try solving these questions to improve your Python programming skills.

| No. | Question | Concept |
|---|---|---|
| 1 | Print numbers from 1 to 100. | Range |
| 2 | Print numbers from 100 to 1. | Reverse loop |
| 3 | Print even numbers between 1 and 50. | Range |
| 4 | Print odd numbers between 1 and 50. | Range |
| 5 | Print the multiplication table of 5. | For loop |
| 6 | Find the sum of numbers from 1 to 100. | Counter |
| 7 | Count vowels in a sentence. | String |
| 8 | Print each element of a list. | List |
| 9 | Find the largest number in a list. | Conditional statement |
| 10 | Count how many times a number appears in a list. | List and counter |

### Pattern Printing

Try to print this pattern using a for loop.

```text
*
**
***
****
*****
```

---

## 12. Conclusion

The `for` loop is one of the most important concepts in Python. It helps reduce repetitive code and makes programs easier to understand.

It is commonly used with:

- `range()`
- `enumerate()`
- Lists
- Strings
- Conditional statements
- `append()`

**Next Topic:** Nested For Loops (for loops inside another for loop).
