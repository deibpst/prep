# Tests for problem 048. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('5\n3', 'True\nFalse\nFalse'),
        ('4\n4', 'False\nTrue\nTrue'),
        ('-1\n2', 'False\nFalse\nTrue'),
    ],
)
