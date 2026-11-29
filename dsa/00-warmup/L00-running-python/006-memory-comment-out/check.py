# Tests for problem 006. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('', 'Line 1\nLine 3'),
    ],
    must=[('contains print("Line 2")', ['print("Line 2")']), ('has a comment', ['#'])],
)
