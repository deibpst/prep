# Tests for problem 045. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('word = "Banana"\nn = len(word)\nprint(n // 2, n % 4)\nprint(word[n // 2:])\nprint(word.lower().count("a") * 10)\nprint("nan" in word, "Ban" in word.lower())\nprint(f"{word[::-1]}!")')
