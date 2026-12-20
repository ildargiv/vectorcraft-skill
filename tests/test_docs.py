"""Offline validation of the skill's reference/docs against the bundled manifest."""
from __future__ import annotations

import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "validate-docs.py")


class DocsTests(unittest.TestCase):
    def test_validate_docs_offline(self):
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"
        r = subprocess.run([sys.executable, SCRIPT], cwd=ROOT, env=env,
                           capture_output=True, text=True, timeout=120)
        out = (r.stdout or "") + (r.stderr or "")
        self.assertEqual(r.returncode, 0, msg=out[-4000:])
        self.assertIn("errors: 0", out)

    def test_validate_docs_live(self):
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"
        r = subprocess.run([sys.executable, SCRIPT, "--live"], cwd=ROOT, env=env,
                           capture_output=True, text=True, timeout=180)
        out = (r.stdout or "") + (r.stderr or "")
        self.assertEqual(r.returncode, 0, msg=out[-4000:])
        self.assertIn("errors: 0", out)
        self.assertIn("live:", out.lower())


if __name__ == "__main__":
    unittest.main()
