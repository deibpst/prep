# Tests for problem 050. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('a = True\nb = False\nprint(a and b)\nprint(a or b)\nprint(not a)\nprint(not (a and b))\nx = 7\nprint(x > 0 and x < 10)\nprint(x < 0 or x == 7)')
