---
name: vectorcraft
description: Professional vector design in VectorCraft 0.26 through MCP - posters, logos and brand identity, icon sets, illustrations, infographics, patterns, typography, gradients and live effects, raster tracing, recolouring, export to SVG/PDF/PNG/AI/EPS and live control of the desktop window. Use when you need to draw, lay out, restyle, refine or export vector design in VectorCraft, or for any open-ended creative brief ("make something beautiful") without an existing layout.
---

# VectorCraft — a vector design studio through MCP

**VectorCraft 0.26.0** is a professional vector editor (Illustrator-class) whose engine ships as
`vectorcraft-cli`. The MCP server `vectorcraft-cli mcp` exposes **34 tools** plus the whole engine command
library (**1 719 commands in 84 namespaces**, 134 live effects, 36 readable / 24 writable formats, 167 local
font families) — enough for posters, brand identities, icon sets, illustrations, infographics, packaging and
patterns, delivered as SVG, PDF, PNG, AI, EPS and native `.vectorcraft`.

> Русская (каноническая, более подробная) версия: [SKILL.md](SKILL.md).

**Core principle:** art direction first, then *fewer things done better*; end every meaningful stage by
**looking at the result** (`render_preview`), critiquing it and fixing the weakest part. Commands are the
hands; taste and process live in [references/design-craft.md](references/design-craft.md) and
[references/workflows.md](references/workflows.md).

---

## 1. Quick start

```
1. Discover:   command_list {filter:"file.new", brief:true}
2. Create:     command_run {id:"file.new", params:{width:1080,height:1350,units:"Pixels",colorMode:"rgb",name:"Poster"}}
3. Draw:       draw_shape / draw_path / add_text / command_batch
4. Look:       render_preview {max_side:900}     ← inspect the returned PNG with your own eyes
5. Check/ship: doc_inspect, document.preflight, save_file {path}, export {path, format}
```

Verified first cycle (0.26):

```
command_run {id:"file.new", params:{width:800, height:600, units:"Pixels", name:"First"}}
draw_shape  {shape:"rectangle", x:0, y:0, width:800, height:600, stroke:"none", name:"Field",
             fill:{gradient:{kind:"linear", start:[0,0], end:[0,600],
                   stops:[{offset:0, color:"#0E1726"}, {offset:1, color:"#1E2A52"}]}}}
draw_shape  {shape:"ellipse", x:470, y:140, width:220, height:220, fill:"#FFD166", stroke:"none", name:"Sun"}
add_text    {text:"VECTORCRAFT", x:56, y:470, font:"Montserrat", size:84, color:"#F7F3EA"}   → {id:4}
command_run {id:"text.setStyle", params:{ids:[4], style:"Black", tracking:-20}}
render_preview {max_side:800}          → look at the PNG, fix what is weak
export {path:"out/first.png", format:"png", scale:1}
export {path:"out/first.svg", format:"svg", outlineText:true}
save_file {path:"out/first.vectorcraft", preview:true}
```

**Rules that prevent 90 % of mistakes**

- **Always pass both `fill` and `stroke`** to `draw_shape`/`draw_path`: omitted paint inherits white fill +
  1 pt black stroke. For clean fills use `stroke:"none"`.
- **Coordinates are points (pt), y down, (0,0) = top-left of the first artboard.** New documents default to
  612×792 pt. Gradients use the same document-space coordinates.
- **Pass `ids` explicitly** to object commands (`object.setProps`, `paint.setFill`, `object.group`,
  `object.align`, `apply_effect {ids}`): without them they act on the current selection.
- **Call `render_preview` after every meaningful stage** and actually look at the image. No look, no design.
- **`draw_shape`, `draw_path`, `add_text`, `set_paint`, `apply_effect` are MCP tools, not command ids.** Their
  engine equivalents are `shape.*`, `text.create`, `effect.apply`, etc.

---

## 2. Mental model

