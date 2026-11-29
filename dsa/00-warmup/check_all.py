"""Run every check.py quietly and print progress per level.  Usage: python3 check_all.py"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

levels = sorted(d for d in os.listdir(ROOT) if d.startswith("L") and os.path.isdir(os.path.join(ROOT, d)))
done = total = 0
next_up = None
for level in levels:
    folder = os.path.join(ROOT, level)
    problems = sorted(p for p in os.listdir(folder) if os.path.isfile(os.path.join(folder, p, "check.py")))
    ok = 0
    for p in problems:
        rc = subprocess.run([sys.executable, "check.py"], cwd=os.path.join(folder, p),
                            capture_output=True).returncode
        if rc == 0:
            ok += 1
        elif next_up is None:
            next_up = f"{level}/{p}"
    done += ok
    total += len(problems)
    name = level[:3] + " " + level[4:].replace("-", " ").capitalize()
    print(f"{name:<36}{ok:>3}/{len(problems)}")

print(f"\n{'Total':<36}{done:>3}/{total}")
print(f"Next unsolved: {next_up}" if next_up else "Everything passes. Nice work!")
