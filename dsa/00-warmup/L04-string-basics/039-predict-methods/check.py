# Tests for problem 039. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('s = "  Hello World  "\nprint(s.strip())\nprint(s.strip().upper())\nprint(s.strip().lower())\nprint(s.replace("World", "There").strip())\nprint(s.strip().find("World"))\nprint(s.count("l"))')
