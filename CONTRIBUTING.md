# Contributing

Thanks for improving the VectorCraft skill. Everything here is stdlib-only Python
3.10+ plus Markdown; no build step is required.

## Local checks

```bash
# Offline doc/reference validation (no VectorCraft needed)
python scripts/validate-docs.py

# Offline unit tests + README snippet (fake MCP server, no VectorCraft needed)
python tests/run_tests.py -k vc_unit
python tests/run_tests.py -k readme

# Full suite (live smoke/example/docs-live tests skip if vectorcraft-cli is absent
# or if its version differs from references/manifest.json)
python tests/run_tests.py

# Lint (same config as CI)
ruff check scripts tests examples
```

With VectorCraft 0.26+ installed, also run the live checks:

```bash
python scripts/validate-docs.py --live
```

## Changing generated references

`references/mcp-tools.md`, `commands-index.md`, `commands/*.md`, `effects.md`,
`formats.md`, `fonts.md` and `manifest.json` are generated from a running
VectorCraft build. Do not edit them by hand:

```bash
python scripts/refresh-reference.py            # regenerates from the installed CLI
python scripts/refresh-reference.py --no-network
python scripts/validate-docs.py
```

Hand-written references (`design-craft.md`, `workflows.md`, `cookbook.md`,
`traps.md`, `competitors.md`, `live-app.md`, `scripting.md`), `SKILL*.md`,
`README.md` and `examples/` are edited manually. Keep tool arguments in examples
consistent with `references/mcp-tools.md` — the validator checks
`{"tool": ..., "arguments": {...}}` snippets, and `tests/test_readme_snippet.py`
executes the README quick start.

## Examples

Examples run headless and resolve fonts through `FontBook` (`examples/common.py`).
Each `build.py` returns the dict printed as `RESULT_JSON:` by `emit_result()`; tests
assert on that instead of scraping human-readable stdout. Regenerate previews in
`docs/images/` when an example's visuals change.

## Pull requests

- Keep changes focused; update `CHANGELOG.md` under `[Unreleased]`.
- Make sure `ruff check scripts tests examples`, `python scripts/validate-docs.py`
  and `python tests/run_tests.py` pass locally.
- Do not commit `examples/*/out/` (ignored by `.gitignore`).
