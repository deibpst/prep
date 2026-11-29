# 021 — Predict: operators
**Level:** L02 Arithmetic · **Type:** Predict · **Twin of:** 019

## Task
Read the code below **without running it**. What does it print?

```python
print(2 ** 3)
print(7 // 2, 7 % 2)
print(-7 // 2)
print(10 / 5)
print(2 + 3 * 4)
print((2 + 3) * 4)
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>`**` is power. `*` and `/` happen before `+` and `-`, unless there are parentheses.</details>
<details><summary>Hint 2</summary>`//` rounds DOWN, toward minus infinity, so a negative result goes further from zero.</details>

## Check
`python3 check.py`
