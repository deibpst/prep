# Tests for problem 033. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('137', '2h 17min'),
        ('60', '1h 0min'),
        ('59', '0h 59min'),
        ('0', '0h 0min'),
    ],
    must=[('use an f-string', ['f"', "f'"])],
)
