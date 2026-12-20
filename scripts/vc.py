#!/usr/bin/env python3
"""vc.py — tiny, dependency-free VectorCraft client for scripts and examples.

Speaks the VectorCraft MCP server over stdio (line-delimited JSON-RPC 2.0), so
anything the AI agent can do through the VectorCraft MCP tools, a Python script
can do too — deterministically, without an LLM in the loop.

    from vc import VectorCraft

    with VectorCraft() as vc:                 # private headless session
        vc.run("file.new", {"width": 1080, "height": 1350, "units": "Pixels"})
        vc.shape("rectangle", x=0, y=0, width=1080, height=1350,
                 fill="#0b1030", stroke="none", name="Sky")
        # style= is a convenience: vc.text() applies it via text.setStyle
        title = vc.text("AURORA", 68, 410, font="Montserrat", style="Black",
                        size=196, color="#f7f3ea")
        vc.effect("stylize.dropShadow", ids=[title["id"]],
                  params={"x": 0, "y": 12, "blur": 24, "opacity": 45})
        vc.preview("preview.png")             # render_preview → PNG file
        vc.save("poster.vectorcraft")
        vc.export("poster.png", scale=1)
        vc.export("poster.svg", outline_text=True)

Command line:
    python vc.py tools
    python vc.py run document.formats
    python vc.py call doc_inspect "{\\"depth\\": 1}"
    python vc.py preview out.png
Add --live to attach to the open VectorCraft window instead of --headless.
"""
from __future__ import annotations

import base64
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time

__all__ = ["VectorCraft", "VectorCraftError", "find_cli", "cli_version", "LIVE", "HEADLESS"]

LIVE, HEADLESS = "live", "headless"
_EXT_FORMAT = {
    ".vectorcraft": "vectorcraft", ".drawcraft": "vectorcraft",
    ".svg": "svg", ".svgz": "svgz", ".pdf": "pdf", ".ai": "ai", ".eps": "eps",
    ".png": "png", ".png8": "png8", ".jpg": "jpg", ".jpeg": "jpg", ".gif": "gif", ".webp": "webp",
    ".tif": "tiff", ".tiff": "tiff", ".bmp": "bmp",
    ".vctemplate": "template", ".txt": "txt", ".dxf": "dxf", ".emf": "emf",
    ".wmf": "wmf", ".hpgl": "hpgl", ".plt": "hpgl", ".tga": "tga", ".psd": "psd",
    ".cmx": "cmx", ".pict": "pict", ".dwg": "dwg",
}


class VectorCraftError(RuntimeError):
    """A tool call or JSON-RPC request failed."""


def _candidate_cli_paths() -> list[str]:
    exe = ".exe" if os.name == "nt" else ""
    if os.name == "nt":
        pf = os.environ.get("ProgramFiles", r"C:\Program Files")
        pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
        local = os.environ.get("LOCALAPPDATA", "")
        return [
            os.path.join(pf, "VectorCraft", "vectorcraft-cli" + exe),
            os.path.join(pf86, "VectorCraft", "vectorcraft-cli" + exe),
            os.path.join(local, "Programs", "VectorCraft", "vectorcraft-cli" + exe),
            os.path.join(local, "Programs", "ArtCraft", "VectorCraft", "vectorcraft-cli" + exe),
            os.path.join(local, "ArtCraft", "VectorCraft", "vectorcraft-cli" + exe),
        ]
    if sys.platform == "darwin":
        return [
            "/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli",
            os.path.expanduser("~/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli"),
        ]
    return [
        "/opt/vectorcraft/vectorcraft-cli",
        "/usr/local/bin/vectorcraft-cli",
        os.path.expanduser("~/.local/bin/vectorcraft-cli"),
    ]


