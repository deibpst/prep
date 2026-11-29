# Tests for problem 021. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('print(2 ** 3)\nprint(7 // 2, 7 % 2)\nprint(-7 // 2)\nprint(10 / 5)\nprint(2 + 3 * 4)\nprint((2 + 3) * 4)')
