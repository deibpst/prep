# 061 — Predict: elif order
**Level:** L06 Conditionals · **Type:** Predict · **Twin of:** 060

## Task
Read the code below **without running it**. What does it print?

```python
n = 15
if n % 3 == 0:
    print("three")
elif n % 5 == 0:
    print("five")
else:
    print("neither")
if n > 10:
    print("A")
if n > 5:
    print("B")
elif n > 0:
    print("C")
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>In an if/elif chain, only ONE branch runs.</details>
<details><summary>Hint 2</summary>Two separate `if`s can both run. An `elif` is skipped when the `if` above it was True.</details>

## Check
`python3 check.py`
