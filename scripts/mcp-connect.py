#!/usr/bin/env python3
r"""OpenCode MCP launcher for VectorCraft (self-healing, stdio byte-exact).

Registered in ~/.config/opencode/opencode.jsonc (Windows):

    "vectorcraft": {
      "type": "local",
      "command": ["python", "C:/Users/User/.config/opencode/skills/vectorcraft/scripts/mcp-connect.py"],
      "enabled": true
    }

What it does
------------
1. Finds ``vectorcraft-cli`` (VectorCraft 0.26+ ships it next to the desktop app).
2. Starts ``vectorcraft-cli mcp`` with the parent's stdio inherited verbatim, so
   the JSON-RPC stream is never touched, buffered or re-encoded by this wrapper.

Default mode: plain ``mcp``
---------------------------
Without ``--headless`` the CLI attaches to the *open* VectorCraft window when
the person has enabled Preferences › AI Integrations → "Let AI agents use this
window" and "Allow Agent Control" (the app writes ``agent-connection.json``).
Otherwise it runs a headless session. When the app is closed and agents are
allowed, the CLI follows the saved closed-app choice, or ``--when-closed``:

    VECTORCRAFT_MCP_WHEN_CLOSED=launch|headless|error   (CLI default: launch)

Force a private headless session (never touches the person's open window):

    VECTORCRAFT_MCP_MODE=headless        (or pass --headless to this script)

Environment overrides
---------------------
    VECTORCRAFT_CLI             full path to vectorcraft-cli.exe (or its folder)
    VECTORCRAFT_MCP_MODE        "live" (default) | "headless"; anything else is
                                rejected with exit code 2 (no silent fallback)
    VECTORCRAFT_MCP_WHEN_CLOSED launch | headless | error
    VECTORCRAFT_MCP_ARGS        extra CLI arguments, split shell-style on POSIX
                                and quote-aware on Windows (backslashes kept,
                                surrounding quotes stripped), e.g.
                                "--automation-read-root D:/job --automation-write-root D:/job/out"
    VECTORCRAFT_MCP_DEBUG=1     log the resolved command to stderr and to
                                %TEMP%\opencode\vectorcraft-mcp.log

``--automation-read-root`` / ``--automation-write-root`` imply a headless,
file-confined session in the CLI itself; pass them through VECTORCRAFT_MCP_ARGS
or after ``--`` on this script's command line.

Do NOT use the deprecated ``--connect host:port``: VectorCraft 0.26 replaced it
with the automatic window discovery described above.
"""
from __future__ import annotations

import os
import shlex
import subprocess
import sys

_SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from vc import find_cli  # noqa: E402  (single shared implementation)

HEADLESS_MODES = {"headless", "private", "isolated", "1", "true", "yes", "on"}
LIVE_MODES = {"", "live", "window", "attach", "0", "false", "no", "off"}
WHEN_CLOSED_VALUES = {"", "launch", "headless", "error"}


def split_args(text: str) -> list[str]:
    """Split VECTORCRAFT_MCP_ARGS: POSIX shlex, or quote-aware on Windows.

    On Windows ``shlex.split(..., posix=False)`` keeps the surrounding quotes in
    the token (``'"D:\\my job"'``), which breaks CLI path arguments. This parser
    strips quotes, keeps backslashes and joins adjacent quoted/unquoted chunks.
    """
    if os.name != "nt":
        try:
            return shlex.split(text)
        except ValueError:
            return text.split()
    tokens: list[str] = []
    cur: list[str] = []
    quote: str | None = None
    for ch in text:
        if quote:
            if ch == quote:
                quote = None
            else:
                cur.append(ch)
        elif ch in ('"', "'"):
            quote = ch
        elif ch.isspace():
            if cur:
                tokens.append("".join(cur))
                cur = []
        else:
            cur.append(ch)
    if cur:
        tokens.append("".join(cur))
    return tokens


