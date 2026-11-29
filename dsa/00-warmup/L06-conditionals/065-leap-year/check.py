# Tests for problem 065. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('2024', 'leap'),
        ('1900', 'not leap'),
        ('2000', 'leap'),
        ('2023', 'not leap'),
    ],
)
