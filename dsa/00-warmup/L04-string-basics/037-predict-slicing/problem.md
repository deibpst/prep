# 037 — Predict: slicing
**Level:** L04 String basics · **Type:** Predict · **Twin of:** 036

## Task
Read the code below **without running it**. What does it print?

```python
s = "interview"
print(s[0], s[-1])
print(s[0:5])
print(s[5:])
print(s[:3])
print(s[::-1])
print(len(s))
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>`s[a:b]` takes from position a up to, but NOT including, b.</details>
<details><summary>Hint 2</summary>A missing start means 'from the beginning', a missing end means 'to the end'. A step of -1 walks backwards.</details>

## Check
`python3 check.py`
