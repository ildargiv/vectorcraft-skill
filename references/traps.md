# Traps & gotchas (verified on VectorCraft 0.26.0)

Every item here was hit or confirmed while building and testing this skill. Read before debugging.

## 1 · MCP tools vs engine commands

- **MCP-only tools are not command ids.** `draw_shape`, `draw_path`, `add_text`, `set_paint`, `apply_effect`,
  `export`, `save_file`, `open_file`, `render_preview`, `pathfinder`, `transform`, `create_graph`, `text_wrap`,
  `doc_inspect`, `command_list`, `command_run`, `command_batch`, `undo`, `redo` exist **only as MCP tools**.
  Passing them to `command_run` fails with `unknown command '<name>'`.
  - `apply_effect` tool ⇄ engine command **`effect.apply`** (params `{effect, params, ids}`). `effect.list`
    is the engine command for listing effects — but the fastest catalogue is `apply_effect {}` (no effect).
  - `pathfinder` tool ⇄ engine commands `object.pathfinder.*` / live effects `pathfinder.*` (on groups).
  - `draw_shape` ⇄ engine `shape.rectangle|ellipse|polygon|star|line` + `paint.setFill` / `paint.setStroke`
    (in a batch, painting without ids hits the new object because it is selected).
  - `add_text` ⇄ engine `text.create` / `text.createInPath`.
- **Engine command ids outside `command_batch` steps**: in the CLI `run` subcommand, step ids must be engine
  commands (or `export`). `"command": "draw_shape"` is rejected there; use `shape.rectangle` etc.
- **Effect ids are not command ids.** `stylize.dropShadow` is an effect (`apply_effect`/`effect.apply`), not
  something to pass to `command_run` as `id`.
- When unsure whether something is MCP-only or an engine command: `command_list {filter:"<word>", brief:true}`.

## 2 · Painting defaults

- `draw_shape` / `draw_path` **inherit white fill + 1 pt black stroke** if you omit `fill` or `stroke`.
  Always pass both. Lines default to no fill + visible stroke.
- `set_paint` (tool) paints `ids` **and** changes the default paint for new art. If `objects: 0` comes back with
  a `note`, only the default changed (the ids were wrong or nothing was painted).
- In the engine, `rotation` in `draw_shape` is **clockwise**, while the MCP `transform {rotate}` tool is
  **counter-clockwise**. `transform {origin:[x,y]}` defaults to the selection centre.

## 3 · Units, opacity and coordinates

- Coordinates are **document points** (1 pt = 1/72 in), y down, origin = top-left of the **first artboard**.
  Artboard 2 at x=1140 means its content lives around x = 1140…1640 — not 0…. Gradients use the same
  **document-space** coordinates: a gradient on an object at (1200, 0) must be positioned there too.
- **Opacity has two scales**:
  - Tools (`draw_shape`, `draw_path`, gradient stop opacity 0–1): object `opacity` is **0–100 %**; gradient
    stop `opacity` is **0–1**.
  - `doc_inspect`/`document.node` reports `opacity` as a **0–1 fraction** and `opacityPct` as 0–100. Pass
    `opacityPct` to `object.setProps {opacity}`; never feed `doc_inspect.opacity` back directly.
- `file.new` default document is 612×792 pt US Letter. Always specify width/height for design work.
- `export {scale}` for raster formats: pixels = points × scale (scale 1 = 72 ppi; a 1080×1350 pt doc exports
  1080×1350 px at `scale:1`). Without `scale`/`options.ppi`, the document's raster-effects resolution is used.

## 4 · Gradients

- `paint.setFill {gradient:{kind, stops}}` needs **either** `start` + `end` **or** `angle`. Stop colour
  opacities are 0–1 (e.g. `"opacity": 0.85`), not 0–100.
- Gradient `start`/`end` are absolute document coordinates. When you later `transform` an object (move/scale),
  the gradient vector stays in document space unless the command transforms paint; re-aim with
  `paint.setGradientGeom` or `paint.editGradient` after big moves.
- Valid kinds: `linear, radial, conic` (also `angle`/`conical`), `diamond`, `freeform`, `contour`.
- A "dead grey" gradient usually comes from interpolating complementary or opposite hues in classic sRGB.
  Switch `method` to `perceptual`/`hue-clockwise`, or share a hue between the dark and light stops.

