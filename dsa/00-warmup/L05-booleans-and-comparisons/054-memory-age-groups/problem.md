# 054 — From memory: Age groups
**Level:** L05 Booleans and comparisons · **Type:** Write · **Twin of:** 051

## Task
Rewrite problem 051 from memory, without opening your old solution. Here is the original task again:

> Read an age. Print two lines:
> 1. Is the person a teenager (13 to 19, both included)?
> 2. Is the person a child (under 13) OR a senior (65 or more)?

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
- Do not open your old solution.py.

<details><summary>Hint 1</summary>Give it 5 honest minutes before opening any hint.</details>
<details><summary>Hint 2</summary>Line 1: 'at least 13' and 'at most 19'. Line 2: 'less than 13' or 'at least 65'.</details>

## Check
`python3 check.py`
