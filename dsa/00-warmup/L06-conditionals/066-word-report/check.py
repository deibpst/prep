# Tests for problem 066. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('   ', 'empty'),
        ('elephant', 'long word: ELEPHANT'),
        (' cat ', 'short word: tac'),
        ('abcdef', 'long word: ABCDEF'),
    ],
)
