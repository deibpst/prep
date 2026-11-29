# Tests for problem 044. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('  ada lovelace ', 'A.L.\nLast name: LOVELACE'),
        ('Grace Hopper', 'G.H.\nLast name: HOPPER'),
        ('linus torvalds', 'L.T.\nLast name: TORVALDS'),
    ],
)
