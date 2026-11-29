# 060 — Letter grade
**Level:** L06 Conditionals · **Type:** Write · **Twin of:** 059

## Task
Read a score from 0 to 100. Print the grade: `A` (90+), `B` (80+), `C` (70+), `D` (60+), otherwise `F`.

## Example
Input:
```
95
```
Output:
```
A
```

Input:
```
80
```
Output:
```
B
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>Python checks `if`/`elif` from top to bottom and stops at the first True one.</details>
<details><summary>Hint 2</summary>Start with the highest grade. Then each `elif` only needs a 'greater than or equal' check.</details>

## Check
`python3 check.py`
