"""Smoke tests for the VectorCraft MCP client and launcher.

These tests start a real headless VectorCraft MCP session (no window, no LLM).
They require vectorcraft-cli to be installed (VectorCraft 0.26+).
"""
from __future__ import annotations

import importlib.util
import os
import struct
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from vc import VectorCraft, find_cli  # noqa: E402


def _load_mcp_connect():
    path = os.path.join(SCRIPTS, "mcp-connect.py")
    spec = importlib.util.spec_from_file_location("mcp_connect", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


mcp_connect = _load_mcp_connect()


def png_size(data: bytes) -> tuple[int, int]:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    w, h = struct.unpack(">II", data[16:24])
    return int(w), int(h)


class SmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cli = find_cli()
        if not cls.cli:
            raise unittest.SkipTest("vectorcraft-cli not found (install VectorCraft 0.26+)")

    def test_launcher_resolves_cli(self):
        self.assertTrue(os.path.isfile(mcp_connect.find_cli()))

    def test_headless_mcp_roundtrip(self):
        with VectorCraft() as vc:
            tools = {t["name"] for t in vc.tools()}
            for need in ("command_run", "command_batch", "command_list", "draw_shape", "draw_path",
                         "add_text", "apply_effect", "doc_inspect", "render_preview", "export", "save_file"):
                self.assertIn(need, tools)

            doc = vc.run("file.new", {"width": 320, "height": 200, "units": "Pixels", "name": "Smoke"})
            self.assertIsInstance(doc, dict)
            self.assertIn("index", doc)

            r = vc.shape("rectangle", x=20, y=20, width=280, height=160, fill="#2F6B4F", stroke="none", name="Card")
            self.assertEqual(r.get("shape"), "rectangle")
            self.assertIn("id", r)

            t = vc.text("Smoke test", 40, 110, font="Arial", size=36, color="#FFFFFF")
            self.assertIn("id", t)

            png = vc.render(max_side=320)
            self.assertEqual(png_size(png), (320, 200))

            pre = vc.run("document.preflight", {"output": "screen"})
            kinds = {c["kind"] for c in pre["checks"]}
            self.assertTrue({"fonts", "text", "links", "resolution"}.issubset(kinds))

            with tempfile.TemporaryDirectory() as td:
                out_png = os.path.join(td, "smoke.png")
                out_vc = os.path.join(td, "smoke.vectorcraft")
                exp = vc.export(out_png, scale=1)
                sav = vc.save(out_vc, preview=True)
                self.assertTrue(os.path.isfile(out_png))
                self.assertTrue(os.path.isfile(out_vc))
                self.assertGreater(os.path.getsize(out_png), 1000)
                self.assertGreater(os.path.getsize(out_vc), 1000)
                self.assertEqual(exp["format"], "png")
                self.assertEqual(sav["format"], "vectorcraft")


if __name__ == "__main__":
    unittest.main()
