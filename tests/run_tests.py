"""Run the skill test suite with stdlib unittest (no pytest required).

    python tests/run_tests.py            # all tests
    python tests/run_tests.py -k smoke   # only smoke
"""
from __future__ import annotations

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)


def main() -> int:
    pattern = "test*.py"
    if "-k" in sys.argv:
        i = sys.argv.index("-k")
        if i + 1 < len(sys.argv):
            pattern = f"test*{sys.argv[i + 1]}*.py"
    suite = unittest.defaultTestLoader.discover(start_dir=os.path.join(ROOT, "tests"), pattern=pattern)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())

