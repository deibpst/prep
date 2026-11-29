# 043 — Contains a word?
**Level:** L04 String basics · **Type:** Write

## Task
Read a sentence, then a word (two lines). Print whether the word appears in the sentence (`True` or `False`), then the position where it starts (`-1` if it is not there).

## Example
Input:
```
I like tea
tea
```
Output:
```
True
7
```

Input:
```
I like tea
coffee
```
Output:
```
False
-1
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>There is an operator that checks if one string is inside another.</details>
<details><summary>Hint 2</summary>`in` gives True/False; `find` gives the position, or -1 when missing.</details>

## Check
`python3 check.py`
