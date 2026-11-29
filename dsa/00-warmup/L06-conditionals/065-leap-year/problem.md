# 065 — Leap year
**Level:** L06 Conditionals · **Type:** Write · **Twin of:** 064

## Task
Read a year. Print `leap` or `not leap`.
A year is leap if it divides by 4, EXCEPT years that divide by 100, which are leap only if they also divide by 400.

## Example
Input:
```
2024
```
Output:
```
leap
```

Input:
```
1900
```
Output:
```
not leap
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>'Divides by' means the remainder is 0.</details>
<details><summary>Hint 2</summary>Nest the checks: by 4? then by 100? then by 400? Test with 2024, 1900, 2000.</details>

## Check
`python3 check.py`
