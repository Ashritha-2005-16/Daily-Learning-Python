# Daily-Learning-Python

Daily Python practice: loops, basics and more.

I am learning Python step by step and pushing my practice code here every day.

## Progress

| Day |        Date |                                 Topic |
|-----|       ------|                                -------|
| 01  | 27 Nov 2026 | for loop and while loop (20 examples) |
| 02  | 30 Nov 2026 |  Python Patterns                      |
| 03  | 01 Dec 2026 | Functions: prime, factorial, palindrome | 
## Day 01: Loops

### for loop
Used when you know how many times to repeat, or when going through a list or string.

```python
for i in range(1, 6):
    print(i)
```

- `range(start, stop, step)`: stop is not included
- Works on lists, strings and ranges

### while loop
Used to repeat until a condition becomes False.

```python
n = 1
while n <= 5:
    print(n)
    n += 1
```

- Always update the variable, or it becomes an infinite loop

### break and continue
- `break` stops the loop
- `continue` skips to the next round

## How to run

```
python day01_loops/loops_practice.py
```

## Goal
Learn one new Python topic every day and keep practising.
## Day 02 - Python Patterns

### 💻 Practice Programs

| S.No | Program |
|------|---------|
| 01 | Right-angled Triangle |
| 02 | Inverted Triangle |
| 03 | Right-aligned Triangle |
| 04 | Square Pattern |
| 05 | Pyramid Pattern |
| 06 | Diamond Pattern |
| 07 | Increasing Number Pattern |
| 08 | Repeated Number Pattern |
| 09 | Decreasing Number Pattern |
| 10 | Floyd's Triangle |

### Learning Progress
- [] Understand nested loops
- [] Learn star patterns
- [] Learn number patterns
- [] Practice 10 pattern programs

### Skills Developed
- Logical Thinking
- Nested Loop Implementation
- Pattern Recognition
- Python Programming
  
# Day 3: Functions

Date: 01 Dec 2026

## What I learned
- Writing functions with `def` and returning values with `return`
- Using loops inside functions
- Checking conditions to return `True` or `False`

## Programs
| Program | Idea |
|---------|------|
| Factorial | Multiply all numbers from 1 to n |
| Prime number | Check divisibility only up to the square root of n |
| Palindrome | Compare the text with its reverse, ignoring case and spaces |

## How to run
python functions.py

## Sample output
factorial(5) = 120
is_prime(17) = True
is_palindrome('Madam') = True

