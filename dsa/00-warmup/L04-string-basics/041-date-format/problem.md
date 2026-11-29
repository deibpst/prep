# 041 — Date format
**Level:** L04 String basics · **Type:** Write · **Twin of:** 040

## Task
Read a date like `2024/03/15`. Print it with dashes instead of slashes, then print only the year.

## Example
Input:
```
2024/03/15
```
Output:
```
2024-03-15
2024
```

Input:
```
1999/12/31
```
Output:
```
1999-12-31
1999
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>One method swaps characters; another breaks text at a separator.</details>
<details><summary>Hint 2</summary>Use `replace` for line 1. For line 2, split at `/` and take the first piece.</details>

## Check
`python3 check.py`
