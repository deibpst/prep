# 066 — Word report
**Level:** L06 Conditionals · **Type:** Write · **Twin of:** 062

## Task
Read a line and strip spaces from its ends. If nothing is left, print `empty`. If it has more than 5 letters, print `long word: <WORD IN CAPITALS>`. Otherwise print `short word: <word reversed>`.

## Example
Input:
```
   
```
Output:
```
empty
```

Input:
```
elephant
```
Output:
```
long word: ELEPHANT
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>Mix of L04 string tools and if/elif/else.</details>
<details><summary>Hint 2</summary>An empty string has length 0. Use f-strings for the last two messages.</details>

## Check
`python3 check.py`
