# Examples

Deterministic, headless examples built with `scripts/vc.py` against the real VectorCraft MCP server (`vectorcraft-cli mcp --headless`). No LLM, no UI automation.

Run from anywhere (Python 3.10+, VectorCraft 0.26+ installed):

```bash
python examples/aurora-poster/build.py
python examples/logo-sheet/build.py
python examples/icon-set/build.py
python examples/impact-report/build.py
```

Each script writes to `examples/<name>/out/`:

- `*.vectorcraft` — native editable document (saved with embedded preview)
- `*.png` — raster export
- `*.svg` — outlined SVG (font-independent)
- `preview.png` — quick review render

| Example | Focus |
|---|---|
| `aurora-poster` | Composition, gradient, batch stars, glow/shadow, export |
| `logo-sheet` | Black-first logo exploration, lockup, palette tokens |
| `icon-set` | 24pt grid, consistent stroke icons, contact sheet |
| `impact-report` | Native `create_graph` + command restyling, KPI layout, editorial hierarchy |

The common bootstrap lives in [`common.py`](common.py) (resolves `scripts/vc.py`, provides `FontBook`, `new_layer`, `out_dir`, `emit_result`). Examples resolve their preferred typefaces (Montserrat / Inter / Bodoni) against the fonts actually installed, so they also build on machines without those exact families; each build prints a machine-readable `RESULT_JSON:` line and returns the same dict from `build()`.