| Concept | Essence |
|---|---|
| **Document** | One active document per session; multiple artboards share one document space (`doc_inspect.artboards` → `{index,name,x,y,width,height}`). |
| **Session** | A headless document lives in MCP-server memory. Save checkpoints (`save_file`); restore with `open_file`. |
| **Layers** | `layer.new`, `layer.setCurrent`, `layer.setProps`, `layer.move`. New art lands on the current layer. Name layers by stage: `bg → shapes → atmosphere → subject → type → accents`. |
| **Objects** | Each has `id`, `name`, geometry and appearance (fill, stroke, opacity, live effects). Edit in place with `object.setProps`, `transform`, `set_paint`, `apply_effect`. |
| **Commands** | Every menu/panel action is an engine command `namespace.command` (1 719 total; 554 are `ui:true` and need the open window). |
| **Live effects** | Non-destructive appearance items (shadow, blur, warp, 3D, grain…), editable via `effect.list/setParams/remove`, baked with `object.expand`. |
| **Text** | Point type (x,y = baseline), area type (`width` + `height`, `fit`), type on path (`path` + `mode:"onPath"`). Restyle with `text.setStyle`/`text.setFormat`. |
| **Paint** | Hex `#rrggbb`, RGB 0..1, CMYK, gray, Lab, global/spot swatches, 6 gradient kinds, patterns. Object `opacity` in tools is 0–100 %; `doc_inspect` reports `opacity` 0–1 plus `opacityPct` 0–100. |

**Two server modes** (details: [references/live-app.md](references/live-app.md)):

- **Open window** (default when the person enabled *Preferences › AI Integrations › Let AI agents use this
  window* + *Allow Agent Control*): every call drives their live app; all 34 tools including UI-only ones;
  agent file access is confined to the **agent folders** (`agent_folders {}`).
- **Headless** (AI Integrations off, `--headless`, or automation roots set): private in-process engine with a
  CPU renderer, no window, no UI-only tools. Full engine; files unrestricted (or confined to
  `--automation-read-root` / `--automation-write-root`).

The skill launcher `scripts/mcp-connect.py` runs plain `mcp` by default (auto-selects window or headless).
Force headless with `VECTORCRAFT_MCP_MODE=headless`; closed-app policy: `VECTORCRAFT_MCP_WHEN_CLOSED=launch|headless|error`.
The deprecated `--connect host:port` is not used.

---

## 3. MCP tools (34)

| Group | Tools | Purpose |
|---|---|---|
| **Commands** | `command_list` (`list_commands`), `command_run` (`run_command`), `command_batch`, `invoke_menu` | Search and run any of 1 719 commands; atomic batches up to 256 steps; invoke menu items by id. |
| **Drawing** | `draw_shape`, `draw_path`, `add_text`, `set_paint`, `transform`, `apply_effect`, `pathfinder`, `create_graph`, `text_wrap` | Live shapes, paths (points/Bézier/SVG `d`), text, paint, transforms (rotate CCW degrees), live effects, destructive booleans, graphs, wrapped text. |
| **Inspect & look** | `doc_inspect` (`inspect_document`), `render_preview`, `screenshot`, `ui_inspect`, `ui_screenshot` | Layer tree/bounds/history; artboard PNG preview without changing the document; window capture. |
| **Files** | `open_file`, `save_file`, `export`, `agent_folders` | Open/save/export (24 writable formats); agent folders in live mode. |
| **UI (live window)** | `select_tool`, `pointer_gesture`, `press_key`, `type_text`, `answer_dialog`, `open_panel` | Mouse/keyboard-level control: tools, gestures, keys, dialogs, panels. |
| **History** | `undo`, `redo` | Undo/redo the last step. |

Full argument schemas: [references/mcp-tools.md](references/mcp-tools.md). `command_batch` steps are
`{id, params}` where `id` is an engine command **or** `draw_shape`/`draw_path`; `atomic:true` + `label` make
one undo step; `"$N.path"` / `"$last.path"` reference earlier results; stops on first error by default.

**Namespaces you will use most** (full index: [references/commands-index.md](references/commands-index.md)):

