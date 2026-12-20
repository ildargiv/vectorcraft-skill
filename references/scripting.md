# Scripting & automation — making VectorCraft design reproducible

Three layers, from simplest to most control:

1. **MCP tools** — what the AI agent uses interactively (see [mcp-tools.md](mcp-tools.md)).
2. **`scripts/vc.py`** — a ~330-line, dependency-free Python client that speaks the same MCP protocol over
   stdio. Use it to run the agent's recipes deterministically (examples, regeneration, CI, batch art).
3. **`vectorcraft-cli` directly** — `run` for JSON batch jobs, `convert`, `info`, `commands`, `thumbnail`,
   `bench`, `perf`, `mcp`.

## 1 · `vc.py` quick reference

```python
import sys
sys.path.insert(0, r"C:\Users\User\.config\opencode\skills\vectorcraft\scripts")
from vc import VectorCraft, VectorCraftError, find_cli, LIVE, HEADLESS
```

`VectorCraft(mode=HEADLESS, cli=None, extra_args=None)` — starts `vectorcraft-cli mcp [--headless]`.
Use `mode=LIVE` to attach to the open window (plain `mcp`). Use as a context manager (`with VectorCraft() as vc:`).

| Member | Purpose |
|---|---|
| `vc.call(tool, arguments=None)` | Call any MCP tool; returns parsed JSON (dict/list/str/None). Images returned by the tool are in `vc.images` (`[{mimeType, data: bytes}]`); raw text in `vc.last_text`. Raises `VectorCraftError` on tool error / JSON-RPC error. |
| `vc.run(command, params=None)` | `command_run` by engine command id. |
| `vc.batch(steps, atomic=True, label=None, stop_on_error=True, raise_on_fail=True)` | `command_batch` with `{id, params}` steps (may include `draw_shape` / `draw_path`). |
| `vc.tools()` | `tools/list` (name, description, inputSchema). |
| `vc.rpc(method, params=None)` | Raw JSON-RPC (e.g. `prompts/list`, `resources/list`). |
| `vc.shape(shape, **kw)` | `draw_shape` — `rectangle`, `ellipse`, `polygon`, `star`, `line`. |
| `vc.path(**kw)` | `draw_path` — `d="…"` or `points=[…]`, `fill`, `stroke`, `strokeWidth`, `name`, `opacity`, `effects`. |
| `vc.text(text, x, y, **kw)` | `add_text` — point or area type (`width`, `height`, `fit`), `font`, `size`, `color`, `justify`. |
| `vc.effect(effect, ids=None, params=None, **extra)` | `apply_effect`; `vc.effect_catalog()` lists all 134 effects. |
| `vc.inspect(**kw)` | `doc_inspect` (`depth`, `ids`, `kind`, `limit`, `offset`, `childLimit`). |
| `vc.render(max_side=None, artboard=None)` → `bytes` | `render_preview` PNG bytes (no file written). |
| `vc.preview(path=None, max_side=None, artboard=None)` → `bytes` | Same, optionally saving the PNG. |
| `vc.save(path, **kw)` | `save_file` (native `.vectorcraft`; `preview:True`, `compress:True`, …). |
| `vc.export(path, format=None, *, scale=None, artboard=None, outline_text=False, selection=False, range=None, options=None)` | `export`; format inferred from extension. |
| `vc.close()` | Ends the session (also on `with` exit). |

**CLI mode** (handy for poking):

```powershell
$env:PYTHONUTF8='1'
python scripts\vc.py tools
python scripts\vc.py run text.fontList '{\"family\":\"Montserrat\"}'
python scripts\vc.py call doc_inspect '{\"depth\":0}'
python scripts\vc.py preview out.png 900
# add --live to any command to use the plain (window-attaching) mode
```

## 2 · A complete build script (pattern used by the example)

