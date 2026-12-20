"""Validation of the skill's reference/docs against the bundled manifest."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
SCRIPT = os.path.join(SCRIPTS, "validate-docs.py")
MANIFEST = os.path.join(ROOT, "references", "manifest.json")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from vc import cli_version, find_cli  # noqa: E402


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
        cli = find_cli()
        if not cli:
            raise unittest.SkipTest("vectorcraft-cli not found (install VectorCraft 0.26+)")
        with open(MANIFEST, encoding="utf-8") as fh:
            target = json.load(fh).get("vectorcraft_version")
        installed = cli_version(cli)
        if target and installed != target:
            raise unittest.SkipTest(
                f"installed vectorcraft-cli is {installed}, but this skill targets {target}; "
                f"install VectorCraft {target} or run scripts/refresh-reference.py with the matching build"
            )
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
