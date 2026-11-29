# 064 — Cinema door
**Level:** L06 Conditionals · **Type:** Write · **Twin of:** 057

## Task
Read an age, then `yes` or `no` (has a ticket?). If the age is 18 or more: print `enter` when they have a ticket, otherwise `buy a ticket`. If under 18, print `too young`.

## Example
Input:
```
20
yes
```
Output:
```
enter
```

Input:
```
20
no
```
Output:
```
buy a ticket
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- Use a nested if.

<details><summary>Hint 1</summary>An `if` can live inside another `if` (indented one more level).</details>
<details><summary>Hint 2</summary>Outer question: old enough? Only inside that branch, ask the ticket question.</details>

## Check
`python3 check.py`
