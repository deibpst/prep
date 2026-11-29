# 050 — Predict: and / or / not
**Level:** L05 Booleans and comparisons · **Type:** Predict

## Task
Read the code below **without running it**. What does it print?

```python
a = True
b = False
print(a and b)
print(a or b)
print(not a)
print(not (a and b))
x = 7
print(x > 0 and x < 10)
print(x < 0 or x == 7)
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>`and` needs both sides True. `or` needs at least one. `not` flips.</details>
<details><summary>Hint 2</summary>Parentheses are worked out first. Do each line on paper.</details>

## Check
`python3 check.py`
