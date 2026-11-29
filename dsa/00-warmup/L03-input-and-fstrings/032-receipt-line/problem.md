# 032 — Receipt line
**Level:** L03 input() and f-strings · **Type:** Write · **Twin of:** 030

## Task
Read an item name, a price (may have decimals), and a quantity (whole number), one per line.
Print `<quantity> x <item> = <total>`.

## Example
Input:
```
apple
0.5
4
```
Output:
```
4 x apple = 2.0
```

Input:
```
pen
1.5
2
```
Output:
```
2 x pen = 3.0
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- Use an f-string.

<details><summary>Hint 1</summary>Which conversion fits a price? Which fits a quantity?</details>
<details><summary>Hint 2</summary>Price is a float, quantity is an int. Their product goes inside the f-string.</details>

## Check
`python3 check.py`
