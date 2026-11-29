# Tests for problem 042. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('hello', 'o\nHELLO\nLength: 5'),
        ('Py', 'y\nPY\nLength: 2'),
        ('x', 'x\nX\nLength: 1'),
    ],
)
