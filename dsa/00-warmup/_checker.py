"""Shared test runner used by every check.py. You never need to edit this file.

Exit codes: 0 = all passed, 1 = something failed, 2 = not started yet.
"""
import os
import subprocess
import sys

FOLDER = os.path.dirname(os.path.abspath(sys.argv[0]))
SOLUTION = os.path.join(FOLDER, "solution.py")
TIMEOUT = 5


def normalize(text):
    return "\n".join(line.rstrip() for line in text.strip().splitlines())


def _source():
    try:
        with open(SOLUTION, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def _not_started_exit(src):
    if not src.strip():
        print("Not started yet. Open solution.py, write your code, then run this again.")
        sys.exit(2)


def _run(args, stdin):
    try:
        r = subprocess.run(args, input=stdin, capture_output=True, text=True,
                           timeout=TIMEOUT, cwd=FOLDER)
    except subprocess.TimeoutExpired:
        return f"(stopped after {TIMEOUT}s: is there an infinite loop, or an extra input()?)"
    out = normalize(r.stdout)
    if r.returncode != 0:
        err = r.stderr.strip().splitlines()
        out += ("\n" if out else "") + "[error] " + (err[-1] if err else "crashed")
    return out


def _block(label, text):
    lines = text.split("\n") if text else ["(nothing)"]
    print(f"  {label}")
    for line in lines:
        print(f"    | {line}")


def _finish(passed, total):
    print(f"\n{passed}/{total} passed")
    sys.exit(0 if passed == total else 1)


def check_script(cases, must=(), banned=()):
    """cases: list of (stdin, expected_stdout).
    must: list of (description, [any of these substrings must appear in solution.py]).
    banned: list of (description, substring that must NOT appear)."""
    src = _source()
    _not_started_exit(src)
    passed = 0
    total = len(cases) + len(must) + len(banned)
    for i, (stdin, expected) in enumerate(cases, 1):
        got = _run([sys.executable, SOLUTION], stdin)
        ok = got == normalize(expected)
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'}")
        if stdin:
            _block("input:", normalize(stdin))
        _block("expected:", normalize(expected))
        if not ok:
            _block("got:", got)
    for desc, options in must:
        ok = any(o in src for o in options)
        passed += ok
        print(f"Rule: {desc}: {'PASS' if ok else 'FAIL'}")
    for desc, word in banned:
        ok = word not in src
        passed += ok
        print(f"Rule: {desc}: {'PASS' if ok else 'FAIL'}")
    _finish(passed, total)


def check_predict(snippet):
    src = _source()
    _not_started_exit(src)
    ns = {}
    try:
        exec(compile(src, "solution.py", "exec"), ns)
    except Exception as e:
        print(f"solution.py has an error: {type(e).__name__}: {e}")
        sys.exit(1)
    prediction = ns.get("prediction")
    if not isinstance(prediction, str):
        print('solution.py must define a string, like:  prediction = """...your lines..."""')
        sys.exit(1)
    actual = _run([sys.executable, "-c", snippet], "")
    ok = normalize(prediction) == actual
    print(f"Prediction: {'PASS' if ok else 'FAIL'}")
    _block("you predicted:", normalize(prediction))
    if not ok:
        _block("real output:", actual)
    _finish(int(ok), 1)
