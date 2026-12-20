# VectorCraft Skill for OpenCode

A production-grade [OpenCode](https://opencode.ai) skill + MCP integration for **[VectorCraft 0.26](https://github.com/storytold/vectorcraft)** — the open-source vector design tool. It gives an AI agent the craft knowledge, command map, and deterministic tooling to design real vector work: posters, logos, icon sets, infographics, illustrations, social assets, print-ready exports, and live edits inside the running VectorCraft app.

> Built by studying 45+ public VectorCraft/MCP/AI-design repos and folding their best ideas into one skill: a manifest-backed command/effect reference, a real stdio MCP client, runnable examples, live smoke tests, and a design craft system (not just tool descriptions).

<p align="center">
  <img src="docs/images/aurora-poster.png" alt="Aurora Nights poster built by script through VectorCraft MCP" width="32%" />
  <img src="docs/images/logo-sheet.png" alt="Logo exploration sheet built by script through VectorCraft MCP" width="32%" />
  <img src="docs/images/impact-report.png" alt="Impact report infographic built by script through VectorCraft MCP" width="32%" />
</p>

## What makes it different

- **Craft, not just commands.** The skill teaches composition, typography, colour, logo/icon/infographic craft, export hygiene, and an anti-slop self-critique loop — so the agent makes design decisions, not only API calls.
- **Manifest-backed, not guessed.** `references/` is generated from the installed VectorCraft 0.26 build: 1,719 commands, 34 MCP tools, 134 live effects, 8 prompts, 4 resources. `validate-docs.py` verifies the docs against the real tool.
- **Deterministic & testable.** `scripts/vc.py` is a tiny dependency-free Python MCP client (JSON-RPC over stdio) with timeouts, automatic retry of transient `engine is busy` refusals and thread-safe request handling. Examples are real scripts that build designs headlessly — no LLM in the loop, reproducible output. Offline unit tests drive a fake MCP server, so the client and launcher are tested without a VectorCraft install.
- **Live-app aware.** Same MCP can drive a private headless session or attach to the designer's open VectorCraft window (with VectorCraft AI Integration consent), with clear read-only vs mutating rules.
- **Safe by default.** Confirm-before-mutate, live-window file confinement to agent folders, preflight before print/PDF, honest limits (no arbitrary mesh-node edits, no claims without verification). The MCP launcher prints a stderr notice when it starts in live-window mode; set `VECTORCRAFT_MCP_MODE=headless` for a private session (unknown values are rejected, never silently treated as live).

## What's inside

| Path | Purpose |
|---|---|
| `SKILL.md` / `SKILL.en.md` | The agent protocol (RU canonical + EN translation): routing, creative loop, tool map, gotchas. |
| `references/design-craft.md` | Visual craft: brief, composition, type, colour, brand/logo/icon/infographic rules, critique. |
| `references/workflows.md` | End-to-end recipes (poster, logo sheet, icon set, infographic, vectorize-and-restyle, print handoff, ...). |
| `references/cookbook.md` | Copy-paste recipes for common MCP tasks. |
| `references/mcp-tools.md` | The 34 MCP tools with arguments. |
| `references/commands/` | 1,719 `command_run` commands grouped by namespace. |
| `references/effects.md` | 134 live effect ids + parameter schemas. |
| `references/traps.md` | Real gotchas (units, text styles, opacity scale, graph data, export warnings). |
| `scripts/vc.py` | Dependency-free VectorCraft MCP client for scripts/tests. |
| `scripts/mcp-connect.py` | OpenCode MCP stdio launcher (auto-finds VectorCraft, headless fallback). |
| `scripts/validate-docs.py` | Offline/`--live` doc-vs-manifest validator. |
| `scripts/refresh-reference.py` | Regenerates the reference manifest from a running VectorCraft MCP. |
| `examples/` | Runnable, deterministic design examples (see gallery). |
| `tests/` | `unittest` smoke/docs/example tests (no pytest required). |

## Requirements

- **VectorCraft 0.26+** (the MCP server is `vectorcraft-cli mcp`; on Windows typically `C:\Program Files\VectorCraft\vectorcraft-cli.exe`).
- **Python 3.10+** (stdlib only — no pip dependencies).
- **OpenCode** for the skill/MCP registration (the scripts/examples also run standalone).

## Install (OpenCode)

1. Copy or clone this folder to your OpenCode skills directory:

```bash
# Windows (PowerShell)
git clone https://github.com/ildargiv/vectorcraft-skill "$env:USERPROFILE\.config\opencode\skills\vectorcraft"

# macOS / Linux
git clone https://github.com/ildargiv/vectorcraft-skill ~/.config/opencode/skills/vectorcraft
```

2. Register the MCP server in your `opencode.jsonc` (add the `vectorcraft` entry; keep your other MCP entries as-is):

```jsonc
{
  "mcp": {
    "vectorcraft": {
      "type": "local",
      "command": [
        "python",
        "C:/Users/<YOU>/.config/opencode/skills/vectorcraft/scripts/mcp-connect.py"
      ],
      "enabled": true
    }
  }
}
```

> macOS/Linux: use the POSIX path to `mcp-connect.py`. The launcher auto-finds `vectorcraft-cli` (`VECTORCRAFT_CLI` overrides). On Windows, set `PYTHONUTF8=1` if you see Cyrillic/Unicode mangling.

3. (Optional, for live-window control) In VectorCraft: **Preferences → AI Integrations** → enable *Let AI agents use this window* / *Allow Agent Control*. Keep the file you want edited open. By default the launcher runs plain `vectorcraft-cli mcp`: it attaches to the live window when available (printing a stderr notice) and otherwise runs a private headless session. For a guaranteed private session that never touches the open window, set `VECTORCRAFT_MCP_MODE=headless` (invalid values exit with code 2). `VECTORCRAFT_MCP_ARGS` accepts extra CLI flags; quoted paths with spaces work on Windows too.

## Quick start (scripted, no LLM)

Build the aurora poster example headlessly — this verifies your whole toolchain:

```bash
python examples/aurora-poster/build.py
# -> examples/aurora-poster/out/aurora-poster.{vectorcraft,png,svg} + preview.png
```

The same pattern works for any script using `scripts/vc.py` (`style=` and `name=` on `vc.text()` are convenience arguments applied via `text.setStyle` / `object.setProps`, so they work even though the raw `add_text` tool does not accept them):

```python
from vc import VectorCraft

with VectorCraft() as vc:                          # private headless session
    vc.run("file.new", {"width": 1080, "height": 1350, "units": "Pixels"})
    vc.shape("rectangle", x=0, y=0, width=1080, height=1350, fill="#0b1030", stroke="none", name="Sky")
    title = vc.text("AURORA", 68, 410, font="Montserrat", style="Black", size=196, color="#f7f3ea")
    vc.effect("stylize.dropShadow", ids=[title["id"]], params={"x": 0, "y": 12, "blur": 24, "opacity": 45})
    vc.run("document.preflight", {"output": "screen"})
    vc.preview("preview.png")
    vc.save("poster.vectorcraft", preview=True)
    vc.export("poster.png", scale=1)
    vc.export("poster.svg", outline_text=True)
```

## Examples

All examples are deterministic, headless, and write to `examples/<name>/out/`. They resolve their preferred typefaces (Montserrat / Inter / Bodoni) against the fonts actually installed via `FontBook` in `examples/common.py`, falling back to common system families with the nearest available weight, so preflight passes on machines without those exact fonts.

| Example | What it demonstrates | Preview |
|---|---|---|
| [`aurora-poster`](examples/aurora-poster/build.py) | Full poster composition: gradient sky, star batch, ribbon paths, bold type, drop shadow, preflight + native/PNG/SVG export. | <img src="docs/images/aurora-poster.png" width="220" /> |
| [`logo-sheet`](examples/logo-sheet/build.py) | Brand exploration workflow: 3 black-on-white concepts, a selected colour lockup, palette tokens, rationale labels. | <img src="docs/images/logo-sheet.png" width="320" /> |
| [`icon-set`](examples/icon-set/build.py) | 24pt-grid line-icon system: consistent stroke/caps, 8 icons, labelled contact sheet, export-ready SVG. | <img src="docs/images/icon-set.png" width="320" /> |
| [`impact-report`](examples/impact-report/build.py) | Editorial infographic: KPI tiles, a **native `create_graph`** restyled via commands, shape-built breakdown bars, print-safe palette. | <img src="docs/images/impact-report.png" width="220" /> |

Run any example:

```bash
python examples/logo-sheet/build.py
python examples/icon-set/build.py
python examples/impact-report/build.py
```

## How an agent uses it

1. **Load the skill** (`vectorcraft`) — it routes the task (new design / edit / data-viz / export / live app).
2. **Read only the relevant reference** (`design-craft`, a workflow, a command group, `traps`).
3. **Discover, don't guess**: `command_list` / `apply_effect {}` / `prompts/list` / `resources/read`.
4. **Work in named layers**, verify with `render_preview` + `doc_inspect` after every meaningful batch.
5. **Preflight, then export** (`document.preflight` → `export` / `file.save`). Confirm before mutating a live document.

The skill deliberately separates *design intent* (brief, hierarchy, palette, type) from *execution* (the right VectorCraft command), which is what keeps the output from looking "AI-made".

## Tests

```bash
# stdlib runner (no pytest needed)
python tests/run_tests.py

# or
python -m unittest discover -s tests -v
```

| Test | What it checks |
|---|---|
| `tests/test_vc_unit.py` | Offline (fake MCP server): busy-retry, timeouts, thread-safety, `style=`/`name=` convenience, error surfaces, export format inference, launcher arg parsing/validation. |
| `tests/test_readme_snippet.py` | Executes the README Python quick-start snippet against the fake server; checks all JSON tool snippets use valid arguments. |
| `tests/test_smoke.py` | Launcher resolves `vectorcraft-cli`; headless MCP round-trip (tools, draw, text, render, preflight, export, save). |
| `tests/test_docs.py` | `validate-docs.py` passes offline; `--live` runs when the installed CLI matches the manifest version, otherwise skips with a clear message. |
| `tests/test_examples.py` | Every example builds end-to-end, reports clean preflight via its `RESULT_JSON` summary, and produces non-trivial `.vectorcraft` / `.png` / `.svg`. |

`python tests/run_tests.py -k <substring>` filters tests by id (file, class or method name). CI runs ruff, the offline validator and the test suite on Ubuntu + Windows with Python 3.10/3.12 (`.github/workflows/ci.yml`).

> The smoke/example/docs-live tests require VectorCraft 0.26+ installed; they skip cleanly when `vectorcraft-cli` is absent. On Windows, run with `PYTHONUTF8=1` for clean Unicode output.

## Maintenance (when VectorCraft updates)

```bash
# Refresh the generated manifest/reference from the installed VectorCraft
python scripts/refresh-reference.py

# Verify docs still match the real tool surface
python scripts/validate-docs.py --live
```

## Design principles

- **Real craft > generic decoration.** Grid, hierarchy, contrast, spacing, and one clear idea per piece.
- **Verify, don't hallucinate.** The reference is generated from the live tool; examples are executed; preflight is mandatory.
- **Respect the designer's document.** Confirm before mutating, never overwrite the source, confine live file access to agent folders.
- **Honest about limits.** Mesh-node-level edits, proprietary `.ai` authoring fidelity, and host-font availability are called out explicitly.

## License

[MIT](LICENSE). VectorCraft itself is a separate project by [ArtCraft](https://github.com/storytold/vectorcraft) (GPL-3.0).
