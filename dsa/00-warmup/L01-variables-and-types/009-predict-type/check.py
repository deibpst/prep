# Tests for problem 009. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('a = 7\nb = 7.0\nc = "7"\nd = True\nprint(type(a))\nprint(type(b))\nprint(type(c))\nprint(type(d))')