| Area | Commands |
|---|---|
| Document | `file.new`, `document.setup` (bleed/units), `document.formats`, `document.preflight`, `document.find`, `document.node`, `document.export`, `document.save`, `document.info`, `document.exportForScreens` |
| Artboards / layers | `artboard.new/setProps/duplicate/delete/fitToArt`, `layer.new/setCurrent/setProps/move/duplicate` |
| Objects | `object.setProps`, `object.group/ungroup`, `object.align`, `object.distribute`, `object.distributeSpacing`, `object.arrange.*`, `object.clippingMask.make/release`, `object.compoundPath.make`, `object.compoundShape.make`, `object.expand`, `object.pattern.make` |
| Paint | `paint.setFill`, `paint.setStroke`, `paint.editGradient`, `paint.setGradientGeom`, `stroke.set` (`startArrow`/`endArrow`), `swatch.new/edit/list` |
| Text | `text.create`, `text.createInPath`, `text.setStyle`, `text.setFormat`, `text.fontList`, `text.spelling.check`, `text.missingFonts`, `type.createOutlines`, `document.fontCoverage` |
| Effects | `effect.list/apply/setParams/remove/duplicate/move/expandAppearance`; catalogue via `apply_effect {}` |
| Trace / recolour | `imageTrace.make/makeAndExpand/presets`, `color.used`, `recolor.apply/colors/pickTheme/reduce`, `file.place` |
| Graphs | `graph.create`, `graph.setData`, `graph.setType`, `graph.design` |
| Selection | `select.add {ids}`, `select.none`, `select.all`, `select.color`, `select.same.*` |
| UI | `view.fitArtboard/zoomIn/zoomOut/outline/preview`, `window.*` |

---

## 4. The Studio protocol

Full craft reference: [references/design-craft.md](references/design-craft.md).

**0 · Brief & manifesto.** Write 4–6 sentences: subject and promise (what it is, for whom, what to feel in
3 seconds), conceptual hook (one idea/metaphor), visual system (palette hex, type pair, shape language,
texture, grid), a concrete north star, and deliberate restraint. Literal briefs → straight to craft.
Open creative briefs → **6 quick candidates** on one document (one artboard each) → render → pick **3** →
develop → commit to **1 hero**. Ask the user only what truly cannot be inferred (brand colours, mandatory
copy, exact dimensions, language, format); decide everything else as the designer and state assumptions.

**1 · Plan.** Format/artboards (size table: [references/cookbook.md](references/cookbook.md) §1), margins
(6–8 % of the short side for posters/social), palette (≤ 3 main + accent), fonts (verify with
`text.fontList {}` and `text.fontList {family}`), layer stack, design tokens.

**2 · Blockout.** Background/gradient → big shapes/silhouettes → tonal depth planes → focal object. Only 3–5
colours, no fine detail. Thumbnail preview (`max_side:200`) must already read.

**3 · Detail.** Atmosphere (glows, blurred ribbons, stars/dust, shadows), typography by role (eyebrow →
headline → deck → meta), accent graphics, one texture. Many small objects → one `command_batch`
(`atomic:true, label`). Name objects via `name`, group with intent.

**4 · Look & critique (mandatory loop).** Render `max_side:900` + thumbnail, score 1–5:
**hierarchy ★**, **brief fit ★**, composition, contrast, colour, typography, craft, originality, restraint.
Fix the **lowest-scoring criterion first**, one focused change per round, re-render. The last pass is
**subtractive**. For logos run the separate test loop (black-first, 16 px, one-colour, reversed, squint,
mirror, shelf; ≥ 2 rounds) and **stop at the checkpoint** for the user's pick.

**5 · Refine.** Optical nudges (`transform {dx,dy}`), `object.align`, `object.distributeSpacing`, tracking,
layer/name cleanup, remove the weakest element.

**6 · Check (gates).** `doc_inspect {ids}` (text inside margins, `overflow`), `document.preflight
{output:"screen"|"pdf"|"print", minPpi}` (fonts, links, resolution, text overflow), `text.spelling.check {}`,
`document.fontCoverage`, empty `warnings` in `export`. Contrast checked by eye on the render.

**7 · Deliver.** `save_file` `.vectorcraft` (`preview:true`) + export set (PNG 1×/2×, SVG `outlineText:true`
for logos, PDF per artboard, JPEG `options.quality`) + a short report: idea, file paths, fonts/colours.

---

## 5. Design craft essentials

Detailed rules, palettes and 17 style recipes: [references/design-craft.md](references/design-craft.md).

- **Composition** — one focal point (~60 % attention), secondary (~30 %), tertiary (~10 %). One alignment
  spine; margins and negative space are elements; asymmetric balance needs a counterweight; depth layers
  (back → middle → subject → atmosphere → type); extreme scale contrast; 8-pt grid then optical corrections.
- **Colour** — values first (squint test); 60-30-10; dark scenes use a deep hue, never `#000000`; gradients:
  3–5 nearby stops for atmosphere, transparent-end stops for light ribbons, radial alpha for glows; one
  accent used sparingly; text contrast ≥ 4.5:1 (large ≥ 3:1); ready palettes in design-craft §3.
