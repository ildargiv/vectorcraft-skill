"""Execute the Python quick-start snippet from README.md against the fake MCP server.

This guards against doc rot such as passing an argument that add_text does not
accept (the original README used style=..., which failed at runtime).
"""
from __future__ import annotations

import os
import re
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
FAKE = os.path.join(ROOT, "tests", "fake_mcp_server.py")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)


def readme_python_blocks() -> list[str]:
    text = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    return re.findall(r"```python\r?\n(.*?)```", text, re.S)


class ReadmeSnippetTests(unittest.TestCase):
    def test_quick_start_snippet_runs(self):
        blocks = [b for b in readme_python_blocks() if "from vc import VectorCraft" in b]
        self.assertEqual(len(blocks), 1, "expected one Python quick-start block in README.md")
        code = blocks[0]
        self.assertIn("VectorCraft()", code)
        # Point the snippet at the fake server instead of a real installation.
        code = code.replace(
            "VectorCraft()",
            f"VectorCraft(cli=[{sys.executable!r}, {FAKE!r}])",
        )
        old_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as td:
            os.chdir(td)
            try:
                exec(compile(code, "README.md#quick-start", "exec"), {"__name__": "__readme__"})
            finally:
                os.chdir(old_cwd)
            for name in ("preview.png", "poster.vectorcraft", "poster.png", "poster.svg"):
                path = os.path.join(td, name)
                self.assertTrue(os.path.isfile(path), f"README snippet did not produce {name}")
                self.assertGreater(os.path.getsize(path), 10)

    def test_all_tool_json_snippets_use_known_arguments(self):
        """Belt-and-braces: the validator covers JSON snippets; this asserts none are broken."""
        import importlib.util
        path = os.path.join(SCRIPTS, "validate-docs.py")
        spec = importlib.util.spec_from_file_location("validate_docs", path)
        validate_docs = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(validate_docs)
        rep = validate_docs.Report()
        commands, tools, effects, cmd_count, ui_commands, tool_schemas = validate_docs.load_catalog()
        validate_docs.check_json_snippets(rep, tools, tool_schemas)
        self.assertEqual(rep.errors, [])


if __name__ == "__main__":
    unittest.main()