## 5 · Typography

- `add_text` does **not** take `style`; new text is created in the family's Regular (or closest) style. Restyle
  with `text.setStyle {ids, style, tracking, leading, …}` or use engine `text.create {…, style}` which accepts
  style directly.
- Style strings must exist for the family. Query `text.fontList {family:"Montserrat"}` → `SemiBold`,
  `ExtraBold`, `Black`, …; wrong style names error out. The family list is machine-specific (167 families here).
- `add_text` x,y for point text is the **first baseline**, not the top-left. Bounds in returns/history include
  ascender/descender; measure with `doc_inspect` bounds when aligning boxes precisely.
- Area type: pass **both** `width` and `height`. Returned `overflow:true` means the text does not fit and the
  clipped lines are **not drawn** in previews/exports. Fix with `fit:"autoHeight"` / `"shrinkText"`, a larger
  frame, or smaller size; `document.preflight` also reports `text / overflow` findings.
- `type.createOutlines` converts text to paths (destructive). Do it on a duplicate if the user may still want
  editable copy; for exports prefer `export {outlineText:true}` on SVG.
- Text over gradient/busy art needs a scrim or shadow — do not assume the contrast is enough; check the render.

## 6 · `command_batch`

- Max **256 steps**; results are capped at 8 MiB; `stop_on_error` defaults to `true` (set `false` to continue).
- `"$N.path"` references only work as the **entire string value** of a param (e.g. `{"ids": ["$1.id"]}` or
  `{"id": "$last.id"}`? — safest form is `"$N.id"` inside an array or `"$N.path"` as documented). `$$` escapes
  a literal `$`.
- `atomic:true` = one undo step **in the active document** named by `label` (else after the first edit).
- Steps can use `draw_shape`/`draw_path` (MCP tool arguments). Engine commands inside a batch without ids act
  on the current selection — the object just created stays selected, which is convenient, but pass ids when
  touching anything older.

## 7 · Headless vs live window

- **UI-only tools error in headless**: `ui_inspect`/`inspect_ui`, `ui_screenshot`/`screenshot {window:true}`,
  `type_text`, `answer_dialog`, `open_panel`, and pointer/keyboard menu commands (`ui:true` ids such as
  `view.fitArtboard`, `file.newDialog`, `window.*`).
- Live window mode requires the person to turn on **Edit › Preferences › AI Integrations → "Let AI agents use
  this window" + "Allow Agent Control"**. These preferences are refused when changed from an agent/control
  request — never try to flip them from MCP; ask the person or point them to the UI.
- In the live window, agent file access is confined to the **agent folders** (`agent_folders {}`, default
  `Documents/ArtCraft/Agents/VectorCraft`); `open_file`/`save_file`/`export` outside them are refused. In
  headless sessions launched with `--headless` alone there is no confinement; with
  `--automation-read-root` / `--automation-write-root` everything outside the roots is refused.
- `--connect host:port` is **deprecated** in 0.26 (and needed a manually launched app with `--control` +
  token file). Do not configure it; use plain `mcp` or `--headless`.
- If plain `mcp` starts with agents enabled but the app closed, it may **launch VectorCraft and wait**
  (`--when-closed launch` default). Set `VECTORCRAFT_MCP_WHEN_CLOSED=headless` or `error` to change, or
  `VECTORCRAFT_MCP_MODE=headless` on the launcher to always stay private.
- Headless sessions are **in-memory**: if the MCP server process restarts, the document is gone. Save
  checkpoints (`save_file`) after blockout and after the refined pass; reopen with `open_file`.

## 8 · Selection & ids

- Engine commands (`paint.setFill`, `object.setProps`, `object.group`, `object.align`, `stroke.set`, …) act on
  the **selection** unless given `ids`. In headless scripts you have no visible UI to confirm the selection:
  pass `ids` to object commands (verified working: `object.align {ids, …}`, `object.group {ids}`,
  `paint.setFill {ids}`, `object.setProps {ids}`, `object.clippingMask.make {ids}`), or set it deliberately
  with `select.add {ids}` / `select.none {}` / `select.all {}`.
