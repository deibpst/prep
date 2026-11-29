# 038 — Cut a word
**Level:** L04 String basics · **Type:** Write · **Twin of:** 037

## Task
Read a word. Print three lines: its first 3 letters, everything after the first 3, and its length.

## Example
Input:
```
keyboard
```
Output:
```
key
board
8
```

Input:
```
pythonista
```
Output:
```
pyt
honista
10
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- Words have at least 4 letters.

<details><summary>Hint 1</summary>Use slices from problem 037.</details>
<details><summary>Hint 2</summary>One slice with no start, one slice with no end. Length comes from `len()`.</details>

## Check
`python3 check.py`
