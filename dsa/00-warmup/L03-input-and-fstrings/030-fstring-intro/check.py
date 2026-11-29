# Tests for problem 030. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('Ada\n36', 'Ada is 36 years old.\nNext year: 37'),
        ('Bo\n9', 'Bo is 9 years old.\nNext year: 10'),
        ('Cy\n0', 'Cy is 0 years old.\nNext year: 1'),
    ],
    must=[('use an f-string', ['f"', "f'"])],
)