def build_args(cli: str, own_args: list[str]) -> list[str]:
    """Compose the CLI argv for ``mcp`` from env and pass-through flags.

    Raises ValueError for unknown VECTORCRAFT_MCP_MODE / VECTORCRAFT_MCP_WHEN_CLOSED
    values instead of silently falling back to live-window control.
    """
    raw_mode = os.environ.get("VECTORCRAFT_MCP_MODE", "").strip().lower()
    if raw_mode in HEADLESS_MODES:
        headless = True
    elif raw_mode in LIVE_MODES:
        headless = False
    else:
        raise ValueError(
            f"invalid VECTORCRAFT_MCP_MODE={raw_mode!r}; expected 'live' or 'headless'"
        )
    when_closed = os.environ.get("VECTORCRAFT_MCP_WHEN_CLOSED", "").strip().lower()
    if when_closed not in WHEN_CLOSED_VALUES:
        raise ValueError(
            f"invalid VECTORCRAFT_MCP_WHEN_CLOSED={when_closed!r}; expected launch, headless or error"
        )
    extra: list[str] = []
    env_args = os.environ.get("VECTORCRAFT_MCP_ARGS", "").strip()
    if env_args:
        extra += split_args(env_args)

    # Pass-through flags given to this launcher itself.
    i = 0
    while i < len(own_args):
        a = own_args[i]
        if a in ("--headless", "--private"):
            headless = True
        elif a in ("--live",):
            headless = False
        elif a.startswith("--when-closed="):
            when_closed = a.split("=", 1)[1].strip().lower()
            if when_closed not in WHEN_CLOSED_VALUES:
                raise ValueError(
                    f"invalid --when-closed={when_closed!r}; expected launch, headless or error"
                )
        elif a == "--when-closed":
            if i + 1 >= len(own_args):
                raise ValueError("--when-closed requires a value: launch, headless or error")
            when_closed = own_args[i + 1].strip().lower()
            if when_closed not in WHEN_CLOSED_VALUES:
                raise ValueError(
                    f"invalid --when-closed={when_closed!r}; expected launch, headless or error"
                )
            i += 1
        else:
            extra.append(a)
        i += 1

    args = [cli, "mcp"]
    if headless:
        args.append("--headless")
    if when_closed:
        # --when-closed implies a non-headless start; harmless when headless.
        if "--headless" not in args:
            args += ["--when-closed", when_closed]
    args += extra
    return args


def _debug(message: str) -> None:
    if os.environ.get("VECTORCRAFT_MCP_DEBUG", "").strip() in ("1", "true", "yes"):
        try:
            print("[vectorcraft-mcp] " + message, file=sys.stderr, flush=True)
            log_dir = os.path.join(
                os.environ.get("TEMP") or os.environ.get("TMP") or os.path.expanduser("~"),
                "opencode",
            )
            os.makedirs(log_dir, exist_ok=True)
            with open(os.path.join(log_dir, "vectorcraft-mcp.log"), "a", encoding="utf-8") as fh:
                fh.write(message + "\n")
        except OSError:
            pass


def main(argv: list[str] | None = None) -> int:
    own_args = list(sys.argv[1:] if argv is None else argv)

    cli = find_cli()
    if not cli:
        print(
            "vectorcraft launcher: vectorcraft-cli not found.\n"
            "  Install VectorCraft 0.26+ or set VECTORCRAFT_CLI to the full path of\n"
            "  vectorcraft-cli.exe (Windows: C:\\Program Files\\VectorCraft\\vectorcraft-cli.exe).",
            file=sys.stderr,
        )
        return 127

    try:
        args = build_args(cli, own_args)
    except ValueError as exc:
        print(f"vectorcraft launcher: {exc}", file=sys.stderr)
        return 2

    if "--print" in own_args or "--print-command" in own_args:
        args = [a for a in args if a not in ("--print", "--print-command")]
        print(subprocess.list2cmdline(args) if os.name == "nt" else " ".join(shlex.quote(a) for a in args))
        return 0

    if "--headless" not in args:
        print(
            "[vectorcraft-mcp] live mode: attaches to the open VectorCraft window when "
            "AI Integrations are enabled (otherwise headless). "
            "Set VECTORCRAFT_MCP_MODE=headless for a private session.",
            file=sys.stderr, flush=True,
        )
    _debug("exec: " + (subprocess.list2cmdline(args) if os.name == "nt" else " ".join(args)))

    # Inherit the parent's stdio verbatim: no pipes, nothing to dead-lock,
    # byte-exact JSON-RPC in both directions.
    try:
        proc = subprocess.Popen(args, stdin=None, stdout=None, stderr=None, close_fds=True)
    except OSError as exc:
        print(f"vectorcraft launcher: cannot start {cli!r}: {exc}", file=sys.stderr)
        return 1

    try:
        return proc.wait()
    except KeyboardInterrupt:
        try:
            proc.terminate()
        except OSError:
            pass
        try:
            return proc.wait(timeout=5)
        except Exception:
            return 130


if __name__ == "__main__":
    sys.exit(main())
