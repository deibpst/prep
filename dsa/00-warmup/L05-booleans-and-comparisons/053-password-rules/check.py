# Tests for problem 053. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_script

check_script(
    cases=[
        ('secret!pass', 'Long: True\nHas !: True\nNo spaces: True\nValid: True'),
        ('short!', 'Long: False\nHas !: True\nNo spaces: True\nValid: False'),
        ('longpassword', 'Long: True\nHas !: False\nNo spaces: True\nValid: False'),
        ('has space!x', 'Long: True\nHas !: True\nNo spaces: False\nValid: False'),
    ],
)
