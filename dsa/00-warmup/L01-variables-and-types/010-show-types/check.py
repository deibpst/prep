# Tests for problem 010. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('', "<class 'float'>\n<class 'str'>\n<class 'bool'>\n<class 'int'>"),
    ],
    must=[('uses type()', ['type('])],
)
