# Tests for problem 040. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('I love python', '3\nI-love-python'),
        ('hello', '1\nhello'),
        ('a b c d e', '5\na-b-c-d-e'),
    ],
    must=[('uses split', ['.split(']), ('uses join', ['.join('])],
)
