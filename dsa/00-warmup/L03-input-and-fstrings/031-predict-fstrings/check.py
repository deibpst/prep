# Tests for problem 031. Run inside this folder: python3 check.py
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from _checker import check_predict

check_predict('name = "Bo"\nn = 3\nprint(f"{name} has {n} cats")\nprint(f"{n * 2} paws? No, {n * 4} paws")\nprint(f"{name}{name}")\nprice = 2.5\nprint(f"Total: {price * 2}")')
