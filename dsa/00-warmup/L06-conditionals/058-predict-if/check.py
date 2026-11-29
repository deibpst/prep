# Tests for problem 058. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('x = 7\nif x > 5:\n    print("big")\nelse:\n    print("small")\nif x % 2 == 0:\n    print("even")\nprint("end")')