def find_cli() -> str | None:
    """Locate vectorcraft-cli: VECTORCRAFT_CLI → PATH → known install dirs.

    Single source of truth shared by scripts/mcp-connect.py and the examples.
    """
    override = os.environ.get("VECTORCRAFT_CLI", "").strip().strip('"')
    if override:
        if os.path.isdir(override):
            for name in (("vectorcraft-cli.exe", "vectorcraft-cli") if os.name == "nt" else ("vectorcraft-cli",)):
                p = os.path.join(override, name)
                if os.path.isfile(p):
                    return p
        elif os.path.isfile(override):
            return override
        else:
            found = shutil.which(override)
            if found:
                return found
    for name in (("vectorcraft-cli.exe", "vectorcraft-cli") if os.name == "nt" else ("vectorcraft-cli",)):
        found = shutil.which(name)
        if found:
            return found
    for p in _candidate_cli_paths():
        if os.path.isfile(p):
            return p
    return None


def decode_output(data: bytes) -> str:
    """Decode CLI stdout: UTF-8 (with/without BOM) or UTF-16 (PowerShell redirects)."""
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16", errors="replace")
    if data.startswith(b"\xef\xbb\xbf"):
        return data.decode("utf-8-sig", errors="replace")
    return data.decode("utf-8", errors="replace")


def cli_version(cli: str | None = None) -> str:
    """Version reported by ``vectorcraft-cli --version`` (e.g. ``"0.26.0"``), or ``"unknown (...)"``."""
    path = cli or find_cli()
    if not path:
        return "unknown (vectorcraft-cli not found)"
    try:
        out = subprocess.run([path, "--version"], capture_output=True, timeout=30)
        text = decode_output(out.stdout).strip() or decode_output(out.stderr).strip()
        m = re.search(r"vectorcraft[^\d\n]*(\d+\.\d+\.\d+)", text, re.I) or re.search(r"(\d+\.\d+\.\d+)", text)
        return m.group(1) if m else text
    except Exception as exc:  # pragma: no cover
        return f"unknown ({exc})"


