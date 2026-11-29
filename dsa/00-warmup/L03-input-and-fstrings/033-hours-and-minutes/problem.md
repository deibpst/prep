# 033 — Hours and minutes
**Level:** L03 input() and f-strings · **Type:** Write · **Twin of:** 019

## Task
Read a number of minutes. Print it as `<h>h <m>min`.

## Example
Input:
```
137
```
Output:
```
2h 17min
```

Input:
```
60
```
Output:
```
1h 0min
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- Use an f-string.

<details><summary>Hint 1</summary>This is problem 019 plus an f-string.</details>
<details><summary>Hint 2</summary>Full hours come from `//`, leftover minutes from `%`. Put both inside one f-string.</details>

## Check
`python3 check.py`
