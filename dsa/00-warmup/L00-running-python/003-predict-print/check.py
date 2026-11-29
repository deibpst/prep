# Tests for problem 003. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('print("A")\nprint("B", "C")\nprint()\nprint("D" + "E")\nprint(1, 2, 3)')
