# 063 — Fix: if bugs
**Level:** L06 Conditionals · **Type:** Fix · **Twin of:** 059

## Task
This program should print `positive`, `zero` or `negative`. It has **4 bugs**. Copy it into `solution.py` and fix them.

```python
n = input()
if n > 0
    print("positive")
elif n = 0:
    print("zero")
else:
print("negative")
```

## Example
Input:
```
3
```
Output:
```
positive
```

Input:
```
0
```
Output:
```
zero
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>Run it. Python reports the first syntax error it finds.</details>
<details><summary>Hint 2</summary>Look at: the type input gives, the end of `if` lines, comparing versus assigning, and indentation.</details>

## Check
`python3 check.py`
