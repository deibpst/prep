# 040 — Count words, add dashes
**Level:** L04 String basics · **Type:** Write · **Twin of:** 039

## Task
Read a sentence. Print how many words it has, then the words joined with `-`.

## Example
Input:
```
I love python
```
Output:
```
3
I-love-python
```

Input:
```
hello
```
Output:
```
1
hello
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>`split()` breaks a sentence into a list of words.</details>
<details><summary>Hint 2</summary>`len()` works on that list too. To join, call `join` on the separator string and give it the list.</details>

## Check
`python3 check.py`
