# 025 — Predict: mixed types
**Level:** L02 Arithmetic · **Type:** Predict · **Twin of:** 015

## Task
Read the code below **without running it**. What does it print?

```python
a = "3"
b = 4
print(a * 2)
print(int(a) * 2)
print(float(b) / 2)
print(type(b // 2), type(b / 2))
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>A string times a number repeats the string.</details>
<details><summary>Hint 2</summary>`//` between two ints gives an int; `/` always gives a float.</details>

## Check
`python3 check.py`
