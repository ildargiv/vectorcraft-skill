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
    python vc.py call doc_inspect "{\"depth\": 1}"
    python vc.py preview out.png
Add --live to attach to the open VectorCraft window instead of --headless.
"""
from __future__ import annotations

import base64
import json
import os
import shutil
import subprocess
import sys
import threading

__all__ = ["VectorCraft", "VectorCraftError", "find_cli", "LIVE", "HEADLESS"]

LIVE, HEADLESS = "live", "headless"
_EXT_FORMAT = {
    ".vectorcraft": "vectorcraft", ".drawcraft": "vectorcraft",
    ".svg": "svg", ".svgz": "svgz", ".pdf": "pdf", ".ai": "ai", ".eps": "eps",
    ".png": "png", ".jpg": "jpg", ".jpeg": "jpg", ".gif": "gif", ".webp": "webp",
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
    return ["/opt/vectorcraft/vectorcraft-cli", "/usr/local/bin/vectorcraft-cli"]


def find_cli() -> str | None:
    """Locate vectorcraft-cli.exe: VECTORCRAFT_CLI → PATH → known install dirs."""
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
    cli : path to vectorcraft-cli (default: :func:`find_cli`).
    extra_args : extra CLI flags, e.g. ["--automation-read-root", "D:/job"].
    """

    def __init__(self, mode: str = HEADLESS, cli: str | None = None, extra_args: list[str] | None = None):
        self.cli = cli or find_cli()
        if not self.cli:
            raise VectorCraftError(
                "vectorcraft-cli not found; install VectorCraft 0.26+ or set VECTORCRAFT_CLI"
            )
        self.mode = mode
        self.images: list[dict] = []      # images returned by the last call: {mimeType, data(bytes)}
        self.last_text: str = ""          # raw text of the last tool result
        args = [self.cli, "mcp"] + (["--headless"] if mode == HEADLESS else []) + list(extra_args or [])
        self._proc = subprocess.Popen(
            args,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace", bufsize=1,
        )
        self._stderr: list[str] = []
        threading.Thread(target=self._drain_stderr, daemon=True).start()
        self._next_id = 0
        self._rpc("initialize", {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "vectorcraft-skill-vc.py", "version": "1.0"},
        })
        self._notify("notifications/initialized", {})

    # ------------------------------------------------------------------ transport
    def _drain_stderr(self) -> None:
        try:
            for line in self._proc.stderr:  # type: ignore[union-attr]
                self._stderr.append(line.rstrip("\n"))
                del self._stderr[:-40]
        except (OSError, ValueError):
            pass

    def _notify(self, method: str, params: dict) -> None:
        self._proc.stdin.write(json.dumps({"jsonrpc": "2.0", "method": method, "params": params}, ensure_ascii=False) + "\n")
        self._proc.stdin.flush()

    def _rpc(self, method: str, params: dict):
        self._next_id += 1
        rid = self._next_id
        self._proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}, ensure_ascii=False) + "\n")
        self._proc.stdin.flush()
        while True:
            line = self._proc.stdout.readline()  # type: ignore[union-attr]
            if not line:
                detail = " | ".join(self._stderr[-5:])
                raise VectorCraftError(f"VectorCraft MCP server closed the connection. {detail}".strip())
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            if msg.get("id") == rid:
                if "error" in msg:
                    err = msg["error"]
                    raise VectorCraftError(f"{method}: {err.get('message', err)}")
                return msg.get("result", {})

    # ------------------------------------------------------------------ MCP tools
    def call(self, tool: str, arguments: dict | None = None):
        """Call any MCP tool by name. Returns parsed JSON (or raw text)."""
        result = self._rpc("tools/call", {"name": tool, "arguments": arguments or {}})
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
            raise VectorCraftError(f"command_batch failed at {res.get('failed')}: {json.dumps(res.get('results'), ensure_ascii=False)[-600:]}")
        return res

    # ------------------------------------------------------------------ high-level drawing
    def shape(self, shape: str, **kwargs):
        """draw_shape: rectangle | ellipse | polygon | star | line. Returns {id, …}."""
        return self.call("draw_shape", {"shape": shape, **{k: v for k, v in kwargs.items() if v is not None}})

    def path(self, **kwargs):
        """draw_path: pass points=[…] or d="M …", plus fill/stroke/name/opacity/effects."""
        return self.call("draw_path", {k: v for k, v in kwargs.items() if v is not None})

    def text(self, text: str, x: float, y: float, **kwargs):
        """add_text: point type at baseline (x, y), or area type with width/height."""
        return self.call("add_text", {"text": text, "x": x, "y": y, **{k: v for k, v in kwargs.items() if v is not None}})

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
               range: str | None = None, options: dict | None = None):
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
        proc = getattr(self, "_proc", None)
        if not proc:
            return
        try:
            if proc.stdin:
                proc.stdin.close()
        except OSError:
            pass
        try:
            proc.wait(timeout=4)
        except Exception:
            try:
                proc.terminate()
                proc.wait(timeout=4)
            except Exception:
                pass
        for stream in (proc.stdout, proc.stderr):
            try:
                if stream:
                    stream.close()
            except OSError:
                pass
        self._proc = None  # type: ignore[assignment]

    def __enter__(self) -> "VectorCraft":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()


# ---------------------------------------------------------------------- CLI
def _main(argv: list[str]) -> int:
    os.environ.setdefault("PYTHONUTF8", "1")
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