- **Typography** — roles: eyebrow (caps, tracking +150…+300) → headline (huge, tracking −10…−40) → deck
  (+40…+120) → body (0, leading 1.35–1.5) → meta (+60…+200). Two families max + mono. Avoid the default look.
  `add_text` creates Regular — set weight/tracking with `text.setStyle`. Outline display type for logo SVGs.
- **Logos** — brief → category clichés to avoid + word map → 8–12 one-liners → 3 concepts black on white →
  tests & optical corrections (≥ 2 rounds) → checkpoint/recommendation → kit (colour, lockups, favicon,
  guidelines). **Icons** — 24×24 grid, 2 pt padding, one stroke or fill style, shared radius, 16 px test.
- **Data/diagrams** — one insight per chart, fewer chart-ink, direct labels, one accent; `create_graph`.

---

## 6. Workflows (full playbooks: [references/workflows.md](references/workflows.md))

| # | Scenario | Flow highlights |
|---|---|---|
| W1 | Poster / key visual | Manifesto → gradient field → atmosphere → depth planes → display type → look/critique → gates → PNG/SVG/PDF. Reference build: `examples/aurora-poster/build.py`. |
| W2 | Logo & mark | Clichés/word map → 3 black-first concepts → tests/optical fixes → checkpoint → kit. |
| W3 | Icon set | Style → 24 grid → 3 templates → batch → contact sheet → SVG/PNG sprite. |
| W4 | Social / campaign | 1:1, 4:5, 9:16, 16:9, 1200×630 artboards from one visual, adapted not stretched, export per artboard. |
| W5 | Print | CMYK, 300 PPI, `document.setup {bleed}`, margins, `document.preflight {output:"print"}`, PDF/trim marks. |
| W6 | Trace & style | `open_file`/`file.place` → `imageTrace.makeAndExpand` → clean/recolour → compose. |
| W7 | Infographics & diagrams | Grid → `create_graph` → annotations/icons → accent → look → export. |
| W8 | Recolour / retheme | `open_file` → `color.used`, `swatch.list` → new swatches/`recolor.apply` → save as `-v2`. |
| W9 | Illustration with photos | Tonal silhouettes → volume gradients → one texture → `file.place` + clipping mask + colour grade. |
| W10 | Patterns & generative pieces | Tile → `object.pattern.make`; mandalas via `transform {rotate, copy:true}`; halftone/duotone/3D. |
| W11 | Editing existing art | `open_file` → `document.find`/`document.node` → surgical edits keeping ids → summary of changes. |
| W12 | Live session | `agent_folders`, `ui_inspect`, previews/`ui_screenshot`, `invoke_menu`, `answer_dialog`, save in agent folder. |

---

## 7. Operation cheat sheet (verified snippets: [references/cookbook.md](references/cookbook.md))

| Need | How |
|---|---|
| New document | `command_run file.new {width, height, units, colorMode, rasterEffectsPpi, bleed?, name?}`; later `document.setup {bleed}` |
| Shapes | `draw_shape`: `rectangle` (`x,y,width,height,radius`), `ellipse`, `polygon` (`cx,cy,radius,sides`), `star` (`cx,cy,radius1,radius2,points`), `line` (`x1,y1,x2,y2`) |
| Curves & silhouettes | `draw_path {d:"M…C…Z"}` or `points:[{x,y,in?,out?}]` with fill/stroke |
| Gradients | `fill:{gradient:{kind:"linear"|"radial"|"conic"|"diamond"|"freeform"|"contour", start,end | angle, stops:[{offset,color,opacity?}], method?, spread?, repeats?}}` |
| Type | `add_text {text,x,y,font,size,color,justify?,width?,height?,fit?,path?,mode?,pathEffect?}` → `text.setStyle {ids, style?, tracking?, leading?, fill?, font?, size?, features?}` |
| Live effects | `apply_effect {ids, effect:"blur.gaussian", params:{radius:24}}`; catalogue via `apply_effect {}` |
| Batches | `command_batch {steps:[{id,params}], atomic:true, label}` with `"$N.path"` references |
| Layers/groups/swatches | `layer.new {name, top}` → `layer.setCurrent {id}`; `object.group {ids}`; `swatch.new {name, color}` → `fill:{swatch:"…"}` |
| Align / transform | `object.align {ids, horizontal, vertical?, to:"selection"|"artboard"}`, `object.distributeSpacing`; `transform {ids, dx, dy, rotate(CCW°), scale(%), origin, copy}` |
| Booleans / masks / patterns | `pathfinder {ids, operation}`; live `pathfinder.add/subtract/…` on a group; `object.clippingMask.make {ids}`; `object.pattern.make {name, tileType, width, height}` |
| Graphs / tracing | `create_graph {x,y,width,height,type,csv|series/categories/rows}` (`column, stackedColumn, bar, stackedBar, line, area, scatter, pie, radar`); `imageTrace.makeAndExpand {id, preset}` |
| Inspect / preview | `doc_inspect {depth:0|kind|ids}`, `document.find`, `document.node`, `color.used`; `render_preview {max_side, artboard}` |
| Save / export | `save_file {path, preview:true}`; `export {path, format?, scale?, artboard?, range?, selection?, outlineText?, options?}` |

