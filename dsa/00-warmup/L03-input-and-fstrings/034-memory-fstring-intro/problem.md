# 034 — From memory: Your first f-string
**Level:** L03 input() and f-strings · **Type:** Write · **Twin of:** 030

## Task
Rewrite problem 030 from memory, without opening your old solution. Here is the original task again:

> Read a name and an age (two lines). Print two lines:
> 
> ```
> <name> is <age> years old.
> Next year: <age + 1>
> ```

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
- Do not open your old solution.py.

<details><summary>Hint 1</summary>Give it 5 honest minutes before opening any hint.</details>
<details><summary>Hint 2</summary>You can put a whole expression inside the `{}`, not only a variable name. The age must be an int to add 1.</details>

## Check
`python3 check.py`