- `export {selection:true}` exports the current selection cropped to its bounds — call `select.add` first and
  deselect afterwards to avoid surprising later exports.
- Object ids in a batch's `created` list and tool returns are stable for the session; do not hardcode ids
  across sessions or after reopening a file — find objects with `document.find {name|kind|text}` or
  `doc_inspect {depth:0}` first.
- `doc_inspect` on a big document is huge: use `depth:0` for the layer skeleton, `kind:"Type"` for one kind,
  `ids:[…]` for specific nodes, `limit/offset` to page. Unknown ids are an error (not ignored).

## 9 · Effects

- Effects are **live appearance items** — applying one appends to the stack, it does not replace the previous
  one. `effect.setParams`/`effect.remove` need the appearance `item` index (get it from `effect.list`).
  Use `object.expand` to bake vector effects (roughen, offset path, warp) into geometry.
- Raster effects (`blur.*`, `stylize.dropShadow`, `outerGlow`, `texture.*`, most `artistic.*`, `sketch.*`,
  `rasterize`) render at the document's raster-effects PPI. For print set `rasterEffectsPpi: 300` at
  `file.new` (or change via `document.rasterEffectsSettings`); `document.preflight` checks resolution.
- `stylize.roundCorners` is vector + live; `stylize.dropShadow` takes `opacity` 0–100 and `color` hex, plus
  `shade:"color"|"darkness"`; `blur.gaussian` takes `radius` in pt.
- A live `pathfinder.*` effect combines the members of a **group**; the MCP `pathfinder` tool combines loose
  objects destructively. Use the tool for one-shot shapes, the effect when the user may still edit inputs.

## 10 · Exports & files

- `save_file` with only a filename and no folder (or no `path`) in the live app may open a dialog
  (`pending`) — always pass an absolute `path` inside the agent folders in live mode. In headless the path can
  be anywhere the user can write (unless automation roots are set).
- `export {format:"pdf"}` defaults to **all artboards** (one page each); raster formats default to artboard 0.
  `range:"1-3, 5"` is 1-based; `artboard:i` is 0-based.
- SVG text is live text unless `outlineText:true`; PDF has its own `options.advanced.outlineText`. A logo SVG
  that must look identical on a machine without the font needs `outlineText:true`.
- `.vectorcraft` saved with `preview:true` embeds a PNG preview (nice for file browsers); `compress:true`
  gzips the file (smaller, no longer plain text).
- Exports carry `warnings` (e.g. `"1 text object doesn't fit its frame…"`). Treat non-empty warnings as errors
  to fix, not noise.

## 11 · Tooling on Windows

- PowerShell `>` / `Out-File` on native exes writes **UTF-16**; a plain `json.load` fails. Capture with Python
  `subprocess.run(..., capture_output=True)` and decode UTF-16/UTF-8 by BOM (see `refresh-reference.py`), or
  pipe through `cmd /c`.
- Set `$env:PYTHONUTF8='1'` before Python when printing/reading non-ASCII; the Windows console code page
  (cp1251/cp866) otherwise garbles Cyrillic/arrows in terminal output even though files are valid UTF-8.
- Python's `json.dump(..., ensure_ascii=True)` is fine for protocol messages; this whole skill avoids
  non-ASCII in protocol traffic for robustness, using `\uXXXX` escapes where needed.
- This skill's `scripts/mcp-connect.py` passes the parent's stdio straight to `vectorcraft-cli mcp` (no pipes).
  Never print to **stdout** from anything on the MCP path — logs go to stderr.

## 12 · Environment facts from the reference machine

- VectorCraft 0.26.0 at `C:\Program Files\VectorCraft\` (`vectorcraft.exe`, `vectorcraft-cli.exe`).
- 1 719 commands / 84 namespaces, 34 MCP tools, 134 live effects, 167 font families, 36 readable / 24 writable
  formats (see [manifest.json](manifest.json) for the current generated counts).
- VectorCraft settings live in `%APPDATA%\VectorCraft\` (`agent-connection.json` appears there only while AI
  Integrations are enabled in the open app).
- Default agent folder on Windows: `Documents\ArtCraft\Agents\VectorCraft`.
