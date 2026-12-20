#!/usr/bin/env python3
"""Run the skill test suite with stdlib unittest (no pytest required).

    python tests/run_tests.py                  # all tests
    python tests/run_tests.py -k smoke         # only tests matching "smoke"
    python tests/run_tests.py -k aurora        # only tests matching "aurora"
    python tests/run_tests.py -k vc_unit -v    # verbose

``-k`` filters by test id (file, class or method name), like pytest/unittest -k.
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


def _flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from _flatten(item)
        else:
            yield item


def main() -> int:
    args = list(sys.argv[1:])
    keyword = None
    verbosity = 2
    if "-k" in args:
        i = args.index("-k")
        if i + 1 >= len(args):
            print("-k requires a substring", file=sys.stderr)
            return 2
        keyword = args[i + 1]
        del args[i:i + 2]
    if "-q" in args:
        verbosity = 1
    suite = unittest.defaultTestLoader.discover(start_dir=os.path.join(ROOT, "tests"), pattern="test*.py")
    if keyword:
        selected = [t for t in _flatten(suite) if keyword.lower() in t.id().lower()]
        suite = unittest.TestSuite(selected)
        if not selected:
            print(f"no tests match -k {keyword!r}", file=sys.stderr)
            return 1
    result = unittest.TextTestRunner(verbosity=verbosity).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
