#!/usr/bin/env python3
"""Quality gate for the VectorCraft skill documentation.

Checks, offline by default (against the generated reference in references/):
  1. Required skill files exist (SKILL.md, SKILL.en.md, scripts, hand-written refs).
  2. references/manifest.json is consistent with the generated pages
     (command count, namespaces, UI-only count, MCP tools/prompts/resources,
     effects, formats readable/writable, fonts, references, examples).
  3. Every command id, MCP tool name and live-effect id written in back-ticks in the
     hand-written docs and in the example scripts actually exists in the catalogue.
  4. JSON tool snippets {"tool": ..., "arguments": {...}} in hand-written docs use
     only arguments declared by that tool's schema (catches e.g. add_text style=).
  5. Every relative Markdown link resolves to a file.
  6. With --live: the installed VectorCraft CLI is reachable, its version matches
     manifest.vectorcraft_version, and the live tool/effect/command catalogues
     match the generated reference by name (not only by count).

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
    "examples/common.py",
    "examples/README.md",
    "examples/aurora-poster/build.py",
    "examples/logo-sheet/build.py",
    "examples/icon-set/build.py",
    "examples/impact-report/build.py",
    "tests/run_tests.py",
    "tests/test_smoke.py",
    "tests/test_docs.py",
    "tests/test_examples.py",
    "tests/test_vc_unit.py",
    "tests/test_readme_snippet.py",
    "tests/fake_mcp_server.py",
]
HAND_WRITTEN = [
    "SKILL.md", "SKILL.en.md", "README.md",
    "references/design-craft.md", "references/workflows.md", "references/cookbook.md",
    "references/traps.md", "references/competitors.md", "references/live-app.md",
    "references/scripting.md",
]
LINK_CHECK_EXTRA = ["references/commands-index.md", "examples/README.md"]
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
    "emit_result", "new_layer", "out_dir", "text_style", "fake_mcp_server", "run_tests",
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
    ui_commands = 0
    cmd_dir = os.path.join(REFS, "commands")
    cmd_count = 0
    if os.path.isdir(cmd_dir):
        for f in sorted(os.listdir(cmd_dir)):
            if not f.endswith(".md"):
                continue
            page = read(os.path.join(cmd_dir, f))
            for m in re.finditer(r"^## `([^`]+)`", page, re.M):
                commands.add(m.group(1))
                cmd_count += 1
            ui_commands += page.count("**UI-only**")
    tools: set[str] = set()
    tool_schemas: dict[str, set[str]] = {}
    p = os.path.join(REFS, "mcp-tools.md")
    if os.path.isfile(p):
        txt = read(p)
        heads = list(re.finditer(r"^### `([^`]+)`[^\n]*$", txt, re.M))
        for i, m in enumerate(heads):
            name = m.group(1)
            start = m.end()
            end = heads[i + 1].start() if i + 1 < len(heads) else len(txt)
            body = txt[start:end]
            cut = re.search(r"^## ", body, re.M)
            if cut:
                body = body[:cut.start()]
            tools.add(name)
            tool_schemas[name] = set(re.findall(r"^\| `([A-Za-z0-9_]+)` \|", body, re.M))
    effects: set[str] = set()
    p = os.path.join(REFS, "effects.md")
    if os.path.isfile(p):
        for m in re.finditer(r"^#### `([^`]+)`", read(p), re.M):
            effects.add(m.group(1))
    return commands, tools, effects, cmd_count, ui_commands, tool_schemas


def _section(txt: str, start_marker: str, end_markers: tuple[str, ...]) -> str:
    i = txt.find(start_marker)
    if i < 0:
        return ""
    rest = txt[i + len(start_marker):]
    ends = [rest.find(m) for m in end_markers if rest.find(m) >= 0]
    return rest[:min(ends)] if ends else rest


def _table_rows(section: str, first_cell_prefix: str = "| `") -> int:
    return sum(1 for line in section.splitlines() if line.startswith(first_cell_prefix))


def check_required(rep: Report) -> None:
    for rel in REQUIRED_FILES:
        if os.path.isfile(os.path.join(SKILL, rel)):
            rep.ok()
        else:
            rep.err(f"missing required file: {rel}")


def check_manifest(rep: Report, cmd_count: int, tools: set[str], effects: set[str],
                   ui_commands: int) -> None:
    manifest_path = os.path.join(REFS, "manifest.json")
    if not os.path.isfile(manifest_path):
        return
    man = json.loads(read(manifest_path))
    counts = man.get("counts", {})
    exp = {
        "commands": cmd_count,
        "ui_commands": ui_commands,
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

    # mcp-tools: index rows == tool headings; prompts/resources counts
    txt = read(os.path.join(REFS, "mcp-tools.md"))
    idx = txt.split("## Tools in detail")[0]
    rows = re.findall(r"^\| `([a-z_]+)` \|", idx, re.M)
    if set(rows) != tools:
        rep.err(f"mcp-tools index rows ({len(rows)}) differ from tool headings ({len(tools)})")
    else:
        rep.ok()
    prompts = _table_rows(_section(txt, "## MCP prompts", ("\n## MCP resources", "\n## ")))
    if prompts != counts.get("mcp_prompts"):
        rep.err(f"mcp-tools.md lists {prompts} prompts, manifest says {counts.get('mcp_prompts')}")
    else:
        rep.ok()
    res_sec = _section(txt, "## MCP resources", ("\n### Resource templates", "\n## "))
    resources = _table_rows(res_sec, "| `vectorcraft://")
    if resources != counts.get("mcp_resources"):
        rep.err(f"mcp-tools.md lists {resources} resources, manifest says {counts.get('mcp_resources')}")
    else:
        rep.ok()

    # formats: matrix read/write flags and writable detail sections
    fmt = read(os.path.join(REFS, "formats.md"))
    readable = writable = 0
    for line in fmt.splitlines():
        if not re.match(r"^\| `[a-z0-9]+` \|", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 7 and cells[4] in ("✓", "—") and cells[5] in ("✓", "—"):
            readable += cells[4] == "✓"
            writable += cells[5] == "✓"
    for key, actual in (("formats_readable", readable), ("formats_writable", writable)):
        if counts.get(key) != actual:
            rep.err(f"formats.md matrix shows {actual} {key.split('_')[1]} formats, manifest says {counts.get(key)}")
        else:
            rep.ok()
    fmt_sections = len(re.findall(r"^### `[a-z0-9]+`", fmt, re.M))
    if fmt_sections != counts.get("formats_writable"):
        rep.err(f"formats.md has {fmt_sections} writable sections, manifest says {counts.get('formats_writable')}")
    else:
        rep.ok()

    # fonts
    fonts_txt = read(os.path.join(REFS, "fonts.md"))
    fam_seg = _section(fonts_txt, "## Families", ("\n## ",))
    fams = re.findall(r"`([^`]+)`", fam_seg)
    if len(fams) != counts.get("font_families"):
        rep.err(f"fonts.md lists {len(fams)} families, manifest says {counts.get('font_families')}")
    else:
        rep.ok()

    # references & examples
    md_files = sorted(f for f in os.listdir(REFS) if f.endswith(".md"))
    listed = sorted(f for f in man.get("files", []) if f != "manifest.json")
    if counts.get("references") != len(md_files) or listed != md_files:
        rep.err(f"manifest references/files out of sync with references/*.md "
                f"(counts.references={counts.get('references')}, files={len(listed)}, disk={len(md_files)})")
    else:
        rep.ok()
    ex_dir = os.path.join(SKILL, "examples")
    actual_examples = sorted(
        d for d in os.listdir(ex_dir)
        if os.path.isfile(os.path.join(ex_dir, d, "build.py"))
    ) if os.path.isdir(ex_dir) else []
    if sorted(man.get("examples", [])) != actual_examples or counts.get("examples") != len(actual_examples):
        rep.err(f"manifest examples={man.get('examples')} (counts.examples={counts.get('examples')}) "
                f"but examples/ has {actual_examples} (run refresh-reference.py)")
    else:
        rep.ok()
    if not man.get("vectorcraft_version"):
        rep.err("manifest.vectorcraft_version is missing")
    else:
        rep.ok()
    for f in man.get("files", []):
        if not os.path.isfile(os.path.join(REFS, f)):
            rep.err(f"manifest lists missing file references/{f}")
    rep.ok()


def check_links(rep: Report) -> None:
    files = list(HAND_WRITTEN) + LINK_CHECK_EXTRA
    cmd_dir = os.path.join(REFS, "commands")
    if os.path.isdir(cmd_dir):
        files += [os.path.join("references", "commands", f)
                  for f in sorted(os.listdir(cmd_dir)) if f.endswith(".md")]
    for rel in files:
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
        # local images referenced as <img src="..."> / ![](...) in README galleries
        for m in re.finditer(r"<img\b[^>]*\bsrc=\"([^\"]+)\"", txt, re.I):
            target = m.group(1)
            if target.startswith(("http://", "https://", "data:")):
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(p), target))
            if os.path.exists(resolved):
                rep.ok()
            else:
                rep.err(f"{rel}: broken image {target}")


def check_ids(rep: Report, commands: set[str], tools: set[str], effects: set[str],
              tool_schemas: dict[str, set[str]]) -> None:
    """Every dotted token whose head is a real namespace / effect family / tool name must exist.

    Tokens with any other head (file names like ``vc.py``, option paths like ``options.quality``,
    data fields like ``ui.dialog``, domains like ``aurorafest.is``) are not command ids and are skipped.
    """
    known = commands | tools | effects
    heads = {c.split(".", 1)[0] for c in commands} | {e.split(".", 1)[0] for e in effects} | set(tools)
    ext = {s.lstrip(".") for s in EXT_SUFFIXES}
    id_re = re.compile(r"`([a-z][A-Za-z0-9]*(?:\.[A-Za-z0-9_]+)+)`")
    snake_re = re.compile(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`")
    # snake_case names declared as tool arguments in the generated schema are legitimate
    allowed_snake = set(ALLOW_SNAKE) | {
        arg for props in tool_schemas.values() for arg in props if "_" in arg
    }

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
        txt = read(p)  # inline spans and fenced snippets are both checked
        for m in id_re.finditer(txt):
            tok = m.group(1)
            if tok in known or not looks_like_id(tok):
                rep.ok()
            else:
                rep.err(f"{rel}: unknown id `{tok}`")
        for m in snake_re.finditer(txt):
            tok = m.group(1)
            if tok in known or tok in allowed_snake:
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


def check_json_snippets(rep: Report, tools: set[str], tool_schemas: dict[str, set[str]]) -> None:
    """Validate {"tool": name, "arguments": {...}} JSON snippets in hand-written docs."""
    for rel in HAND_WRITTEN:
        p = os.path.join(SKILL, rel)
        if not os.path.isfile(p):
            continue
        for lineno, line in enumerate(read(p).splitlines(), 1):
            stripped = line.strip()
            if not (stripped.startswith("{") and '"tool"' in stripped):
                continue
            try:
                obj = json.loads(stripped)
            except json.JSONDecodeError:
                continue
            tool = obj.get("tool")
            args = obj.get("arguments") or {}
            if tool not in tools:
                rep.err(f"{rel}:{lineno}: JSON snippet uses unknown tool {tool!r}")
                continue
            props = tool_schemas.get(tool, set())
            bad = sorted(k for k in args if k not in props)
            if bad:
                rep.err(f"{rel}:{lineno}: tool `{tool}` has no argument(s) {', '.join(bad)}")
            else:
                rep.ok()


def check_frontmatter(rep: Report) -> None:
    for rel in ("SKILL.md", "SKILL.en.md"):
        p = os.path.join(SKILL, rel)
        if not os.path.isfile(p):
            continue
        txt = read(p)
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", txt, re.S)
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
        elif len(dm.group(1)) > 1024:
            rep.err(f"{rel}: front matter description is {len(dm.group(1))} chars (max 1024)")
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
        counts = manifest["counts"]
        installed = vcmod.cli_version(cli)
        if installed != manifest.get("vectorcraft_version"):
            rep.err(f"live CLI version is {installed}, manifest says {manifest.get('vectorcraft_version')} "
                    f"(run refresh-reference.py with the matching VectorCraft build)")
        else:
            rep.ok()
        with vcmod.VectorCraft(mode=vcmod.HEADLESS) as vc:
            tools = vc.tools()
            effects = vc.effect_catalog()
            cmds = vc.call("command_list", {"brief": True})
            live_tools = {t["name"] for t in tools}
            live_effects = {e["id"] for e in effects}
            live_cmds = {c["id"] for c in cmds if isinstance(c, dict) and "id" in c} if isinstance(cmds, list) else None
            if len(live_tools) != counts["mcp_tools"]:
                rep.err(f"live tools/list has {len(live_tools)} tools, manifest says {counts['mcp_tools']} "
                        f"(run refresh-reference.py)")
            else:
                rep.ok()
            if len(live_effects) != counts["effects"]:
                rep.err(f"live effect catalogue has {len(live_effects)} effects, manifest says {counts['effects']}")
            else:
                rep.ok()
            if live_cmds is not None and len(live_cmds) != counts["commands"]:
                rep.err(f"live command catalogue has {len(live_cmds)} commands, manifest says {counts['commands']}")
            else:
                rep.ok()
            # name-level comparison against the generated pages
            _, gen_tools, gen_effects, _, _, _ = load_catalog()
            missing_t = sorted(gen_tools - live_tools)
            extra_t = sorted(live_tools - gen_tools)
            if missing_t or extra_t:
                rep.err(f"tool names differ: missing live={missing_t[:8]}, not in docs={extra_t[:8]}")
            else:
                rep.ok()
            missing_e = sorted(gen_effects - live_effects)
            extra_e = sorted(live_effects - gen_effects)
            if missing_e or extra_e:
                rep.err(f"effect ids differ: missing live={missing_e[:8]}, not in docs={extra_e[:8]}")
            else:
                rep.ok()
            if live_cmds is not None:
                gen_cmds = load_catalog()[0]
                missing_c = sorted(gen_cmds - live_cmds)
                extra_c = sorted(live_cmds - gen_cmds)
                if missing_c or extra_c:
                    rep.err(f"command ids differ: missing live={missing_c[:8]}, not in docs={extra_c[:8]}")
                else:
                    rep.ok()
            print(f"live: vectorcraft-cli {installed} reports {len(live_tools)} tools, "
                  f"{len(live_effects)} effects, {len(live_cmds) if live_cmds is not None else '?'} commands")
    except Exception as exc:
        rep.err(f"live check failed: {exc}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Validate the VectorCraft skill docs.")
    ap.add_argument("--live", action="store_true", help="also probe the installed VectorCraft (headless MCP)")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    rep = Report()
    commands, tools, effects, cmd_count, ui_commands, tool_schemas = load_catalog()
    check_required(rep)
    check_frontmatter(rep)
    check_manifest(rep, cmd_count, tools, effects, ui_commands)
    check_links(rep)
    check_ids(rep, commands, tools, effects, tool_schemas)
    check_json_snippets(rep, tools, tool_schemas)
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
