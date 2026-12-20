#!/usr/bin/env python3
"""Minimal fake VectorCraft MCP server for offline unit tests of scripts/vc.py.

Speaks newline-delimited JSON-RPC 2.0 on stdio and mimics the parts of the real
server the client relies on. Test-only behaviour is selected with CLI flags
(which VectorCraft(extra_args=[...]) passes through after ``mcp``):

    --busy N          reject the first N tools/call requests with "engine is busy"
    --busy-iserror    deliver the busy refusal as an isError tool result instead
    --delay SECONDS   sleep before answering each tools/call (for timeout tests)
    --fail-tool NAME  return an isError result for that tool
"""
from __future__ import annotations

import base64
import json
import sys
import time

TOOL_PROPS = {
    "command_run": ["id", "params"],
    "command_list": ["filter", "brief"],
    "command_batch": ["steps", "atomic", "label", "stop_on_error"],
    "draw_shape": ["shape", "x", "y", "width", "height", "radius", "cx", "cy", "radius1",
                   "radius2", "sides", "points", "x1", "y1", "x2", "y2", "fill", "stroke",
                   "strokeWidth", "opacity", "name", "rotation"],
    "draw_path": ["d", "points", "closed", "fill", "stroke", "strokeWidth", "opacity",
                  "name", "cap", "join", "rotation"],
    "add_text": ["color", "fit", "fitMinPercent", "font", "height", "justify", "mode",
                 "path", "pathEffect", "size", "text", "vertical", "width", "x", "y"],
    "apply_effect": ["effect", "ids", "params"],
    "doc_inspect": ["depth", "ids", "kind", "limit", "offset", "childLimit"],
    "render_preview": ["max_side", "artboard"],
    "export": ["path", "format", "scale", "artboard", "selection", "range", "outlineText", "options"],
    "save_file": ["path", "preview", "compress", "options"],
    "echo": ["value"],
    "fake_state": [],
}
TOOLS = [{"name": name, "title": name, "description": name,
          "inputSchema": {"type": "object", "properties": {p: {"type": "string"} for p in props}}}
         for name, props in TOOL_PROPS.items()]
TINY_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
)


