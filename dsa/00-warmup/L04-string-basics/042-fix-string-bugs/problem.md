# 042 — Fix: string bugs
**Level:** L04 String basics · **Type:** Fix · **Twin of:** 036

## Task
This program should read a word and print its last letter, the word in capitals, and `Length: <n>`. It has **3 bugs**. Copy it into `solution.py` and fix them.

```python
word = input()
print(word[len(word)])
print(word.Upper())
print("Length: " + len(word))
```

## Example
Input:
```
hello
```
Output:
```
o
HELLO
Length: 5
```

Input:
```
Py
```
Output:
```
y
PY
Length: 2
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- Keep the same structure; only fix the bugs.

<details><summary>Hint 1</summary>Run it and read the error message. Fix one bug, run again.</details>
<details><summary>Hint 2</summary>Look at: the largest valid index, the exact name of a method (case matters), and gluing a number to a string.</details>

## Check
`python3 check.py`
