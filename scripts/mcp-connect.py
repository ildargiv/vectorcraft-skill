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
    VECTORCRAFT_MCP_MODE        "live" (default) | "headless"
    VECTORCRAFT_MCP_WHEN_CLOSED launch | headless | error
    VECTORCRAFT_MCP_ARGS        extra CLI arguments, shell-split (e.g.
                                "--automation-read-root D:/job --automation-write-root D:/job/out")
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
import shutil
import subprocess
import sys

EXE = ".exe" if os.name == "nt" else ""
CLI_NAMES = ("vectorcraft-cli" + EXE, "vectorcraft-cli")


def _candidate_cli_paths() -> list[str]:
    """Every place a VectorCraft CLI is known to live, most likely first."""
    cands: list[str] = []
    if os.name == "nt":
        pf = os.environ.get("ProgramFiles", r"C:\Program Files")
        pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
        local = os.environ.get("LOCALAPPDATA", "")
        cands += [
            os.path.join(pf, "VectorCraft", "vectorcraft-cli.exe"),
            os.path.join(pf86, "VectorCraft", "vectorcraft-cli.exe"),
            os.path.join(local, "Programs", "VectorCraft", "vectorcraft-cli.exe"),
            os.path.join(local, "Programs", "ArtCraft", "VectorCraft", "vectorcraft-cli.exe"),
            os.path.join(local, "ArtCraft", "VectorCraft", "vectorcraft-cli.exe"),
        ]
    elif sys.platform == "darwin":
        cands += [
            "/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli",
            os.path.expanduser("~/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli"),
        ]
    else:
        cands += [
            "/opt/vectorcraft/vectorcraft-cli",
            "/usr/local/bin/vectorcraft-cli",
            os.path.expanduser("~/.local/bin/vectorcraft-cli"),
        ]
    return cands


def find_cli() -> str | None:
    """Resolve vectorcraft-cli: env override → PATH → known install dirs."""
    override = os.environ.get("VECTORCRAFT_CLI", "").strip().strip('"')
    if override:
        if os.path.isdir(override):
            for name in CLI_NAMES:
                p = os.path.join(override, name)
                if os.path.isfile(p):
                    return p
        elif os.path.isfile(override):
            return override
        else:
            found = shutil.which(override)
            if found:
                return found
    for name in CLI_NAMES:
        found = shutil.which(name)
        if found:
            return found
    for p in _candidate_cli_paths():
        if os.path.isfile(p):
            return p
    return None


def build_args(cli: str, own_args: list[str]) -> list[str]:
    """Compose the CLI argv for ``mcp`` from env and pass-through flags."""
    mode = os.environ.get("VECTORCRAFT_MCP_MODE", "live").strip().lower()
    headless = mode in ("headless", "private", "isolated", "1", "true")
    when_closed = os.environ.get("VECTORCRAFT_MCP_WHEN_CLOSED", "").strip().lower()
    extra: list[str] = []
    env_args = os.environ.get("VECTORCRAFT_MCP_ARGS", "").strip()
    if env_args:
        try:
            extra += shlex.split(env_args, posix=(os.name != "nt"))
        except ValueError:
            extra += env_args.split()

    # Pass-through flags given to this launcher itself.
    for a in own_args:
        if a in ("--headless", "--private"):
            headless = True
        elif a in ("--live",):
            headless = False
        elif a.startswith("--when-closed="):
            when_closed = a.split("=", 1)[1]
        else:
            extra.append(a)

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

    args = build_args(cli, own_args)

    if "--print" in own_args or "--print-command" in own_args:
        args = [a for a in args if a not in ("--print", "--print-command")]
        print(subprocess.list2cmdline(args) if os.name == "nt" else " ".join(shlex.quote(a) for a in args))
        return 0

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
