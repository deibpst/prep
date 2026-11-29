# 052 — Palindrome check
**Level:** L05 Booleans and comparisons · **Type:** Write · **Twin of:** 049

## Task
Read a word. Print whether it reads the same backwards (ignore upper/lowercase), then whether its length is even.

## Example
Input:
```
Racecar
```
Output:
```
True
False
```

Input:
```
noon
```
Output:
```
True
True
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>Remember the slice that reverses a string (problem 037).</details>
<details><summary>Hint 2</summary>Make the word lowercase, then compare it with its reversed version. For the length, reuse the idea from 049.</details>

## Check
`python3 check.py`