**Export matrix** (all formats/options: [references/formats.md](references/formats.md)): native
`.vectorcraft` via `save_file`; PNG `scale:1|2`; JPEG/WebP `options:{quality}`; SVG/`outlineText:true` for
font-independent logos; PDF/AI one page per artboard (default all artboards; `artboard` is 0-based, `range`
1-based); `selection:true` after `select.add`; no `path` → `dataBase64`; print → `colorMode:"cmyk"`,
`rasterEffectsPpi:300`, `document.setup {bleed:8.5}`, `document.preflight {output:"print", minPpi:300}`.

---

## 8. Typography in practice

1. **Discover fonts**: `command_run text.fontList {}` → installed families (machine-specific); `text.fontList {family:"Montserrat"}` → `styles` + variable `axes`. Never invent a style string.
2. **Create text**: `add_text` with `font`, `size`, `color`, `justify`; for area text pass `width` and `height` (both!), `fit:"autoHeight"|"shrinkText"`, `fitMinPercent`.
3. **Style it**: `text.setStyle {ids, style, tracking (1/1000 em), leading (pt | "auto"), fill, stroke, features:["liga","salt=2"]}`. For range edits — `text.setRangeStyle`, `text.editRange`.
4. **Check overflow**: `add_text` returning `overflow:true` means lines are clipped and will not export. Enlarge the frame, enable `fit` or reduce the size. `document.preflight` also reports `text/overflow` with ids.
5. **Type on a path**: draw the path first → `add_text {text, path:id, mode:"onPath", pathEffect?:"rainbow"|"skew"|"3dRibbon"|"stairStep"|"gravity"}`.
6. **Text wrap**: area text below the object + `text_wrap {ids:[object], offset:12}` (release with `release:true`).
7. **Outlines**: `type.createOutlines {ids}` (irreversible; for SVG export prefer `outlineText:true`).
8. **Check**: `text.spelling.check {}` → unknown words; `document.fontCoverage {characters}` → glyph coverage; `text.missingFonts`/`text.replaceFont` for foreign files.

Reference sizes for a 1080 pt wide canvas: headline 150–220 pt (tracking −20…−40), deck 32–40 (+100…+140), eyebrow 22–26 SemiBold/Bold (all caps, +250…+300), meta 24–28 (+120…+200), body 24–30 (leading 1.4). For print body ≥ 14 pt. Reliable pairings: Montserrat Black/Futura Md BT/Bodoni Bd BT/Impact/Clarendon Blk BT (display) + Inter/Calibri/Georgia/Franklin Gothic Medium (text) + Cascadia Code/JetBrains Mono (technical/labels). When a preferred family is missing, resolve against `text.fontList` and fall back to an installed family (see `examples/common.py` → `FontBook`).

---

## 9. Colour, gradients, effects

