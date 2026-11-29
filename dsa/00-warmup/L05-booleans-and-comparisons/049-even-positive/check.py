# Tests for problem 049. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('4', 'True\nTrue'),
        ('-3', 'False\nFalse'),
        ('0', 'True\nFalse'),
        ('7', 'False\nTrue'),
    ],
)