class VectorCraft:
    """One VectorCraft MCP session (headless by default).

    Parameters
    ----------
    mode : "headless" (default) or "live"
        "headless" always passes ``--headless``: a private in-process document,
        safe for scripts and CI, never touches the person's open window.
        "live" runs plain ``vectorcraft-cli mcp``, which attaches to the open
        app when AI Integrations are enabled and otherwise behaves as the CLI
        decides.
    cli : path to vectorcraft-cli (default: :func:`find_cli`), or an argv list
        such as ``[sys.executable, "fake_server.py"]`` (used by the unit tests).
    extra_args : extra CLI flags, e.g. ["--automation-read-root", "D:/job"].
    timeout : seconds to wait for one JSON-RPC response (``None`` = forever).
    busy_retries : how many times to retry a transient ``engine is busy`` error.
    busy_backoff : first retry delay in seconds (doubles on each retry).

    Instances are safe to share between threads: every request/response pair is
    serialized with a re-entrant lock.
    """

    def __init__(self, mode: str = HEADLESS, cli: str | list[str] | tuple[str, ...] | None = None,
                 extra_args: list[str] | None = None, timeout: float | None = 120.0,
                 busy_retries: int = 4, busy_backoff: float = 0.25):
        if mode not in (HEADLESS, LIVE):
            raise VectorCraftError(f"mode must be {HEADLESS!r} or {LIVE!r}, got {mode!r}")
        if isinstance(cli, (list, tuple)):
            base = [str(a) for a in cli]
            if not base:
                raise VectorCraftError("cli argv list is empty")
        else:
            cli_path = cli or find_cli()
            if not cli_path:
                raise VectorCraftError(
                    "vectorcraft-cli not found; install VectorCraft 0.26+ or set VECTORCRAFT_CLI"
                )
            base = [cli_path]
        self.cli = base[0]
        self.mode = mode
        self.timeout = timeout
        self.busy_retries = max(0, int(busy_retries))
        self.busy_backoff = max(0.0, float(busy_backoff))
        self.images: list[dict] = []      # images returned by the last call: {mimeType, data(bytes)}
        self.last_text: str = ""          # raw text of the last tool result
        self.server_info: dict = {}       # serverInfo from the initialize result
        self.protocol_version: str = ""
        self._lock = threading.RLock()
        self._lines: queue.Queue = queue.Queue()
        self._stderr: list[str] = []
        args = base + ["mcp"] + (["--headless"] if mode == HEADLESS else []) + list(extra_args or [])
        self._proc = subprocess.Popen(
            args,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace", bufsize=1,
        )
        self._next_id = 0
        threading.Thread(target=self._drain_stdout, args=(self._proc.stdout,), daemon=True).start()
        threading.Thread(target=self._drain_stderr, args=(self._proc.stderr,), daemon=True).start()
        init = self._rpc("initialize", {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "vectorcraft-skill-vc.py", "version": "1.1"},
        })
        if isinstance(init, dict):
            self.server_info = init.get("serverInfo") or {}
            self.protocol_version = str(init.get("protocolVersion") or "")
        self._notify("notifications/initialized", {})

    # ------------------------------------------------------------------ transport
    def _drain_stdout(self, stream) -> None:
        try:
            for line in stream:
                self._lines.put(line)
        except (OSError, ValueError):
            pass
        finally:
            self._lines.put(None)  # EOF sentinel

    def _drain_stderr(self, stream) -> None:
        try:
            for line in stream:
                self._stderr.append(line.rstrip("\n"))
                del self._stderr[:-40]
        except (OSError, ValueError):
            pass

    def _write(self, payload: dict) -> None:
        proc = getattr(self, "_proc", None)
        if not proc or not proc.stdin:
            raise VectorCraftError("VectorCraft session is closed")
        try:
            proc.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
            proc.stdin.flush()
        except (OSError, ValueError) as exc:
            raise VectorCraftError(f"VectorCraft MCP server is not accepting input: {exc}") from exc

    def _notify(self, method: str, params: dict) -> None:
        with self._lock:
            self._write({"jsonrpc": "2.0", "method": method, "params": params})

    def _rpc(self, method: str, params: dict):
        with self._lock:
            self._next_id += 1
            rid = self._next_id
            self._write({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
            deadline = None if self.timeout is None else time.monotonic() + self.timeout
            while True:
                if deadline is None:
                    line = self._lines.get()
                else:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise VectorCraftError(
                            f"{method}: no response from VectorCraft MCP server within {self.timeout:g}s"
                        )
                    try:
                        line = self._lines.get(timeout=remaining)
                    except queue.Empty:
                        raise VectorCraftError(
                            f"{method}: no response from VectorCraft MCP server within {self.timeout:g}s"
                        ) from None
                if line is None:
                    detail = " | ".join(self._stderr[-5:])
                    raise VectorCraftError(f"VectorCraft MCP server closed the connection. {detail}".strip())
                line = line.strip()
                if not line:
                    continue
                try:
                    msg = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if msg.get("id") != rid:
                    continue  # notification or stale response
                if "error" in msg:
                    err = msg["error"]
                    raise VectorCraftError(f"{method}: {err.get('message', err)}")
                return msg.get("result", {})

    @staticmethod
    def _is_busy(message: str) -> bool:
        low = message.lower()
        return "engine is busy" in low or "request was not run" in low

    # ------------------------------------------------------------------ MCP tools
    def call(self, tool: str, arguments: dict | None = None):
        """Call any MCP tool by name. Returns parsed JSON (or raw text).

        Transient "engine is busy" refusals (the server explicitly says the
        request was *not* run) are retried with exponential backoff.
        """
        with self._lock:
            attempt = 0
            while True:
                try:
                    result = self._rpc("tools/call", {"name": tool, "arguments": arguments or {}})
                except VectorCraftError as exc:
                    if self._is_busy(str(exc)) and attempt < self.busy_retries:
                        attempt += 1
                        time.sleep(self.busy_backoff * (2 ** (attempt - 1)))
                        continue
                    raise
                self.images = []
                texts: list[str] = []
                for item in result.get("content", []) or []:
                    kind = item.get("type")
                    if kind == "text":
                        texts.append(item.get("text", ""))
                    elif kind == "image":
                        self.images.append({
                            "mimeType": item.get("mimeType", "image/png"),
                            "data": base64.b64decode(item.get("data", "")),
                        })
                text = "\n".join(t for t in texts if t).strip()
                self.last_text = text
                if result.get("isError"):
                    if self._is_busy(text) and attempt < self.busy_retries:
                        attempt += 1
                        time.sleep(self.busy_backoff * (2 ** (attempt - 1)))
                        continue
                    raise VectorCraftError(f"{tool}: {text or 'tool error'}")
                if not text:
                    return None
                try:
                    return json.loads(text)
                except json.JSONDecodeError:
                    return text

    def rpc(self, method: str, params: dict | None = None):
        """Raw JSON-RPC request (e.g. "tools/list", "prompts/list", "resources/list")."""
        return self._rpc(method, params or {})

    def tools(self) -> list[dict]:
        """List MCP tools (name, description, inputSchema)."""
        return self.rpc("tools/list").get("tools", [])

    def run(self, command: str, params: dict | None = None):
        """Run any engine command by id: command_run(id=command, params=params)."""
        res = self.call("command_run", {"id": command, "params": params if params is not None else {}})
        # command_run wraps failures as {"error": ...} text on some builds
        if isinstance(res, dict) and set(res.keys()) == {"error"}:
            raise VectorCraftError(f"{command}: {res['error']}")
        return res

    def batch(self, steps: list[dict], atomic: bool = True, label: str | None = None,
              stop_on_error: bool = True, raise_on_fail: bool = True) -> dict:
        """Run steps [{id, params}, …] via command_batch; steps may be draw_shape/draw_path."""
        args: dict = {"steps": steps, "atomic": atomic, "stop_on_error": stop_on_error}
        if label:
            args["label"] = label
        res = self.call("command_batch", args)
        if raise_on_fail and isinstance(res, dict) and res.get("failed"):
            raise VectorCraftError(
                f"command_batch failed at {res.get('failed')}: "
                f"{json.dumps(res.get('results'), ensure_ascii=False)[-600:]}"
            )
        return res

    # ------------------------------------------------------------------ high-level drawing
    def shape(self, shape: str, **kwargs):
        """draw_shape: rectangle | ellipse | polygon | star | line. Returns {id, …}."""
        return self.call("draw_shape", {"shape": shape, **{k: v for k, v in kwargs.items() if v is not None}})

    def path(self, **kwargs):
        """draw_path: pass points=[…] or d="M …", plus fill/stroke/name/opacity/effects."""
        return self.call("draw_path", {k: v for k, v in kwargs.items() if v is not None})

    def text(self, text: str, x: float, y: float, **kwargs):
        """add_text: point type at baseline (x, y), or area type with width/height.

        Convenience over the raw tool (which takes neither): ``style="Black"``
        is applied afterwards with ``text.setStyle`` and ``name="…"`` with
        ``object.setProps``. All other keyword arguments go to ``add_text``.
        """
        style = kwargs.pop("style", None)
        name = kwargs.pop("name", None)
        args = {"text": text, "x": x, "y": y, **{k: v for k, v in kwargs.items() if v is not None}}
        obj = self.call("add_text", args)
        oid = obj.get("id") if isinstance(obj, dict) else None
        if oid is not None:
            if style:
                self.run("text.setStyle", {"ids": [oid], "style": style})
            if name:
                self.run("object.setProps", {"ids": [oid], "name": name})
        return obj

    def effect(self, effect: str, ids=None, params: dict | None = None, **extra):
        """apply_effect: append a live effect (see references/effects.md)."""
        args: dict = {"effect": effect, "params": params or {}}
        if ids is not None:
            args["ids"] = [ids] if isinstance(ids, int) else list(ids)
        args.update(extra)
        return self.call("apply_effect", args)

    def effect_catalog(self) -> list[dict]:
        """All live effects with labels, params docs and defaults."""
        return (self.call("apply_effect", {}) or {}).get("catalog", [])

    def inspect(self, **kwargs):
        """doc_inspect: artboards, layer tree, selection, history."""
        return self.call("doc_inspect", kwargs)

    def render(self, max_side: int | None = None, artboard: int | None = None) -> bytes:
        """render_preview → PNG bytes (does not change the document)."""
        args: dict = {}
        if max_side is not None:
            args["max_side"] = max_side
        if artboard is not None:
            args["artboard"] = artboard
        self.call("render_preview", args)
        if not self.images:
            raise VectorCraftError("render_preview returned no image")
        return self.images[0]["data"]

    def preview(self, path: str | None = None, max_side: int | None = None, artboard: int | None = None) -> bytes:
        """render_preview and save the PNG to `path` (when given). Returns PNG bytes."""
        data = self.render(max_side=max_side, artboard=artboard)
        if path:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
        return data

    # ------------------------------------------------------------------ files
    def save(self, path: str, **kwargs):
        """save_file: native .vectorcraft (or svg/pdf/ai/eps/template by extension)."""
        return self.call("save_file", {"path": path, **{k: v for k, v in kwargs.items() if v is not None}})

    def export(self, path: str, format: str | None = None, *, scale: float | None = None,
               artboard: int | None = None, outline_text: bool = False, selection: bool = False,
               range: str | None = None, options: dict | None = None):  # noqa: A002 (public API name)
        """export: write any writable format (format inferred from the extension)."""
        fmt = format or _EXT_FORMAT.get(os.path.splitext(path)[1].lower())
        if not fmt:
            raise VectorCraftError(f"cannot infer export format from {path!r}; pass format=")
        args: dict = {"path": path, "format": fmt}
        if scale is not None:
            args["scale"] = scale
        if artboard is not None:
            args["artboard"] = artboard
        if outline_text:
            args["outlineText"] = True
        if selection:
            args["selection"] = True
        if range:
            args["range"] = range
        if options:
            args["options"] = options
        return self.call("export", args)

    # ------------------------------------------------------------------ lifecycle
    def close(self) -> None:
        with self._lock:
            proc = getattr(self, "_proc", None)
            if not proc:
                return
            self._proc = None  # type: ignore[assignment]
            try:
                if proc.stdin:
                    proc.stdin.close()
            except (OSError, ValueError):
                pass
            try:
                proc.wait(timeout=4)
            except Exception:
                try:
                    proc.terminate()
                    proc.wait(timeout=4)
                except Exception:
                    try:
                        proc.kill()
                        proc.wait(timeout=2)
                    except Exception:
                        pass
            for stream in (proc.stdout, proc.stderr):
                try:
                    if stream:
                        stream.close()
                except (OSError, ValueError):
                    pass

    def __enter__(self) -> VectorCraft:
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()


# ---------------------------------------------------------------------- CLI
def _force_utf8_stdio() -> None:
    """Make stdout/stderr UTF-8 even on a Windows console with a legacy code page."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[union-attr]
        except (AttributeError, ValueError, OSError):
            pass


def _main(argv: list[str]) -> int:
    _force_utf8_stdio()
    args = list(argv)
    mode = HEADLESS
    if "--live" in args:
        mode = LIVE
        args.remove("--live")
    if not args or args[0] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    cmd = args[0]
    with VectorCraft(mode=mode) as vc:
        if cmd == "tools":
            data = (vc.call("command_list", {"brief": True, "filter": args[1]}) if len(args) > 1
                    else None)
            if data is None:
                out = [{"name": t["name"], "title": t.get("title", ""),
                        "description": (t.get("description") or "").split("\n")[0]}
                       for t in vc.tools()]
                print(json.dumps(out, ensure_ascii=False, indent=1))
            else:
                print(json.dumps(data, ensure_ascii=False, indent=1))
            return 0
        if cmd == "call" and len(args) >= 2:
            res = vc.call(args[1], json.loads(args[2]) if len(args) > 2 else {})
            if vc.images and len(args) > 3:
                with open(args[3], "wb") as fh:
                    fh.write(vc.images[0]["data"])
                print(f"saved image {args[3]} ({len(vc.images[0]['data'])} bytes)")
            print(json.dumps(res, ensure_ascii=False, indent=1))
            return 0
        if cmd == "run" and len(args) >= 2:
            res = vc.run(args[1], json.loads(args[2]) if len(args) > 2 else {})
            print(json.dumps(res, ensure_ascii=False, indent=1))
            return 0
        if cmd == "preview":
            p = args[1] if len(args) > 1 else "preview.png"
            data = vc.preview(p, max_side=int(args[2]) if len(args) > 2 else None)
            print(f"saved {p} ({len(data)} bytes)")
            return 0
    print(f"unknown command: {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv[1:]))