- **Colours**: hex `#rrggbb` (alpha forms `#rrggbbaa`/`#rgba` are rejected), `[r,g,b]` 0..1, `{c,m,y,k}`, `{gray}`, Lab. `paint.setFill {color}` / `set_paint {ids, fill, stroke, strokeWidth}`.
- **Swatches are the basis of retheming**: `swatch.new {name, color}` or `{name, swatch:"Base", tint:40}`; fill `{swatch:"name"}`; `swatch.edit {name, color}` updates every linked object. `color.used {limit}` lists colours actually in use.
- **Gradients**: `start`/`end` are in document coordinates (not object-local!); `angle` is an alternative for simple fills; stop opacity 0..1; `kind`: `linear|radial|conic|diamond|freeform|contour`; `method`: `classic|perceptual|hue-clockwise|hue-counterclockwise`; `spread`: `pad|repeat|reflect`. After moving an object far, re-aim the gradient with `paint.setGradientGeom {start,end}` or `paint.editGradient`.
- **Live effects** (134; full catalogue with parameters and defaults — [references/effects.md](references/effects.md)): `blur.gaussian {radius}`, `stylize.dropShadow {x,y,blur,opacity,color}`, `stylize.outerGlow/innerGlow {blur,opacity,color}`, `stylize.feather {radius}`, `stylize.roundCorners {radius}` (vector!), `distort.roughen {size,detail}`, `distort.twist`, `distort.zigZag`, `warp.wave/flag/arc/bulge/… {bend}`, `path.offsetPath {offset,joins}`, `texture.grain {intensity,contrast,grainType}`, `artistic.*` (watercolor, filmGrain, posterEdges…), `sketch.*`, `brushStrokes.*`, `addon.color.halftone {frequency,angle,color}`, `addon.color.duotone`, `threeD.extrude/revolve/inflate`, `adjust.hueSaturation/brightnessContrast/curves/levels`, `svg.filter`, `pathfinder.add/subtract/intersect/exclude/…` (non-destructive booleans on a group).
- **Raster effects** (blurs, shadows, textures, artistic) render at `rasterEffectsPpi`: set 300 for print at `file.new`; `document.preflight` checks the resolution.
- **Opacity**: object `opacity` is 0–100 in tools; `doc_inspect.opacity` is a 0–1 fraction → use `opacityPct`. Blend modes: `object.setProps {ids, blend:"Multiply"}`.

---

## 10. Export, formats, print

Full format matrix and options — [references/formats.md](references/formats.md). In short:

| Task | Call |
|---|---|
| Native file | `save_file {path:"….vectorcraft", preview:true}` (compression — `compress:true`) |
| PNG 1× / 2× | `export {path:"….png", format:"png", scale:1|2}`; transparency via `options` (see `formats.md → png`) |
| JPEG / WebP | `export {path:"….jpg", scale:1, options:{quality:88}}` |
| SVG for logos/web | `export {path:"….svg", outlineText:true}` (text to curves, font-independent) |
| PDF (all artboards) | `export {path:"….pdf", format:"pdf", range:"1-3"}`; live text or `options:{advanced:{outlineText:true}}` |
| AI / EPS / template | `export` with `format:"ai"|"eps"|"template"` (`.ai` is PDF-compatible) |
| Selection only | `select.add {ids}` first, then `export {selection:true, scale:2}` |
| No path | `export` without `path` returns `dataBase64` (plus `bytes`, `format`) |
| Screen set | `document.exportForScreens {folder?, artboards?/range?, …}` — name/scale presets |
| Print | `colorMode:"cmyk"`, `rasterEffectsPpi:300`, `document.setup {bleed:8.5}`, `document.preflight {output:"print", minPpi:300}`, optionally `object.createTrimMarks` |

- `export` for PDF/AI writes **all artboards** by default (one page per artboard); raster formats write only artboard 0 unless `artboard`/`range` is given. `artboard` is 0-based, `range` is 1-based (`"1-3, 5"`).
- The export response contains `warnings` — an empty list is required for delivery.
- In the live window, save/export paths are confined to the folders from `agent_folders {}`.

---

## 11. Quality gates before delivery

| Gate | Tool | Look for |
|---|---|---|
| Look | `render_preview {max_side:900}` + `max_side:200` | Hierarchy, balance, contrast, collisions, thumbnail legibility |
| Precision | `doc_inspect {ids}` | Bounds inside margins, `overflow`, `opacityPct`, `history` (atomic batches) |
| Structure | `doc_inspect {depth:0}`, `document.find`, `document.node` | Layers/names, stray or hidden objects, locating nodes |
| Preflight | `document.preflight {output, minPpi}` | `checks`: fonts, links, resolution, text; `findings` with ids → fix and re-run |
| Text | `text.spelling.check {}`, `document.fontCoverage`, `text.missingFonts` | Typos, missing glyphs/fonts |
| Export | `export` → `warnings` | Must be empty; otherwise fix |

