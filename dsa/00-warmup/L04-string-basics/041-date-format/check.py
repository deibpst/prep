# Tests for problem 041. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('2024/03/15', '2024-03-15\n2024'),
        ('1999/12/31', '1999-12-31\n1999'),
        ('2000/01/01', '2000-01-01\n2000'),
    ],
    must=[('uses replace', ['.replace(']), ('uses split', ['.split('])],
)
