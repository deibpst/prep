# 044 — Initials
**Level:** L04 String basics · **Type:** Write · **Twin of:** 041

## Task
Read a full name (first and last, maybe with extra spaces around it). Print:

```
<initials with dots, in capitals>
Last name: <last name in capitals>
```

## Example
Input:
```
  ada lovelace 
```
Output:
```
A.L.
Last name: LOVELACE
```

Input:
```
Grace Hopper
```
Output:
```
G.H.
Last name: HOPPER
```

## Rules
- Call `input()` with nothing inside the parentheses (no prompt text).

<details><summary>Hint 1</summary>Clean it, break it into words, then take pieces.</details>
<details><summary>Hint 2</summary>Strip, split, then index the words. The first letter of each word, made upper, with dots after. Build the lines with f-strings.</details>

## Check
`python3 check.py`
