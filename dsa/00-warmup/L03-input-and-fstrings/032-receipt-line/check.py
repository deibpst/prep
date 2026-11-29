# Tests for problem 032. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('apple\n0.5\n4', '4 x apple = 2.0'),
        ('pen\n1.5\n2', '2 x pen = 3.0'),
        ('book\n12.0\n1', '1 x book = 12.0'),
    ],
    must=[('use an f-string', ['f"', "f'"])],
)
