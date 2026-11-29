# Tests for problem 051. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('15', 'True\nFalse'),
        ('70', 'False\nTrue'),
        ('30', 'False\nFalse'),
        ('13', 'True\nFalse'),
        ('8', 'False\nTrue'),
    ],
)
