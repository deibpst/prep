# Tests for problem 015. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('x = 5\nx = "five"\nprint(x, type(x))\nflag = True\nprint(flag)\nprint(int(True) + int(False))\nprint(str(False) + "!")')
