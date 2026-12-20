"""Offline unit tests for scripts/vc.py and scripts/mcp-connect.py.

These use tests/fake_mcp_server.py (stdlib only) and never touch a real VectorCraft
install, so they run in CI on any OS:

    python tests/run_tests.py -k vc_unit
"""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import threading
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
FAKE = os.path.join(ROOT, "tests", "fake_mcp_server.py")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import vc as vcmod  # noqa: E402
from vc import VectorCraft, VectorCraftError  # noqa: E402


def _load_launcher():
    path = os.path.join(SCRIPTS, "mcp-connect.py")
    spec = importlib.util.spec_from_file_location("mcp_connect_unit", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


mcp_connect = _load_launcher()


def fake_session(*extra_args, **kwargs) -> VectorCraft:
    kwargs.setdefault("busy_backoff", 0.01)
    return VectorCraft(cli=[sys.executable, FAKE], extra_args=list(extra_args), **kwargs)


class ClientTransportTests(unittest.TestCase):
    def test_initialize_and_tools(self):
        with fake_session() as vc:
            self.assertEqual(vc.server_info.get("name"), "fake-vectorcraft")
            names = {t["name"] for t in vc.tools()}
            self.assertIn("add_text", names)
            self.assertIn("command_run", names)

    def test_retries_transient_busy_error(self):
        with fake_session("--busy", "2") as vc:
            obj = vc.shape("rectangle", x=0, y=0, width=10, height=10, fill="#fff")
            self.assertIn("id", obj)
            calls = vc.call("fake_state")["calls"]
            draws = [c for c in calls if c[0] == "draw_shape"]
            self.assertEqual(len(draws), 1, "busy refusal must be retried until it succeeds")

    def test_retries_busy_delivered_as_iserror(self):
        with fake_session("--busy-iserror", "1") as vc:
            obj = vc.shape("rectangle", x=0, y=0, width=10, height=10, fill="#fff")
            self.assertIn("id", obj)

    def test_gives_up_after_busy_retries(self):
        with fake_session("--busy", "99", busy_retries=2) as vc:
            with self.assertRaises(VectorCraftError) as cm:
                vc.call("echo", {"value": 1})
            self.assertIn("engine is busy", str(cm.exception))

    def test_timeout_raises_instead_of_hanging(self):
        with fake_session("--delay", "1.5", timeout=0.3) as vc:
            with self.assertRaises(VectorCraftError) as cm:
                vc.call("echo", {"value": 1})
            self.assertIn("no response", str(cm.exception))

    def test_thread_safety_serializes_requests(self):
        with fake_session() as vc:
            errors: list[BaseException] = []

            def worker(n: int):
                try:
                    for i in range(8):
                        value = f"{n}-{i}"
                        got = vc.call("echo", {"value": value})
                        if got != {"value": value}:
                            errors.append(AssertionError(f"cross-talk: {value} -> {got}"))
                except BaseException as exc:  # pragma: no cover - failure path
                    errors.append(exc)

            threads = [threading.Thread(target=worker, args=(n,)) for n in range(4)]
            for t in threads:
                t.start()
            for t in threads:
                t.join(timeout=30)
            self.assertEqual(errors, [])

    def test_close_is_idempotent(self):
        vc = fake_session()
        vc.close()
        vc.close()
        with self.assertRaises(VectorCraftError):
            vc.call("echo", {"value": 1})

    def test_invalid_mode_rejected(self):
        with self.assertRaises(VectorCraftError):
            VectorCraft(mode="window", cli=[sys.executable, FAKE])


class ClientApiTests(unittest.TestCase):
    def test_text_style_and_name_are_convenience(self):
        with fake_session() as vc:
            obj = vc.text("AURORA", 68, 410, font="Montserrat", style="Black",
                          name="Title", size=196, color="#f7f3ea")
            self.assertIn("id", obj)
            calls = vc.call("fake_state")["calls"]
            add = [a for (n, a) in calls if n == "add_text"][0]
            self.assertNotIn("style", add)
            self.assertNotIn("name", add)
            style_call = [a for (n, a) in calls if n == "command_run" and a["id"] == "text.setStyle"][0]
            self.assertEqual(style_call["params"], {"ids": [obj["id"]], "style": "Black"})
            name_call = [a for (n, a) in calls if n == "command_run" and a["id"] == "object.setProps"][0]
            self.assertEqual(name_call["params"], {"ids": [obj["id"]], "name": "Title"})

    def test_unknown_add_text_argument_is_reported(self):
        with fake_session() as vc:
            with self.assertRaises(VectorCraftError) as cm:
                vc.text("A", 1, 2, bogus=1)
            self.assertIn("unknown argument `bogus` for `add_text`", str(cm.exception))

    def test_run_surfaces_error_payload(self):
        with fake_session() as vc:
            with self.assertRaises(VectorCraftError) as cm:
                vc.run("no.such.command")
            self.assertIn("unknown command", str(cm.exception))

    def test_batch_success_and_failure(self):
        with fake_session() as vc:
            ok = vc.batch([{"id": "file.new", "params": {}}])
            self.assertEqual(ok["failed"], 0)
            with self.assertRaises(VectorCraftError) as cm:
                vc.batch([{"id": "fail"}])
            self.assertIn("command_batch failed", str(cm.exception))

    def test_export_infers_formats_including_png8(self):
        with fake_session() as vc:
            with tempfile.TemporaryDirectory() as td:
                self.assertEqual(vc.export(os.path.join(td, "a.png8"))["format"], "png8")
                self.assertEqual(vc.export(os.path.join(td, "a.svg"))["format"], "svg")
                self.assertEqual(vc.export(os.path.join(td, "a.tif"))["format"], "tiff")
                with self.assertRaises(VectorCraftError):
                    vc.export(os.path.join(td, "a.unknown"))

    def test_run_batch_error_text_raises(self):
        with fake_session() as vc:
            # command_batch failures are raised by default, but a plain {error: ...} payload
            # returned by command_run is also surfaced as VectorCraftError.
            with self.assertRaises(VectorCraftError):
                vc.run("nope")

    def test_preview_writes_png(self):
        with fake_session() as vc:
            with tempfile.TemporaryDirectory() as td:
                path = os.path.join(td, "sub", "p.png")
                data = vc.preview(path)
                self.assertTrue(data.startswith(b"\x89PNG"))
                self.assertTrue(os.path.isfile(path))


class LauncherTests(unittest.TestCase):
    def test_split_args_strips_quotes_and_keeps_backslashes(self):
        args = mcp_connect.split_args('--automation-read-root "D:\\my job\\out" --flag')
        self.assertEqual(args, ["--automation-read-root", "D:\\my job\\out", "--flag"])

    def test_build_args_defaults_to_live(self):
        env = {"VECTORCRAFT_MCP_MODE": "", "VECTORCRAFT_MCP_ARGS": ""}
        with mock.patch.dict(os.environ, env, clear=True):
            self.assertEqual(mcp_connect.build_args("cli", []), ["cli", "mcp"])

    def test_build_args_headless(self):
        with mock.patch.dict(os.environ, {"VECTORCRAFT_MCP_MODE": "headless"}, clear=True):
            self.assertEqual(mcp_connect.build_args("cli", []), ["cli", "mcp", "--headless"])

    def test_build_args_rejects_unknown_mode(self):
        with mock.patch.dict(os.environ, {"VECTORCRAFT_MCP_MODE": "headles"}, clear=True):
            with self.assertRaises(ValueError):
                mcp_connect.build_args("cli", [])

    def test_build_args_rejects_unknown_when_closed(self):
        with mock.patch.dict(os.environ, {"VECTORCRAFT_MCP_WHEN_CLOSED": "nope"}, clear=True):
            with self.assertRaises(ValueError):
                mcp_connect.build_args("cli", [])

    def test_build_args_env_args_and_when_closed(self):
        env = {"VECTORCRAFT_MCP_ARGS": '--automation-read-root "D:\\my job\\out"',
               "VECTORCRAFT_MCP_WHEN_CLOSED": "headless"}
        with mock.patch.dict(os.environ, env, clear=True):
            args = mcp_connect.build_args("cli", [])
        self.assertEqual(args, ["cli", "mcp", "--when-closed", "headless",
                                "--automation-read-root", "D:\\my job\\out"])

    def test_build_args_two_token_when_closed(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            args = mcp_connect.build_args("cli", ["--when-closed", "error"])
        self.assertEqual(args, ["cli", "mcp", "--when-closed", "error"])

    def test_build_args_rejects_bad_two_token_when_closed(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                mcp_connect.build_args("cli", ["--when-closed", "sometimes"])

    def test_print_command(self):
        import contextlib
        import io
        buf = io.StringIO()
        with mock.patch.object(mcp_connect, "find_cli",
                               return_value="C:/Program Files/VectorCraft/vectorcraft-cli.exe"):
            with mock.patch.dict(os.environ, {"VECTORCRAFT_MCP_MODE": "headless"}, clear=True):
                with contextlib.redirect_stdout(buf):
                    rc = mcp_connect.main(["--print"])
        self.assertEqual(rc, 0)
        self.assertIn("mcp --headless", buf.getvalue())

    def test_find_cli_is_shared(self):
        self.assertIs(mcp_connect.find_cli, vcmod.find_cli)


if __name__ == "__main__":
    unittest.main()
