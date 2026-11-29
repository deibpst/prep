# Tests for problem 061. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('n = 15\nif n % 3 == 0:\n    print("three")\nelif n % 5 == 0:\n    print("five")\nelse:\n    print("neither")\nif n > 10:\n    print("A")\nif n > 5:\n    print("B")\nelif n > 0:\n    print("C")')
