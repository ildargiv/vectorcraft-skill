# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Fixed

- **README / `vc.py` quick start:** `vc.text(..., style=..., name=...)` now works as
  documented. `style` is applied with `text.setStyle` and `name` with
  `object.setProps` after `add_text` (the raw tool accepts neither argument).
  Added `tests/test_readme_snippet.py`, which executes the README snippet against a
  fake MCP server.
- **`references/cookbook.md`:** removed the invalid `"style": "Bold"` argument from
  the `add_text` on-path example and pointed to `text.setStyle`.
- **Examples are portable across font sets:** new `FontBook` in `examples/common.py`
  resolves Montserrat / Inter / Bodoni against installed fonts (`text.fontList`),
  falls back to common system families and picks the nearest available weight.
  Examples no longer fail preflight on machines without Montserrat.
- **`examples/logo-sheet/build.py`:** fixed the corrupted caption character
  (`?` → `—`) and regenerated `docs/images/logo-sheet.png`.
- **`vc.py` transport:** added per-request timeout (`timeout=120`), automatic retry
  with exponential backoff for transient `engine is busy` refusals (JSON-RPC errors
  and `isError` results), a re-entrant lock making one session safe to share between
  threads, and proper `stdout`/`stderr` UTF-8 reconfiguration on Windows.
- **`vc.py` formats:** added `png8` to the extension → format map; export/CLI edge
  cases covered by unit tests.
- **`mcp-connect.py`:** fixed Windows `VECTORCRAFT_MCP_ARGS` parsing (quotes are now
  stripped and backslashes preserved), rejected unknown `VECTORCRAFT_MCP_MODE` /
  `VECTORCRAFT_MCP_WHEN_CLOSED` values instead of silently falling back to live,
  added a stderr notice when starting in live-window mode, and reused the shared
  `find_cli()` from `vc.py` (the duplicated copy had already drifted).
- **Manifest / references:** `references/manifest.json` now lists all four examples
  (`examples` list and `counts.examples`) and `refresh-reference.py` emits one entry
  per example folder with a `build.py`; removed stale `plugin-api.md` mention.
  `references/fonts.md` is now explicitly marked as a machine-specific snapshot.
- **`validate-docs.py`:** checks every manifest count (including `ui_commands`,
  `font_families`, `formats_readable`, `mcp_prompts`, `mcp_resources`, `references`,
  `examples`, files on disk), checks the live CLI version against
  `manifest.vectorcraft_version`, verifies local `<img src>` assets, and validates
  JSON tool snippets' arguments against the generated schemas.
- **Tests:** `test_examples.py` reads the machine-readable `RESULT_JSON` summary
  instead of scraping stdout; `test_docs.py` skips `--live` with a clear message on
  CLI version mismatch; `run_tests.py -k` filters by test id (file/class/method).
  Added offline `tests/fake_mcp_server.py` + `tests/test_vc_unit.py`.

### Added

- `pyproject.toml` with ruff configuration.
- GitHub Actions CI (`.github/workflows/ci.yml`): ruff, offline doc validation and the
  test suite on Ubuntu + Windows, Python 3.10/3.12.
- `CONTRIBUTING.md`, `CHANGELOG.md`.

### Changed

- README: documented `style=`/`name=` convenience, `FontBook` fallback, launcher
  mode defaults, new tests and CI.