class Server:
    def __init__(self, argv):
        self.busy = 0
        self.busy_iserror = False
        self.delay = 0.0
        self.fail_tool = None
        i = 0
        while i < len(argv):
            a = argv[i]
            if a == "--busy" and i + 1 < len(argv):
                self.busy = int(argv[i + 1])
                i += 2
            elif a == "--busy-iserror":
                self.busy_iserror = True
                i += 1
            elif a == "--delay" and i + 1 < len(argv):
                self.delay = float(argv[i + 1])
                i += 2
            elif a == "--fail-tool" and i + 1 < len(argv):
                self.fail_tool = argv[i + 1]
                i += 2
            else:
                i += 1
        self.next_id = 100
        self.calls = []  # (tool, arguments)

    # ------------------------------------------------------------- transport
    @staticmethod
    def send(msg: dict) -> None:
        sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
        sys.stdout.flush()

    def result(self, rid, text: str, is_error: bool = False, image: bytes | None = None):
        content = [{"type": "text", "text": text}]
        if image is not None:
            content.append({"type": "image", "mimeType": "image/png",
                            "data": base64.b64encode(image).decode("ascii")})
        self.send({"jsonrpc": "2.0", "id": rid, "result": {"content": content, "isError": is_error}})

    def error(self, rid, message: str, code: int = -32000):
        self.send({"jsonrpc": "2.0", "id": rid, "error": {"code": code, "message": message}})

    # ------------------------------------------------------------- tools
    def call_tool(self, name: str, args: dict):
        self.calls.append((name, args))
        if name not in TOOL_PROPS:
            return json.dumps({"error": f"unknown tool `{name}`"}), True, None
        bad = sorted(k for k in args if k not in TOOL_PROPS[name])
        if bad:
            return f"unknown argument `{bad[0]}` for `{name}`", True, None
        if name == "command_run":
            cid = args.get("id")
            params = args.get("params") or {}
            if cid == "file.new":
                return json.dumps({"index": 0}), False, None
            if cid == "text.setStyle":
                style = params.get("style")
                if style is not None and style not in ("Regular", "Bold", "Black", "SemiBold", "Medium"):
                    return f"unknown style `{style}`", True, None
                return json.dumps({"ids": params.get("ids", [])}), False, None
            if cid == "object.setProps":
                return json.dumps({"ids": params.get("ids", [])}), False, None
            if cid == "layer.new":
                return json.dumps({"id": 10}), False, None
            if cid == "layer.setCurrent":
                return json.dumps({"ok": True}), False, None
            if cid == "document.preflight":
                return json.dumps({"checks": [{"kind": k, "status": "passed"} for k in
                                              ("fonts", "text", "links", "resolution")], "findings": []}), False, None
            if cid == "text.fontList":
                if params.get("family"):
                    return json.dumps({"family": params["family"], "styles": ["Regular", "Bold", "Black"]}), False, None
                return json.dumps({"families": ["Arial", "Inter", "Montserrat"]}), False, None
            return json.dumps({"error": f"unknown command `{cid}`"}), False, None
        if name == "command_batch":
            steps = args.get("steps") or []
            for i, st in enumerate(steps):
                if st.get("id") == "fail":
                    return json.dumps({"completed": i, "created": [], "failed": i + 1,
                                       "results": [{"error": "boom", "ok": False}]}), False, None
            return json.dumps({"completed": len(steps), "created": [], "failed": 0, "results": []}), False, None
        if name == "add_text":
            self.next_id += 1
            return json.dumps({"id": self.next_id}), False, None
        if name == "draw_shape":
            self.next_id += 1
            return json.dumps({"id": self.next_id, "shape": args.get("shape")}), False, None
        if name == "apply_effect":
            if not args.get("effect"):
                return json.dumps({"catalog": [{"id": "blur.gaussian", "defaults": {"radius": 4}}]}), False, None
            return json.dumps({"applied": args.get("effect")}), False, None
        if name == "render_preview":
            return json.dumps({"width": 1, "height": 1}), False, TINY_PNG
        if name in ("export", "save_file"):
            path = args.get("path")
            if path:
                with open(path, "wb") as fh:
                    fh.write(b"fake-output-" + b"x" * 600)
            out = {"path": path}
            if name == "export":
                out["format"] = args.get("format")
            return json.dumps(out), False, None
        if name == "doc_inspect":
            return json.dumps({"nodes": [], "layers": [], "history": []}), False, None
        if name == "echo":
            return json.dumps({"value": args.get("value")}), False, None
        if name == "fake_state":
            return json.dumps({"calls": self.calls}), False, None
        return json.dumps({}), False, None

    # ------------------------------------------------------------- loop
    def run(self) -> int:
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "id" not in msg:
                continue  # notification
            rid = msg["id"]
            method = msg.get("method")
            params = msg.get("params") or {}
            if method == "initialize":
                self.send({"jsonrpc": "2.0", "id": rid, "result": {
                    "protocolVersion": "2025-06-18",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "fake-vectorcraft", "version": "0.0.1"},
                }})
            elif method == "tools/list":
                self.send({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
            elif method == "tools/call":
                name = params.get("name")
                args = params.get("arguments") or {}
                if self.busy > 0:
                    self.busy -= 1
                    message = (f"the engine is busy: `tools/call {name}` has been running for 2 s and "
                               "this request was not run. Retry when it has finished.")
                    if self.busy_iserror:
                        self.result(rid, message, is_error=True)
                    else:
                        self.error(rid, message)
                    continue
                if self.delay > 0:
                    time.sleep(self.delay)
                if self.fail_tool and name == self.fail_tool:
                    self.result(rid, "forced failure", is_error=True)
                    continue
                text, is_error, image = self.call_tool(name, args)
                self.result(rid, text, is_error=is_error, image=image)
            else:
                self.error(rid, f"method not found: {method}", code=-32601)
        return 0


if __name__ == "__main__":
    sys.exit(Server(sys.argv[1:]).run())
