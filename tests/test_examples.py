"""Build every example headlessly and assert the deliverables exist.

These are end-to-end toolchain tests: MCP -> draw -> preview -> preflight -> export.
They require vectorcraft-cli (VectorCraft 0.26+). Examples resolve fonts against the
machine (FontBook), so missing Montserrat/Inter/Bodoni does not fail preflight.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAMPLES = os.path.join(ROOT, "examples")
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from vc import find_cli  # noqa: E402


def run_build(script: str) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    # Keep builds from inheriting a weird cwd; run from the example dir.
    return subprocess.run([sys.executable, script], cwd=os.path.dirname(script),
                          env=env, capture_output=True, text=True, timeout=300)


def parse_result(out: str) -> dict:
    """Return the RESULT_JSON payload printed by common.emit_result()."""
    for line in reversed(out.splitlines()):
        if line.startswith("RESULT_JSON:"):
            return json.loads(line[len("RESULT_JSON:"):])
    raise AssertionError("example did not print a RESULT_JSON line")


class ExampleBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not find_cli():
            raise unittest.SkipTest("vectorcraft-cli not found (install VectorCraft 0.26+)")

    def _assert_built(self, name: str, script: str, expected: list[str]):
        r = run_build(os.path.join(EXAMPLES, script))
        out = (r.stdout or "") + (r.stderr or "")
        self.assertEqual(r.returncode, 0, msg=f"{name} failed:\n{out[-4000:]}")
        result = parse_result(out)
        failed = [c for c in result["checks"] if c.get("status") != "passed"]
        self.assertEqual(failed, [], msg=f"{name} preflight checks failed: {failed}")
        self.assertEqual(result["findings"], [], msg=f"{name} preflight findings: {result['findings']}")
        self.assertTrue(result.get("fonts"), f"{name} did not report resolved fonts")
        out_dir = os.path.join(EXAMPLES, name, "out")
        for fname in expected:
            path = os.path.join(out_dir, fname)
            self.assertTrue(os.path.isfile(path), f"missing {path}")
            self.assertGreater(os.path.getsize(path), 500, f"too small: {path}")

    def test_aurora_poster(self):
        self._assert_built("aurora-poster", "aurora-poster/build.py", [
            "aurora-poster.vectorcraft", "aurora-poster.png", "aurora-poster.svg", "preview.png",
        ])

    def test_logo_sheet(self):
        self._assert_built("logo-sheet", "logo-sheet/build.py", [
            "north-and-oak-logo-sheet.vectorcraft", "north-and-oak-logo-sheet.png",
            "north-and-oak-logo-sheet.svg", "preview.png",
        ])

    def test_icon_set(self):
        self._assert_built("icon-set", "icon-set/build.py", [
            "home-smart-icons.vectorcraft", "home-smart-icons.png", "home-smart-icons.svg", "preview.png",
        ])

    def test_impact_report(self):
        self._assert_built("impact-report", "impact-report/build.py", [
            "rooted-in-community.vectorcraft", "rooted-in-community.png",
            "rooted-in-community.svg", "preview.png",
        ])


if __name__ == "__main__":
    unittest.main()
