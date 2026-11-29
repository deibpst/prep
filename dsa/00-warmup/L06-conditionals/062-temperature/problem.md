# 062 — Temperature words
**Level:** L06 Conditionals · **Type:** Write · **Twin of:** 060

## Task
Read a temperature (it may have decimals). Print `freezing` if it is 0 or less, `cold` if under 15, `warm` if under 25, otherwise `hot`.

## Example
Input:
```
-2
```
Output:
```
freezing
```

Input:
```
0
```
Output:
```
freezing
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>Same idea as 060, but the number can be a float.</details>
<details><summary>Hint 2</summary>Order matters: start from the coldest. Watch `<=` versus `<` on each edge.</details>

## Check
`python3 check.py`
