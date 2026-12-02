# Python List Comprehension and Dictionary Iteration

## 1. Introduction

In Python, we can use loops to access, modify and create collections of data.

In this topic, we will learn:

1. Doubling numbers using a for loop.
2. List comprehension.
3. Iterating through dictionaries.
4. Creating dictionaries using two lists.
5. List comprehension with conditions.

---

## 2. Doubling Numbers Using For Loop

We can use a for loop and `append()` to create a new list containing doubled values.

### Example

```python
l = [1, 2, 3, 4, 5]
dl = []

for num in l:
    dl.append(num * 2)

print(dl)
```

**Output:**

```text
[2, 4, 6, 8, 10]
```

### Explanation

- `l` contains the original numbers.
- `dl = []` creates an empty list.
- `for num in l` accesses each element.
- `num * 2` doubles each number.
- `append()` adds the result to the new list.

---

## 3. List Comprehension

List comprehension is a shorter way of creating a new list using an existing iterable.

Instead of writing multiple lines using a for loop, we can write the logic in a single line.

### Syntax

```python
new_list = [expression for item in iterable]
```

### Example: Finding Cubes of Numbers

```python
l = [1, 2, 3, 4, 5]

dl = [num**3 for num in l]

print(dl)
```

**Output:**

```text
[1, 8, 27, 64, 125]
```

### Explanation

- `num` takes each element from the list.
- `num**3` calculates the cube of each number.
- The resulting values are automatically stored in a new list.

### Difference Between Normal For Loop and List Comprehension

**Using For Loop:**

```python
l = [1, 2, 3, 4, 5]
dl = []

for num in l:
    dl.append(num * 2)

print(dl)
```

**Using List Comprehension:**

```python
l = [1, 2, 3, 4, 5]

dl = [num * 2 for num in l]

print(dl)
```

Both produce:

```text
[2, 4, 6, 8, 10]
```

---

## 4. Iterating Through a Dictionary

A dictionary stores data in key-value pairs.

We can use the `items()` method to access both keys and values using a for loop.

### Example

```python
subjectmarks = {
    "NA": 15,
    "SIGNALS": 15,
    "AC": 10,
    "maths": 15
}

for subject, marks in subjectmarks.items():
    print(f"{subject} - {marks}")
```

**Output:**

```text
NA - 15
SIGNALS - 15
AC - 10
maths - 15
```

### Explanation

- `subjectmarks` is a dictionary.
- `items()` returns both keys and values.
- `subject` stores the dictionary key.
- `marks` stores the corresponding value.
- The loop accesses each key-value pair.

### Important Dictionary Methods

| Method | Description |
|---|---|
| `keys()` | Returns all keys. |
| `values()` | Returns all values. |
| `items()` | Returns key-value pairs. |
| `get()` | Returns the value of a specified key. |
| `update()` | Updates dictionary elements. |
| `pop()` | Removes an element using its key. |

---

## 5. Creating a Dictionary Using Two Lists

We can create a dictionary using two separate lists.

One list contains keys, and another list contains values.

### Example

```python
subject = ["NA", "SIGNALS", "AC"]
marks = [15, 15, 10]

subjectmarks = {}

for i in range(len(subject)):
    subjectmarks[subject[i]] = marks[i]

print(subjectmarks)
```

**Output:**

```text
{'NA': 15, 'SIGNALS': 15, 'AC': 10}
```

### Explanation

- `subject` contains dictionary keys.
- `marks` contains corresponding values.
- `len(subject)` returns the number of subjects.
- `range()` generates the index values.
- `subject[i]` accesses each subject.
- `marks[i]` accesses the corresponding marks.
- Both are stored as key-value pairs in `subjectmarks`.

### Important Point

The two lists should have matching elements for this approach to work correctly.

### Alternative Method: Using zip()

Python provides the `zip()` function to combine two lists.

```python
subject = ["NA", "SIGNALS", "AC"]
marks = [15, 15, 10]

subjectmarks = dict(zip(subject, marks))

print(subjectmarks)
```

**Output:**

```text
{'NA': 15, 'SIGNALS': 15, 'AC': 10}
```

---

## 6. List Comprehension with If Condition

We can use an `if` condition inside list comprehension to filter elements.

### Syntax

```python
new_list = [expression for item in iterable if condition]
```

### Example: Finding Squares of Odd Numbers

```python
l = [x for x in range(1, 11)]

dl = [x**2 for x in l if x % 2 != 0]

print(dl)
```

**Output:**

```text
[1, 9, 25, 49, 81]
```

### Explanation

**First line:**

```python
l = [x for x in range(1, 11)]
```

Creates a list containing numbers from 1 to 10.

**Second line:**

```python
dl = [x**2 for x in l if x % 2 != 0]
```

- `x**2` calculates the square.
- `for x in l` accesses each number.
- `x % 2 != 0` checks whether the number is odd.
- Only odd numbers are selected.
- Their squares are stored in a new list.

### Example: Extract Even Numbers

```python
l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even = [x for x in l if x % 2 == 0]

print(even)
```

**Output:**

```text
[2, 4, 6, 8, 10]
```

### Example: Extract Odd Numbers

```python
l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

odd = [x for x in l if x % 2 != 0]

print(odd)
```

**Output:**

```text
[1, 3, 5, 7, 9]
```

---

## 7. Important Points to Remember

1. List comprehension provides a shorter way to create lists.
2. `append()` adds elements to an existing list.
3. `items()` accesses both keys and values in a dictionary.
4. `keys()` returns dictionary keys.
5. `values()` returns dictionary values.
6. `len()` returns the number of elements.
7. `range()` generates a sequence of numbers.
8. `zip()` combines corresponding elements from multiple iterables.
9. An `if` condition in list comprehension filters elements.
10. `**` is the exponentiation operator.
11. `%` is the modulus operator (returns the remainder).

---

## 8. Practice Questions

Try solving these questions to improve your Python programming skills.

| No. | Question | Concept |
|---|---|---|
| 1 | Double every number in a list. | For Loop |
| 2 | Find the cube of every number in a list. | List Comprehension |
| 3 | Find the square of numbers from 1 to 10. | List Comprehension |
| 4 | Extract even numbers from a list. | If Condition |
| 5 | Extract odd numbers from a list. | If Condition |
| 6 | Find numbers greater than 10 from a list. | Filtering |
| 7 | Create a dictionary using two lists. | Dictionary |
| 8 | Print all keys and values of a dictionary. | `items()` |
| 9 | Find the sum of all values in a dictionary. | Dictionary and Loop |
| 10 | Create a list containing squares of even numbers from 1 to 20. | List Comprehension |

---

## 9. Conclusion

In this topic, we learned how to work with lists and dictionaries using loops and list comprehension.

### Topics Covered

- For loop with `append()`.
- List comprehension.
- Dictionary iteration using `items()`.
- Creating dictionaries using two lists.
- Using `zip()`.
- List comprehension with conditions.
- Filtering even and odd numbers.

**Next Topic:** Nested List Comprehension and Dictionary Comprehension.
