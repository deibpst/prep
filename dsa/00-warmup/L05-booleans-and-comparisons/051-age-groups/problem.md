# 051 — Age groups
**Level:** L05 Booleans and comparisons · **Type:** Write · **Twin of:** 050

## Task
Read an age. Print two lines:
1. Is the person a teenager (13 to 19, both included)?
2. Is the person a child (under 13) OR a senior (65 or more)?

## Example
Input:
```
15
```
Output:
```
True
False
```

Input:
```
70
```
Output:
```
False
True
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- No `if` yet.

<details><summary>Hint 1</summary>Line 1 needs two conditions that must both be true.</details>
<details><summary>Hint 2</summary>Line 1: 'at least 13' and 'at most 19'. Line 2: 'less than 13' or 'at least 65'.</details>

## Check
`python3 check.py`