If you did not look at the returned image, the stage is not verified.

---

## 12. Live window, headless & safety

- **Live window**: the person enables *Edit › Preferences › AI Integrations → Let AI agents use this window* +
  *Allow Agent Control*. The app publishes `agent-connection.json` in `%APPDATA%\VectorCraft\` (Windows);
  plain `vectorcraft-cli mcp` finds it — no ports or tokens in client config. Agent files stay in the agent
  folders (`agent_folders {}`, default `Documents\ArtCraft\Agents\VectorCraft`).
- **UI tools** (live only): `ui_inspect`, `ui_screenshot`, `invoke_menu` (including `ui:true` commands like
  `view.fitArtboard`, `window.*`), `open_panel`, `select_tool`, `pointer_gesture`, `press_key`, `type_text`,
  `answer_dialog`. In headless they return a window-required error.
- **Headless**: private session, full engine, no UI tools; confine files with `--automation-read-root` /
  `--automation-write-root` (via `VECTORCRAFT_MCP_ARGS`).
- **AI Integration preferences cannot be changed by an agent** — never try; ask the person or point to the menu.
- **Etiquette**: batch edits atomically with clear `label`s (the person watches the Undo history), save
  checkpoints before risky changes, report where files were saved.
- Start the app: `powershell -ExecutionPolicy Bypass -File scripts\start-vectorcraft-app.ps1 [-File doc] [-WaitAgent 30]`.

---

## 13. Scripting & maintenance

- `scripts/vc.py` — dependency-free Python client to the same MCP server (headless by default):
  `VectorCraft()` with `call/run/batch/shape/path/text/effect/inspect/preview/save/export`; per-request
  timeout, retry of transient `engine is busy` refusals, thread-safe request handling. `vc.text(..., style=...,
  name=...)` is convenience applied via `text.setStyle` / `object.setProps`. CLI:
  `python scripts\vc.py tools|run|call|preview`.
- `examples/aurora-poster/build.py` — verified reference build (1080×1350: gradient sky, 52 stars in one
  atomic batch, three blurred aurora ribbons, halo + moon, three mountain planes, typography,
  `.vectorcraft` + PNG + SVG). Run: `python examples\aurora-poster\build.py`. Three more examples:
  `examples/logo-sheet`, `examples/icon-set`, `examples/impact-report`; `examples/common.py` provides
  `FontBook` (resolves Montserrat / Inter / Bodoni against `text.fontList`, falls back to installed families
  with the nearest weight) and `emit_result` (prints `RESULT_JSON:` for tests).
- `tests/` — `unittest` suite: offline unit tests for the client/launcher against a fake MCP server
  (`tests/fake_mcp_server.py`), README snippet execution, smoke/docs/example tests (the latter skip unless
  VectorCraft 0.26+ is installed). Run: `python tests\run_tests.py [-k pattern]`.
- `scripts/refresh-reference.py` — regenerate `references/` from the installed engine (commands, MCP tools,
  effects, formats, fonts, manifest).
- `scripts/validate-docs.py [--live]` — documentation gate: required files, manifest consistency, every
  referenced command/tool/effect id exists, links, front matter; `--live` compares with the running engine.
- `scripts/mcp-connect.py` — MCP launcher for `opencode.jsonc`; `scripts/start-vectorcraft-app.ps1` — app launcher.
  Details/troubleshooting: [references/scripting.md](references/scripting.md).
- Direct CLI batch without MCP: `vectorcraft-cli run --commands steps.json --export out.png --export out.svg`
  (engine command ids only: `shape.rectangle`, `text.create`, `paint.setFill`, …).

---

## 14. Top traps (full list: [references/traps.md](references/traps.md))

1. Omitted `stroke`/`fill` → white fill + 1 pt black outline. Always pass both.
2. MCP tools are not command ids: `command_run {id:"apply_effect"}` fails → `effect.apply`; `draw_shape` is
   invalid in CLI `run` steps → `shape.*`.
3. Opacity scales: tools 0–100, gradient stops 0–1, `doc_inspect.opacity` 0–1 → feed back `opacityPct`.
4. Gradients live in document coordinates; after moving objects re-aim with `paint.setGradientGeom`.
5. `add_text` creates Regular style; weight/tracking via `text.setStyle`; query `text.fontList {family}` first.
6. `overflow:true` on area/path text = clipped lines are not drawn; fix frame/`fit`/size; preflight reports it.
7. UI-only tools error in headless — normal; enable the live window or use engine equivalents.
8. Live window confines agent files to `agent_folders {}`; automation roots confine headless sessions.
9. Headless documents live in memory — `save_file` checkpoints, `open_file` to restore.
10. Engine commands without `ids` act on the selection — pass `ids` or manage `select.add`/`select.none`.
11. Raster effects render at `rasterEffectsPpi` — 300 for print, or preflight flags low resolution.
12. PowerShell `>` writes UTF-16 and the console garbles non-ASCII — use `$env:PYTHONUTF8='1'` and capture via Python.

---

## 15. Competitor research & why this skill is best-in-class

45+ GitHub repositories analysed (Anthropic `canvas-design`, `logo-design-skill`, `huashu-design`, `oil-ui`,
`ui-ux-pro-max-skill`, `design-extract`, `mcp-for-blender`, `Figma-Context-MCP`, `penpot-mcp`, `drawio-mcp`,
`op-studio`, `svgdiagram`, `iso-topology`, `excalidraw-mcp`, `photoshop-mcp`, `illustrator-mcp-server`, …),
with the full "idea → source → what was borrowed" table, in [references/competitors.md](references/competitors.md).

**Result:** a full professional engine (1 719 commands, 24 export formats, CMYK/preflight, 134 live effects,
167 fonts on the reference machine) + 34 MCP tools with aliases and a live window + craft written specifically
for VectorCraft verbs + a mandatory visual verification loop + recipes verified on 0.26 + reproducibility
(`vc.py`, reference regeneration, docs validator, offline tests).

---

## 16. Reference map

| File | Content |
|---|---|
| [references/design-craft.md](references/design-craft.md) | Manifesto, composition, colour & palettes, typography, style directions, logos/icons, critique rubric, tokens |
| [references/workflows.md](references/workflows.md) | 12 end-to-end playbooks W1–W12 with Look/Critique/Check/Deliver phases |
| [references/cookbook.md](references/cookbook.md) | Verified snippets: canvases, gradients, effects, batches, layers, swatches, booleans, graphs, exports, scripts, UI |
| [references/traps.md](references/traps.md) | Every 0.26 pitfall with explanation and workaround |
| [references/live-app.md](references/live-app.md) | Live window, AI Integrations, agent folders, UI tools, safety |
| [references/scripting.md](references/scripting.md) | `vc.py`, CLI `run/convert/info`, raw JSON-RPC, skill maintenance, troubleshooting |
| [references/competitors.md](references/competitors.md) | GitHub competitor study, pros/cons, borrowings table |
| [references/mcp-tools.md](references/mcp-tools.md) | **Generated:** 34 MCP tools with argument tables, prompts and resources |
| [references/commands-index.md](references/commands-index.md) + `commands/<ns>.md` | **Generated:** all 1 719 commands across 84 namespaces |
| [references/effects.md](references/effects.md) | **Generated:** 134 live effects with parameters and defaults |
| [references/formats.md](references/formats.md) | **Generated:** 36 readable / 24 writable formats and every export option |
| [references/fonts.md](references/fonts.md) | **Generated:** 167 installed font families |
| [references/manifest.json](references/manifest.json) | Engine version, generation time, counts, files, namespaces |
| [examples/aurora-poster/build.py](examples/aurora-poster/build.py) | Reference example (runs without an LLM) |

---

## 17. Final delivery checklist

- [ ] Manifesto/idea exists; chosen style is executed consistently.
- [ ] Final artboards rendered and inspected (full size + 200 px thumbnail) after the last change.
- [ ] Hierarchy, margins, alignment, spacing checked; no text collisions or clipping.
- [ ] Fonts: installed family + valid style, consistent roles, tracking/leading, spelling checked.
- [ ] Colour: ≤ 3 main + accent, sufficient text contrast, clean gradients.
- [ ] Craft: consistent radii/strokes/spacing, meaningful layer/object names.
- [ ] `document.preflight` clean; `export` returns no `warnings`.
- [ ] `.vectorcraft` saved + export set (PNG 1×/2×, SVG outlined for logos, PDF for print).
- [ ] User told what was made, where the files are, which fonts/colours were used, what could be improved next.