```python
import os, sys, math, random
sys.path.insert(0, r"C:\Users\User\.config\opencode\skills\vectorcraft\scripts")
from vc import VectorCraft

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)

with VectorCraft() as vc:
    W, H = 1080, 1350
    vc.run("file.new", {"width": W, "height": H, "units": "Pixels", "colorMode": "rgb",
                        "name": "Aurora Nights", "rasterEffectsPpi": 150})

    # 1) background — always pass fill AND stroke (omitted paint inherits white fill + 1pt black stroke)
    vc.shape("rectangle", x=0, y=0, width=W, height=H, name="Sky", stroke="none",
             fill={"gradient": {"kind": "linear", "start": [0, 0], "end": [0, H], "stops": [
                 {"offset": 0, "color": "#050817"}, {"offset": 0.45, "color": "#101A4A"},
                 {"offset": 0.78, "color": "#2B1B55"}, {"offset": 1, "color": "#3A1D4E"}]}})

    # 2) many small objects — one atomic batch
    random.seed(7)
    stars = []
    for _ in range(52):
        x, y, r = random.uniform(40, W-40), random.uniform(40, 760), random.choice([1.5, 2, 2.5, 3.2, 4])
        stars.append({"id": "draw_shape", "params": {"shape": "ellipse", "x": round(x-r, 1), "y": round(y-r, 1),
                      "width": 2*r, "height": 2*r, "fill": "#ffffff", "stroke": "none",
                      "opacity": round(random.uniform(35, 95))}})
    print("stars:", vc.batch(stars, atomic=True, label="Stars")["completed"])

    # 3) live effect after creation (ids explicit)
    ribbon = vc.path(d="M -100 360 C 200 290 420 430 620 380 S 980 300 1180 380 L 1180 520 C 900 450 700 560 460 500 S 100 470 -100 500 Z",
                     fill={"gradient": {"kind": "linear", "start": [0, 280], "end": [0, 760], "stops": [
                         {"offset": 0, "color": "#3CF2C8", "opacity": 0.0},
                         {"offset": 0.35, "color": "#3CF2C8", "opacity": 0.85},
                         {"offset": 1, "color": "#3CF2C8", "opacity": 0.0}]}},
                     stroke="none", opacity=55, name="aurora-1")
    vc.effect("blur.gaussian", ids=[ribbon["id"]], params={"radius": 34})

    # 4) typography: add_text then text.setStyle for weight/tracking
    title = vc.text("AURORA", 60, 430, font="Montserrat", size=196, color="#F7F3EA")
    vc.run("text.setStyle", {"ids": [title["id"]], "style": "Black", "tracking": -30})

    # 5) look & check before exporting
    vc.preview(os.path.join(OUT, "aurora-poster.png"), max_side=900)   # or vc.export(... scale=1) for full size
    print("preflight:", [(c["kind"], c["status"]) for c in vc.run("document.preflight", {"output": "screen"})["checks"]])

    # 6) deliver
    vc.save(os.path.join(OUT, "aurora-poster.vectorcraft"), preview=True)
    print(vc.export(os.path.join(OUT, "aurora-poster.png"), scale=1))
    print(vc.export(os.path.join(OUT, "aurora-poster.svg"), outline_text=True))
```

Run it: `python examples\aurora-poster\build.py` (headless; does not touch an open VectorCraft window).

## 3 · `vectorcraft-cli` direct commands

```text
vectorcraft-cli --version
vectorcraft-cli commands                     # JSON command catalogue (stdout)
vectorcraft-cli run --commands steps.json --export out.png --export out.svg [--scale 2] [--ppi 300]
vectorcraft-cli run --in poster.svg --cmd view.fitArtboard --export poster.pdf
vectorcraft-cli run --cmd file.new --cmd shape.ellipse --params "{...}" ...
vectorcraft-cli convert IN OUT [--scale N | --ppi N | --width N | --height N] [--outline-text] [--artboard I | --range R] [--background transparent|white|#rrggbb] [--decimals N] ...
vectorcraft-cli info FILE
vectorcraft-cli thumbnail FILE OUT.png
vectorcraft-cli mcp [--headless] [--when-closed launch|headless|error] [--automation-read-root DIR]... [--automation-write-root DIR]... [--safe-mode]
vectorcraft-cli bench | perf
```

- `run` accepts `--commands FILE|-` as JSON Lines or a JSON array of `{"command": ID, "params": {…}}`; engine
  command ids only (MCP-only tools like `draw_shape` are **not** valid there — use `shape.rectangle` etc.).
- Global flags: `--safe-mode` (no plug-ins loaded), `--allow-plugin-grants`.

## 4 · Raw JSON-RPC (any language)

