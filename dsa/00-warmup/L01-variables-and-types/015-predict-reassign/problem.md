# 015 — Predict: reassign and bool
**Level:** L01 Variables and types · **Type:** Predict · **Twin of:** 009

## Task
Read the code below **without running it**. What does it print?

```python
x = 5
x = "five"
print(x, type(x))
flag = True
print(flag)
print(int(True) + int(False))
print(str(False) + "!")
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>A variable can be given a new value, even a different type.</details>
<details><summary>Hint 2</summary>Only the last value assigned counts. `True` behaves like 1 and `False` like 0 when made into an int.</details>

## Check
`python3 check.py`
