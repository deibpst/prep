# 030 — Your first f-string
**Level:** L03 input() and f-strings · **Type:** Write · **Twin of:** 029

## Task
Read a name and an age (two lines). Print two lines:

```
<name> is <age> years old.
Next year: <age + 1>
```

## Example
Input:
```
Ada
36
```
Output:
```
Ada is 36 years old.
Next year: 37
```

Input:
```
Bo
9
```
Output:
```
Bo is 9 years old.
Next year: 10
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).
- Use f-strings, not `+`, to build the lines.

<details><summary>Hint 1</summary>An f-string is a string with an `f` before the quote. Variables go inside `{}`.</details>
<details><summary>Hint 2</summary>You can put a whole expression inside the `{}`, not only a variable name. The age must be an int to add 1.</details>

## Check
`python3 check.py`
