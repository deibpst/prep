# Tests for problem 067. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('6\n3\n+', '9'),
        ('6\n4\n/', '1.5'),
        ('6\n0\n/', 'cannot divide by zero'),
        ('2\n5\n-', '-3'),
        ('2\n3\n%', 'unknown operator'),
    ],
)
