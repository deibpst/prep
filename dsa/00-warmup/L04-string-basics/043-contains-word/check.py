# Tests for problem 043. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('I like tea\ntea', 'True\n7'),
        ('I like tea\ncoffee', 'False\n-1'),
        ('banana\nan', 'True\n1'),
    ],
    must=[('uses in', [' in '])],
)
