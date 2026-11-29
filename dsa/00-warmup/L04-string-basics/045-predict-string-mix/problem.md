# 045 — Predict: strings mix
**Level:** L04 String basics · **Type:** Predict · **Twin of:** 043

## Task
Read the code below **without running it**. What does it print?

```python
word = "Banana"
n = len(word)
print(n // 2, n % 4)
print(word[n // 2:])
print(word.lower().count("a") * 10)
print("nan" in word, "Ban" in word.lower())
print(f"{word[::-1]}!")
```

## Example
Write your answer in `solution.py` like this (one line of output per line):

```python
prediction = """
first line of output
second line of output
"""
```

<details><summary>Hint 1</summary>Work out `n` first, then go line by line.</details>
<details><summary>Hint 2</summary>`in` cares about upper/lower case. Slicing from the middle uses `n // 2`.</details>

## Check
`python3 check.py`
