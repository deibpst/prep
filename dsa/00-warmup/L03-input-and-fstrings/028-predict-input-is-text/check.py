# Tests for problem 028. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('x = "5"   # what input() would give you\ny = "6"\nprint(x + y)\nprint(int(x) + int(y))\nprint(x * 3)')
