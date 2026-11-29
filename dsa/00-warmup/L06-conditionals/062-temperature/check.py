# Tests for problem 062. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('-2', 'freezing'),
        ('0', 'freezing'),
        ('14.9', 'cold'),
        ('20', 'warm'),
        ('25', 'hot'),
    ],
)
