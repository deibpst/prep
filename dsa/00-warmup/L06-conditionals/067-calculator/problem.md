# 067 — Tiny calculator
**Level:** L06 Conditionals · **Type:** Write · **Twin of:** 064

## Task
Read two whole numbers and then an operator (`+`, `-`, `*` or `/`), one per line. Print the result.
If the operator is `/` and the second number is 0, print `cannot divide by zero`. For any other operator, print `unknown operator`.

## Example
Input:
```
6
3
+
```
Output:
```
9
```

Input:
```
6
4
/
```
Output:
```
1.5
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>Compare the operator string against each option.</details>
<details><summary>Hint 2</summary>One branch per operator. Inside the `/` branch, nest a check for zero.</details>

## Check
`python3 check.py`
