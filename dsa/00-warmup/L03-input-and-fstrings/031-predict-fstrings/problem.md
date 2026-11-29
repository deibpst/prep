# 031 — Predict: f-strings
**Level:** L03 input() and f-strings · **Type:** Predict · **Twin of:** 030

## Task
Read the code below **without running it**. What does it print?

```python
name = "Bo"
n = 3
print(f"{name} has {n} cats")
print(f"{n * 2} paws? No, {n * 4} paws")
print(f"{name}{name}")
price = 2.5
print(f"Total: {price * 2}")
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>Everything inside `{}` is calculated first, then put into the text.</details>
<details><summary>Hint 2</summary>Only the parts inside `{}` are code. Everything else is copied as it is.</details>

## Check
`python3 check.py`
