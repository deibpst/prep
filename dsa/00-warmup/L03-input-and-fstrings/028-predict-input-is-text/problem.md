# 028 — Predict: input gives text
**Level:** L03 input() and f-strings · **Type:** Predict · **Twin of:** 011

## Task
`input()` always gives you a **string**. Pretend the user typed `5` and then `6`. Read the code below **without running it**. What does it print?

```python
x = "5"   # what input() would give you
y = "6"
print(x + y)
print(int(x) + int(y))
print(x * 3)
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>What does `+` do with two strings?</details>
<details><summary>Hint 2</summary>Strings glue together. Only after `int()` do they add like numbers.</details>

## Check
`python3 check.py`
