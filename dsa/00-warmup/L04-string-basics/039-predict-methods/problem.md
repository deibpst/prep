# 039 — Predict: string methods
**Level:** L04 String basics · **Type:** Predict

## Task
Read the code below **without running it**. What does it print?

```python
s = "  Hello World  "
print(s.strip())
print(s.strip().upper())
print(s.strip().lower())
print(s.replace("World", "There").strip())
print(s.strip().find("World"))
print(s.count("l"))
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>Methods are called with a dot: `text.upper()`. They give back a NEW string.</details>
<details><summary>Hint 2</summary>`strip` removes spaces from both ends only. `find` gives a position (from 0). `count` counts how many times something appears.</details>

## Check
`python3 check.py`
