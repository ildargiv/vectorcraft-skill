#!/usr/bin/env python3
"""Quality gate for the VectorCraft skill documentation.

Checks, offline by default (against the generated reference in references/):
  1. Required skill files exist (SKILL.md, SKILL.en.md, scripts, hand-written refs).
  2. references/manifest.json is consistent with the generated pages
     (command count, namespace pages, MCP tool headings, effect headings, format sections).
  3. Every command id, MCP tool name and live-effect id written in back-ticks in the
     hand-written docs and in the example scripts actually exists in the catalogue.
  4. Every relative Markdown link resolves to a file.
  5. With --live: the installed VectorCraft CLI is reachable, versions match, and the
     live tools/list + effect catalogue match the manifest counts.

    python validate-docs.py           # offline gate
    python validate-docs.py --live    # also probe the installed app (headless)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(SCRIPTS)
REFS = os.path.join(SKILL, "references")
sys.path.insert(0, SCRIPTS)

REQUIRED_FILES = [
    "SKILL.md",
    "SKILL.en.md",
    "README.md",
    "references/manifest.json",
    "references/mcp-tools.md",
    "references/commands-index.md",
    "references/effects.md",
    "references/formats.md",
    "references/fonts.md",
    "references/design-craft.md",
    "references/workflows.md",
    "references/cookbook.md",
    "references/traps.md",
    "references/competitors.md",
    "references/live-app.md",
    "references/scripting.md",
    "scripts/mcp-connect.py",
    "scripts/vc.py",
    "scripts/refresh-reference.py",
    "scripts/validate-docs.py",
    "scripts/start-vectorcraft-app.ps1",
    "examples/aurora-poster/build.py",
]
HAND_WRITTEN = [
    "SKILL.md", "SKILL.en.md", "README.md",
    "references/design-craft.md", "references/workflows.md", "references/cookbook.md",
    "references/traps.md", "references/competitors.md", "references/live-app.md",
    "references/scripting.md",
]
GENERATED = {
    "mcp-tools.md", "commands-index.md", "effects.md", "formats.md", "fonts.md", "manifest.json",
}
# Tokens that look like ids but are not VectorCraft commands/tools/effects.
ALLOW_IDS = {
    "v0.26.0", "0.26.0",
}
ALLOW_SNAKE = {
    # Python / shell / markdown vocabulary that may appear in back-ticks
    "stop_on_error", "outline_text", "max_side", "extra_args", "json_rpc", "snake_case",
    "vectorcraft_cli", "mcp_connect", "refresh_reference", "validate_docs", "design_craft",
    "live_app", "plugin_api", "aurora_poster", "vectorcraft_mcp", "agent_folders",
}
EXT_SUFFIXES = {
    ".png", ".svg", ".svgz", ".pdf", ".ai", ".eps", ".json", ".md", ".txt", ".py", ".ps1",
    ".vectorcraft", ".drawcraft", ".vctemplate", ".jpg", ".jpeg", ".webp", ".gif", ".html",
    ".zip", ".css", ".toml", ".jsonc", ".exe", ".log", ".tif", ".tiff", ".psd", ".dxf",
}


class Report:
    def __init__(self):
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def ok(self, n=1):
        self.checks += n

    def err(self, msg: str):
        self.errors.append(msg)

    def warn(self, msg: str):
        self.warnings.append(msg)


def read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def load_catalog():
    """Catalogue ids from the generated reference pages (no CLI needed)."""
    commands: set[str] = set()
    cmd_dir = os.path.join(REFS, "commands")
    cmd_count = 0
    if os.path.isdir(cmd_dir):
        for f in sorted(os.listdir(cmd_dir)):
            if not f.endswith(".md"):
                continue
            for m in re.finditer(r"^## `([^`]+)`", read(os.path.join(cmd_dir, f)), re.M):
                commands.add(m.group(1))
                cmd_count += 1
    tools: set[str] = set()
    p = os.path.join(REFS, "mcp-tools.md")
    if os.path.isfile(p):
        for m in re.finditer(r"^### `([^`]+)`", read(p), re.M):
            tools.add(m.group(1))
    effects: set[str] = set()
    p = os.path.join(REFS, "effects.md")
    if os.path.isfile(p):
        for m in re.finditer(r"^#### `([^`]+)`", read(p), re.M):
            effects.add(m.group(1))
    return commands, tools, effects, cmd_count


def check_required(rep: Report) -> None:
    for rel in REQUIRED_FILES:
        if os.path.isfile(os.path.join(SKILL, rel)):
            rep.ok()
        else:
            rep.err(f"missing required file: {rel}")


def check_manifest(rep: Report, cmd_count: int, tools: set[str], effects: set[str]) -> None:
    manifest_path = os.path.join(REFS, "manifest.json")
    if not os.path.isfile(manifest_path):
        return
    man = json.loads(read(manifest_path))
    counts = man.get("counts", {})
    exp = {
        "commands": cmd_count,
        "mcp_tools": len(tools),
        "effects": len(effects),
        "namespaces": len(man.get("namespaces", [])),
    }
    for key, actual in exp.items():
        if counts.get(key) != actual:
            rep.err(f"manifest counts.{key}={counts.get(key)} but generated pages show {actual}")
        else:
            rep.ok()
    cmd_pages = sorted(f[:-3] for f in os.listdir(os.path.join(REFS, "commands")) if f.endswith(".md"))
    if cmd_pages != sorted(man.get("namespaces", [])):
        rep.err("manifest namespaces differ from references/commands/*.md")
    else:
        rep.ok()
    # mcp-tools index rows == tool headings
    txt = read(os.path.join(REFS, "mcp-tools.md"))
    idx = txt.split("## Tools in detail")[0]
    rows = re.findall(r"^\| `([a-z_]+)` \|", idx, re.M)
    if set(rows) != tools:
        rep.err(f"mcp-tools index rows ({len(rows)}) differ from tool headings ({len(tools)})")
    else:
        rep.ok()
    # format sections
    fmt = read(os.path.join(REFS, "formats.md"))
    fmt_sections = len(re.findall(r"^### `[a-z0-9]+`", fmt, re.M))
    if fmt_sections != counts.get("formats_writable"):
        rep.err(f"formats.md has {fmt_sections} writable sections, manifest says {counts.get('formats_writable')}")
    else:
        rep.ok()
    for f in man.get("files", []):
        if not os.path.isfile(os.path.join(REFS, f)):
            rep.err(f"manifest lists missing file references/{f}")
    rep.ok()


def check_links(rep: Report) -> None:
    for rel in HAND_WRITTEN:
        p = os.path.join(SKILL, rel)
        if not os.path.isfile(p):
            continue
        txt = read(p)
        for m in re.finditer(r"\]\(([^)\s]+)\)", txt):
            target = m.group(1)
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(p), target_path))
            if os.path.exists(resolved):
                rep.ok()
            else:
                rep.err(f"{rel}: broken link {target}")


def check_ids(rep: Report, commands: set[str], tools: set[str], effects: set[str]) -> None:
    """Every dotted token whose head is a real namespace / effect family / tool name must exist.

    Tokens with any other head (file names like ``vc.py``, option paths like ``options.quality``,
    data fields like ``ui.dialog``, domains like ``aurorafest.is``) are not command ids and are skipped.
    """
    known = commands | tools | effects
    heads = {c.split(".", 1)[0] for c in commands} | {e.split(".", 1)[0] for e in effects} | set(tools)
    ext = {s.lstrip(".") for s in EXT_SUFFIXES}
    id_re = re.compile(r"`([a-z][A-Za-z0-9]*(?:\.[A-Za-z0-9_]+)+)`")
    snake_re = re.compile(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`")

    def looks_like_id(tok: str) -> bool:
        if tok in known:
            return False
        if tok in ALLOW_IDS or re.fullmatch(r"v?\d+(\.\d+)+", tok):
            return False
        head, _, tail = tok.partition(".")
        return tail.lower() not in ext and head in heads

    for rel in HAND_WRITTEN:
        p = os.path.join(SKILL, rel)
        if not os.path.isfile(p):
            continue
        txt = strip_code_blocks(read(p))
        for m in id_re.finditer(txt):
            tok = m.group(1)
            if tok in known or not looks_like_id(tok):
                rep.ok()
            else:
                rep.err(f"{rel}: unknown id `{tok}`")
        for m in snake_re.finditer(txt):
            tok = m.group(1)
            if tok in known or tok in ALLOW_SNAKE:
                rep.ok()
            else:
                rep.err(f"{rel}: unknown tool/name `{tok}`")
    # example scripts: check quoted dotted ids only
    ex_dir = os.path.join(SKILL, "examples")
    if os.path.isdir(ex_dir):
        for root, dirs, files in os.walk(ex_dir):
            dirs[:] = [d for d in dirs if d not in ("out", "__pycache__")]
            for f in files:
                if not f.endswith(".py"):
                    continue
                p = os.path.join(root, f)
                rel = os.path.relpath(p, SKILL)
                for m in re.finditer(r"""["']([a-z][A-Za-z0-9]*(?:\.[A-Za-z0-9_]+)+)["']""", read(p)):
                    tok = m.group(1)
                    if tok in known or not looks_like_id(tok):
                        rep.ok()
                    else:
                        rep.err(f"{rel}: unknown command id in string literal `{tok}`")


def strip_code_blocks(txt: str) -> str:
    """Keep inline code spans, drop fenced code blocks (examples are checked elsewhere)."""
    out = []
    in_fence = False
    for line in txt.splitlines():
        if re.match(r"^\s*`{3,}", line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def check_frontmatter(rep: Report) -> None:
    for rel, lang in (("SKILL.md", "ru"), ("SKILL.en.md", "en")):
        p = os.path.join(SKILL, rel)
        if not os.path.isfile(p):
            continue
        txt = read(p)
        m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m:
            rep.err(f"{rel}: missing YAML front matter")
            continue
        fm = m.group(1)
        if not re.search(r"^name:\s*vectorcraft\s*$", fm, re.M):
            rep.err(f"{rel}: front matter name must be vectorcraft")
        else:
            rep.ok()
        dm = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not dm or len(dm.group(1)) < 60:
            rep.err(f"{rel}: front matter description missing/too short")
        else:
            rep.ok()
        if len(txt) < 4000:
            rep.warn(f"{rel}: unusually short ({len(txt)} chars)")


def check_live(rep: Report) -> None:
    try:
        import vc as vcmod
    except Exception as exc:
        rep.err(f"cannot import vc.py: {exc}")
        return
    cli = vcmod.find_cli()
    if not cli:
        rep.err("live check: vectorcraft-cli not found")
        return
    try:
        manifest = json.loads(read(os.path.join(REFS, "manifest.json")))
        with vcmod.VectorCraft(mode=vcmod.HEADLESS) as vc:
            tools = vc.tools()
            effects = vc.effect_catalog()
            cmds = vc.call("command_list", {"brief": True})
            counts = manifest["counts"]
            live_tools = len(tools)
            if live_tools != counts["mcp_tools"]:
                rep.err(f"live tools/list has {live_tools} tools, manifest says {counts['mcp_tools']} (run refresh-reference.py)")
            else:
                rep.ok()
            if len(effects) != counts["effects"]:
                rep.err(f"live effect catalogue has {len(effects)} effects, manifest says {counts['effects']}")
            else:
                rep.ok()
            live_cmds = len(cmds) if isinstance(cmds, list) else None
            if live_cmds is not None and live_cmds != counts["commands"]:
                rep.err(f"live command catalogue has {live_cmds} commands, manifest says {counts['commands']}")
            else:
                rep.ok()
            print(f"live: vectorcraft-cli reports {len(tools)} tools, {len(effects)} effects, {live_cmds} commands")
    except Exception as exc:
        rep.err(f"live check failed: {exc}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Validate the VectorCraft skill docs.")
    ap.add_argument("--live", action="store_true", help="also probe the installed VectorCraft (headless MCP)")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    rep = Report()
    commands, tools, effects, cmd_count = load_catalog()
    check_required(rep)
    check_frontmatter(rep)
    check_manifest(rep, cmd_count, tools, effects)
    check_links(rep)
    check_ids(rep, commands, tools, effects)
    if args.live:
        check_live(rep)

    if not args.quiet:
        for w in rep.warnings:
            print("WARN:", w)
    for e in rep.errors:
        print("ERROR:", e)
    print(f"catalog: {len(commands)} commands, {len(tools)} MCP tools, {len(effects)} effects; "
          f"checks passed: {rep.checks}; errors: {len(rep.errors)}; warnings: {len(rep.warnings)}")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
