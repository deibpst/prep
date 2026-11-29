# Tests for problem 047. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('print(5 > 3)\nprint(5 == 5.0)\nprint(3 != 3)\nprint(2 <= 2, 2 < 2)\nprint("apple" < "banana")\nprint("a" == "A")')
