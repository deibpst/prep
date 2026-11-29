# Tests for problem 037. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('s = "interview"\nprint(s[0], s[-1])\nprint(s[0:5])\nprint(s[5:])\nprint(s[:3])\nprint(s[::-1])\nprint(len(s))')
