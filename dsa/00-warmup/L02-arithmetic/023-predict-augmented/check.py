# Tests for problem 023. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('x = 10\nx += 5\nx -= 3\nx *= 2\nx //= 5\nprint(x)\ny = 7\ny %= 4\ny **= 2\nprint(y)')
