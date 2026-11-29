# Tests for problem 025. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('a = "3"\nb = 4\nprint(a * 2)\nprint(int(a) * 2)\nprint(float(b) / 2)\nprint(type(b // 2), type(b / 2))')