The MCP server is **newline-delimited JSON-RPC 2.0 on stdio**; stdout carries only protocol messages, logs go
to stderr. Handshake: `initialize` → send `notifications/initialized` → `tools/list` / `tools/call`.

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"my-script","version":"1.0"}}}
{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"command_run","arguments":{"id":"file.new","params":{"width":400,"height":300}}}}
```

A tool result looks like `{"jsonrpc":"2.0","id":2,"result":{"content":[{"type":"text","text":"{...json...}"}]}}`;
image tools add `{"type":"image","mimeType":"image/png","data":"<base64>"}`; failures set `"isError": true`.

MCP also exposes **resources** (`vectorcraft://document`, `/document/json`, `/commands`, `/command-reference`,
templates `vectorcraft://command/{id}`, `/effect/{id}`, `/swatch/{name}`, `/object/{id}`) and **prompts**
(`poster`, `icon-set`, `recolor`, `trace-and-style`, `export-set`, `check-spelling`, `variables-bind`,
`path-tools`) — see [mcp-tools.md](mcp-tools.md).

## 5 · Maintaining this skill

| Script | What it does |
|---|---|
| `scripts/refresh-reference.py` | Regenerates `references/mcp-tools.md`, `commands-index.md`, `commands/<ns>.md`, `effects.md`, `formats.md`, `fonts.md`, `manifest.json` from the installed engine (`commands`, `tools/list`, `apply_effect {}`, `document.formats`, `text.fontList`) and checks the latest GitHub release. Run after every VectorCraft update. `--no-network` skips the release check. |
| `scripts/validate-docs.py` | Offline quality gate: required files, manifest ↔ generated pages consistency, every backticked command/tool/effect id in hand-written docs and examples exists, relative links resolve, front matter present. `--live` additionally opens a headless session and compares live counts (tools, effects, commands) with the manifest. |
| `scripts/mcp-connect.py` | The MCP launcher configured in `opencode.jsonc`. `--print` shows the resolved CLI command; env: `VECTORCRAFT_CLI`, `VECTORCRAFT_MCP_MODE`, `VECTORCRAFT_MCP_WHEN_CLOSED`, `VECTORCRAFT_MCP_ARGS`, `VECTORCRAFT_MCP_DEBUG=1`. |
| `scripts/start-vectorcraft-app.ps1` | Starts `vectorcraft.exe` (optional `-File`) and reports whether `agent-connection.json` exists. Never changes preferences. |
| `scripts/vc.py` | Scripting client described above. |

Typical maintenance loop after a VectorCraft update:

```powershell
$env:PYTHONUTF8='1'
python "$env:USERPROFILE\.config\opencode\skills\vectorcraft\scripts\refresh-reference.py"
python "$env:USERPROFILE\.config\opencode\skills\vectorcraft\scripts\validate-docs.py" --live
python "$env:USERPROFILE\.config\opencode\skills\vectorcraft\examples\aurora-poster\build.py"
```

## 6 · Troubleshooting

| Symptom | Fix |
|---|---|
| `vectorcraft-cli not found` | Install VectorCraft 0.26+ or set `VECTORCRAFT_CLI` to the full path of `vectorcraft-cli.exe`. |
| `vectorcraft launcher: …` error in MCP logs | Run `python scripts\mcp-connect.py --print` to see the exact CLI command; set `VECTORCRAFT_MCP_DEBUG=1` for a log in `%TEMP%\opencode\vectorcraft-mcp.log`. |
| Tool call errors with `window-required` / UI-only message | The session is headless: enable Preferences › AI Integrations (see [live-app.md](live-app.md)) or use engine equivalents. |
| `save_file` outside agent folders is refused in live mode | Use `agent_folders {}` paths, or run with `VECTORCRAFT_MCP_MODE=headless`. |
| Plain `mcp` hangs at startup | The CLI may be launching VectorCraft and waiting; set `VECTORCRAFT_MCP_WHEN_CLOSED=headless` or `error`. |
| Session state disappeared | A headless document lives in memory: save (`save_file`) checkpoints and reopen with `open_file`. |
| Garbled Cyrillic/arrows in terminal output | `$env:PYTHONUTF8='1'`; files are UTF-8 regardless. Do not use PowerShell `>` on native exes (UTF-16). |
