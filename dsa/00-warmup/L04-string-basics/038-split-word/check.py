# Tests for problem 038. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('keyboard', 'key\nboard\n8'),
        ('pythonista', 'pyt\nhonista\n10'),
        ('abcd', 'abc\nd\n4'),
    ],
)
