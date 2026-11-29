# Tests for problem 013. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('x = float("2.5")\ny = int(3.99)\nz = float(4)\nprint(x, y, z)\nprint(int("10") + 5)\nprint(str(10) + "5")')
