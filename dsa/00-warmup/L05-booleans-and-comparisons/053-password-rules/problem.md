# 053 — Password rules
**Level:** L05 Booleans and comparisons · **Type:** Write · **Twin of:** 051

## Task
Read a password. Print four lines exactly like this:

```
Long: <at least 8 characters?>
Has !: <contains '!'?>
No spaces: <contains no space?>
Valid: <all three are true?>
```

## Example
Input:
```
secret!pass
```
Output:
```
Long: True
Has !: True
No spaces: True
Valid: True
```

Input:
```
short!
```
Output:
```
Long: False
Has !: True
No spaces: True
Valid: False
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- No `if` yet.

<details><summary>Hint 1</summary>Each line is one True/False value inside an f-string.</details>
<details><summary>Hint 2</summary>`len`, `in`, and `not` give you lines 1-3. Line 4 joins them with `and`.</details>

## Check
`python3 check.py`
