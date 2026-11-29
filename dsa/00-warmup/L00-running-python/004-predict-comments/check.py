# Tests for problem 004. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('# This is a comment\nprint("one")\n# print("two")\nprint("three")  # this part is ignored\n#print("four")\nprint("#five")')
