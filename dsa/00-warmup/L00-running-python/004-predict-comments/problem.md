# 004 — Predict: comments
**Level:** L00 Running Python · **Type:** Predict · **Twin of:** 003

## Task
Read the code below **without running it**. What does it print?

```python
# This is a comment
print("one")
# print("two")
print("three")  # this part is ignored
#print("four")
print("#five")
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>Python ignores everything after a `#` on a line.</details>
<details><summary>Hint 2</summary>A line that starts with `#` never runs, even if it looks like code. Code before a `#` on the same line still runs.</details>

## Check
`python3 check.py`
