# 013 — Predict: conversions
**Level:** L01 Variables and types · **Type:** Predict · **Twin of:** 011

## Task
Read the code below **without running it**. What does it print?

```python
x = float("2.5")
y = int(3.99)
z = float(4)
print(x, y, z)
print(int("10") + 5)
print(str(10) + "5")
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>`float()` makes a number with a dot. `int()` on a float does NOT round.</details>
<details><summary>Hint 2</summary>`int(3.99)` just drops the decimal part. `+` adds numbers but glues strings together.</details>

## Check
`python3 check.py`
