# Workflows — end-to-end playbooks for VectorCraft

Each playbook is a loop: **Plan → Build → Look → Critique → Refine → Check → Deliver**. The "Build" steps
use the MCP tools directly (`draw_shape`, `draw_path`, `add_text`, `apply_effect`, `command_run`,
`command_batch`); copy exact call shapes from [cookbook.md](cookbook.md). Common phases:

| Phase | What you do | Tools |
|---|---|---|
| **Look** | Render and *actually inspect* the returned PNG. Never skip. | `render_preview {max_side}`, `screenshot {window:true}` (live) |
| **Critique** | Score with the rubric in [design-craft.md](design-craft.md) §10; name the weakest criterion. | your eyes |
| **Refine** | One focused change per round; prefer subtract/align/resize over adding. | `transform`, `object.setProps`, `paint.setFill`, `text.setStyle` |
| **Check** | Overflow, spelling, preflight, contrast, bounds inside margins, font existence. | `doc_inspect`, `document.preflight`, `text.spelling.check`, `document.find` |
| **Deliver** | Native file + export set + short summary of fonts/colours/files. | `save_file`, `export` |

**Checkpointing:** a headless session is volatile. After the blockout and after the refined version,
`save_file {path:"…/work.vectorcraft"}` (or a project folder). If the session dies, `open_file` restores it.

---

## W1 · Poster / key visual (hero workflow)

*Verified end-to-end by `examples/aurora-poster/build.py` (1080×1350, festival poster).*

1. **Art direction** — write the manifesto (concept, palette, type, north star, restraint). Example:
   "A premium festival poster where the aurora is both light and sound: mint→violet→magenta ribbons drifting
   over layered mountain silhouettes under a moon. Montserrat Black headline, cream on deep navy, one mint accent."
2. **Document** — `file.new {width:1080, height:1350, units:"Pixels", colorMode:"rgb", rasterEffectsPpi:150, name}`.
   Decide the layer stack: `bg → atmosphere → scenery → subject → type → accents`; create layers up-front or
   as you go (`layer.new {name, top}` then `layer.setCurrent {id}`).
3. **Background** — full-bleed rectangle with a multi-stop linear gradient (dark hue → lighter hue toward the
   light source). Never pure black.
4. **Atmosphere** — batch of small low-opacity dots (stars) via `command_batch` (atomic, labelled);
   2–4 wide ribbon paths with gradient fills whose ends fade to opacity 0, plus `apply_effect blur.gaussian`
   for softness; a radial-gradient halo behind the focal disc.
5. **Scenery / blockout** — 3 depth layers of silhouettes (far lighter + hazy, mid, near darkest), built as
   closed `draw_path` polygons. Keep tonal steps visible between layers.
6. **Focal + type** — one big display headline (150–220 pt, tracking −20…−40), eyebrow caps with wide
   tracking, a short deck, bottom meta (date · place · URL) grouped on the left spine, one accent rule/line.
   Keep the focal object from colliding with the headline (the classic mistake: moon right behind the letters).
7. **Look** — `render_preview {max_side: 900}` and also a `max_side: 200` thumbnail. Critique: hierarchy
   (headline vs art), overlaps, contrast of small text, balance top/bottom, negative space. Fix lowest criterion.
8. **Check** — `document.preflight {output:"screen"}` (or `"pdf"` with `minPpi:300` for print),
   `text.spelling.check {}`; confirm the text bounds sit inside the margins.
9. **Deliver** — `save_file` `.vectorcraft`, `export` PNG (`scale:1` → 1080×1350; `scale:2` for 2160×2700
   retina), `export` SVG with `outlineText:true`, optionally PDF for print. Report files.

**Variations**: A-series print poster (`file.new {width:595, height:842, units:"Points", colorMode:"cmyk"}`
for A4; bleed handled via artboard/bleed parameters — check `file.new` docs on your build), social 1080×1350
(4:5 feed), 1080×1920 story.

---

## W2 · Logo & brand mark (multi-artboard, black-first)

*Method distilled from the best competitor logos skill; see [competitors.md](competitors.md).*

1. **Brief & concept** — keywords, category clichés to avoid, word map; write 8–12 one-liners, choose 3
   genuinely different directions.
2. **Candidate sheet** — one document with 3–6 artboards (`artboard.new {x, y, width:500, height:500, name:"C1 …"}`),
   each mark drawn **black on white** inside a 360 pt live area. Build from `draw_shape`/`draw_path`,
   combining with `pathfinder {operation}` (destructive) or `pathfinder.*` live effects on groups.
   Name every artboard with the concept name.
3. **Look & test loop (≥ 2 rounds)**:
   - `render_preview {artboard:i}` for each concept.
   - **16 px test**: export a small raster of the artboard or use preview with small `max_side`; the mark
     must still be identifiable; simplify details that vanish.
   - **One-colour / reversed test**: duplicate the artboard (`artboard.duplicate` or redraw with `paint.setFill`)
     and set white-on-black (`draw_shape` background rect + white mark).
   - **Squint, mirror, shelf test**: flip horizontally via `transform {reflect:"horizontal", ids, copy:true}`;
     judge balance, then discard the copy.
   - **Optical corrections**: `transform {dx,dy}` nudges, `object.align`, equalise negative gaps, slightly
     enlarge the optically smaller shape, `stylize.roundCorners {radius}` for consistent joins, unify stroke
     weights via `stroke.set`.
4. **Checkpoint** — present the 3 concepts with a one-line recommendation each and **stop for the user's
   pick** (if working autonomously: choose the strongest, state why, keep others as alternates). Do not
   build the full kit before the direction is agreed unless asked.
5. **Kit for the chosen mark** — colour the mark (primary, monochrome, reversed, accent/gradient); draw
   horizontal and stacked lockups with the wordmark (`add_text` + `type.createOutlines` for final art);
   test clear space (half the mark height) and a favicon tile; export SVG (`outlineText:true`), PNG sizes
   (e.g. 512, 128, 32), PDF brand sheet; saved native file.

---

## W3 · Icon set / icon family

1. Decide style: **stroke** (2 pt, round caps/joins on 24×24 grid) or **filled** (solid shapes). One style only.
2. Create a document 24×24 pt per icon, one artboard per icon laid out in a row/grid
   (`artboard.new {x: i*124+24, y: 24, width:24, height:24, name:"icon / home"}`), or a presentation sheet
   (e.g. 1200×800) containing a 24 pt grid derived to 48–64 pt display size — keep a separate `icons/`
   export from 24 pt artboards at scale 2.
3. Build 3 template icons carefully by hand: simple primitives (`draw_shape`), lines (`draw_shape line` or
   `draw_path` with `strokeWidth:2, cap:"round", join:"round", stroke:"#111", stroke:"none"` for fills),
   cut-outs via `pathfinder`.
4. The rest in `command_batch` (≤ 256 steps, `atomic:true`), one group per icon, consistent names.
5. **Look** — render the contact sheet; compare optical weight side-by-side; at 16 px check legibility; fix
   outliers (radius, stroke, density).
6. **Deliver** — native file, per-icon SVG (export by artboard with `range` or one artboard at a time), a
   combined PNG/PDF sheet, and an `<svg>` symbol sprite if requested.

---

## W4 · Social media / campaign set

1. From one key visual, define artboards for each placement: 1:1 `1080×1080`, 4:5 `1080×1350`, 9:16
   `1080×1920`, 16:9 `1200×675` or `1920×1080`, link card `1200×630`. Put them side by side
   (`artboard.new {x, y, width, height, name}` with a 120 px gutter) or on separate artboards in one doc.
2. Reuse the same token values (palette, type styles, margins) on every artboard; adapt, don't just stretch:
   9:16 gets larger type + vertical rhythm, 1:1 gets a tighter crop of the scenery, 16:9 gets a horizontal
   composition with text on one side.
3. Build once on artboard 0, then duplicate and adapt (`artboard.duplicate` or copy objects with
   `transform {copy:true, dx, dy}`), adjusting positions via `transform {ids, dx, dy}`.
4. **Look** at every artboard (`render_preview {artboard:i}`); check safe zones and legibility at thumbnail.
5. **Deliver** — one PNG per artboard (`export {artboard:i, scale:1}` or `export {range:"1-5", format:"png"}`),
   plus PDF contact sheet and native file. Optionally `document.exportForScreens` for a whole preset-driven
   batch.

---

## W5 · Print-ready one-pager (flyer, business card, report cover, PDF)

1. `file.new {width, height, units:"Millimeters"|"Points", colorMode:"cmyk", rasterEffectsPpi:300}` — trim
   size in mm/pt (A4 = 210×297 mm = 595.28×841.89 pt; business card 90×50 mm or 3.5×2 in = 252×144 pt).
   Check `file.new` / `document.setup` for bleed and add 3 mm bleed if the CLI supports it in your build;
   otherwise design inside trim and export PDF with printer marks (`object.createTrimMarks` / `cropMarks`).
2. Layout on a column/spacing grid; body text ≥ 14 pt; keep 5 mm from trim as safety margin.
3. **Check** — `document.preflight {output:"print", minPpi:300}` → resolve `fonts` (missing), `links`
   (missing images), `resolution` (low PPI raster effects), `text` (overflow) findings;
   `document.fontCoverage` for special characters.
4. **Deliver** — native `.vectorcraft`, PDF (`export {format:"pdf", options:{advanced:{outlineText:false}}}`
   for live text or `true` to outline), optional PNG preview.

---

## W6 · Trace & style (turn a raster reference/sketch/photo into editable vector art)

1. Place the image: `open_file {path}` (if the reference is a full raster to open) or `file.place {path}`
   inside the document; inspect with `doc_inspect`.
2. Trace: `imageTrace.makeAndExpand {id, preset}` (presets via `imageTrace.presets {}`; e.g. logo, sketched
   art, high/low fidelity, shades of grey, black & white logo). Tweak with `imageTrace.make` for live trace;
   `imageTrace.expand` to convert; `imageTrace.setView` to preview outlines.
3. **Style** — clean up: `object.ungroup`, delete background shapes, `select.color` / `document.find` to pick
   parts; recolour with your palette (`recolor.apply`, `swatch.new` + `paint.setFill {swatch}`,
   `recolor.reduce {colors:n}`); simplify paths (`addon.path.simplify`, `addon.cleanup.*` commands);
   unify strokes (`stroke.set`).
4. Compose into the final layout (add type, background, accents); **look** and refine; export SVG/PNG/PDF.

---

## W7 · Infographic, chart or diagram

1. Grid and margins first; title states the insight; subtitle/deck; source footnote.
2. **Real charts**: `create_graph {x, y, width, height, csv | series/categories/rows, type}` (types via the
   tool schema: column, bar, line, pie, area, scatter, radar…). Restyle with `graph.design`,
   `graph.setType`, `graph.setData`; annotate with calls/arrows (`draw_shape line`, `add_text`), highlight one
   series with the accent colour and mute the rest.
3. **Diagrams / flows**: rounded rectangles for nodes, `draw_path`/`draw_shape line` with arrowheads
   (`stroke.set {startArrow/endArrow}`), `object.align` / `object.distributeSpacing {axis, spacing}` for
   even spacing, `object.group` per step.
4. Icons from your icon set (W3) for scanability; keep one accent + neutrals.
5. **Look**: numbers legible, labels not overlapping, visual hierarchy (headline → big number/chart → notes).
6. **Deliver** native + PNG + SVG/PDF.

---

## W8 · Recolour / retheme an existing vector file (reusable design systems)

1. `open_file {path:"client-logo.svg"}` (SVG, PDF, AI, EPS, `.vectorcraft` all open).
2. **Inventory first**: `doc_inspect {depth:0}`; `color.used {limit:20}` lists every colour with counts;
   `swatch.list {}`; `document.find {kind:"Type"}` for text; `text.missingFonts` for missing fonts
   (`text.replaceFont` to substitute).
3. Build the new palette: `swatch.new {name:"Brand/Primary", color:"#…"}` per colour (and tints
   `swatch.new {name, swatch:"Brand/Primary", tint:40}`). Apply with `paint.setFill {ids, swatch}` or
   `recolor.apply {…}`; `swatch.edit {name, color}` lets you experiment — every linked object updates.
4. Protect ids: edit in place (`object.setProps`, `transform`, `text.setStyle`, `apply_effect`), never
   rebuild the file from scratch. Save as a new file (`save_file {path:"…-v2.vectorcraft"}`) unless asked
   to overwrite. Report exactly what changed (colours swapped, fonts replaced, …).

---

## W9 · Illustration / scene with images and texture

1. Blockout silhouettes and tonal masses first (flat colours, no outlines).
2. **Volume & light** — gradients inside shapes (linear for planes, radial for spheres/glows); one light
   direction; add atmospheric layers (soft blurred shapes, overlays at 10–30 %).
3. **Texture** — one only: `apply_effect texture.grain {intensity:25, contrast:50}`, `stylize.innerGlow`
   (cut-paper), `distort.roughen {size:2, detail:20}` for hand-drawn edges, `artistic.watercolor`/
   `sketch.*` for painterly finishes (raster; raise `rasterEffectsPpi`).
4. **Embed photos** when the brief calls for real imagery (never clip-art when a photo belongs):
   `file.place {path}` then mask with a shape on top → `object.clippingMask.make {ids:[shape, image]}`;
   tone with `apply_effect adjust.hueSaturation` / `adjust.curves` / duotone (`addon.color.duotone`) to melt
   the photo into the palette.
5. Characters/figures: construct from simple geometric primitives, exaggerate proportions, keep joints
   clean, use colour/tonal contrast to separate overlapping limbs from the body.
6. **Look** at full size and thumbnail; fix tangents (two edges almost touching), muddy values, competing
   details. Export SVG/PNG (and PDF if print).

---

## W10 · Pattern, texture or generative-looking pieces (one idea repeated)

- **Seamless pattern**: draw one tile motif inside a square; use `pattern.placeArt` to check the repeat;
  select art → `object.pattern.make {name, tileType, width, height}`; then fill any rectangle with
  `paint.setFill {pattern:"name"}` (check exact param name in `references/commands/object.md`).
- **Mandala / radial systems**: draw one wedge with `draw_path`, then loop `transform {rotate: angle,
  origin:[cx,cy], copy:true}` on the result id for `n` steps via `command_batch`; optional alternating
  scale/opacity; group.
- **Waves / ribbons**: sine-sampled `draw_path` polygons with gradient fills + `blur.gaussian`; or
  `apply_effect warp.wave/flag` on striped rectangles.
- **Halftone / duotone poster**: photo or shapes + `addon.color.halftone {frequency, angle, color, mode}`
  (vector halftone, fully editable); `addon.color.duotone`.
- **Depth & type experiments**: `threeD.extrude`/`threeD.revolve` on type or shapes; `stylize.scribble` for
  engraving lines; `svg.filter` for custom `<filter>` effects.

---

## W11 · Iterating on existing art ("the second edit is part of the workflow")

When the user says "change X" or you are refining a saved file:

1. `open_file {path}`; `doc_inspect {depth:0}` for the layer skeleton; `document.find {name|kind|text}` and
   `document.node {id}` to locate the exact object(s).
2. Make the minimal edit: `object.setProps {ids, …}`, `set_paint {ids, …}`, `text.setStyle {ids, …}`,
   `apply_effect` (new effect item) or `effect.setParams` / `effect.remove` (existing ones),
   `transform {ids, …}`, `object.arrange.*` for z-order, `layer.move` for structure.
3. Re-render just what matters (`render_preview {artboard}` or `export {selection:true}` after selecting the
   group) and confirm the change plus no collateral collision.
4. Save (same file, or `-v2` when the user wants non-destructive iteration) and summarise precisely: objects
   touched, what changed, what stayed. Keep ids/names intact so the next edit is still surgical.

---

## W12 · Live-app session (co-designing with the person watching)

Use when VectorCraft is open with *Let AI agents use this window* + *Allow Agent Control* enabled
(see [live-app.md](live-app.md)).

1. Check the window: `agent_folders {}` (tells you where you may open/save), `ui_inspect {}` (active
   document, tool, panels, dialogs), optional `ui_screenshot {}` to see the window.
2. Drive it like a person would when UI-only behaviour matters: `invoke_menu {command}` (any command id from
   `command_list`, e.g. `view.fitArtboard`), `open_panel {panel:"swatches"}`, `select_tool`, `press_key`,
   `type_text`, `pointer_gesture {events}`, or answer an open dialog with `answer_dialog {action, set}`.
3. Prefer engine tools (`command_run`, `draw_shape`, …) for construction; UI tools for view/panels/dialogs
   and for showing the person the result (`view.zoomIn`, `view.fitArtboard`, then `ui_screenshot`).
4. Save/export into the agent folders (`agent_folders`), then tell the user where the files are.

---

## Universal delivery checklist

- [ ] Native `.vectorcraft` saved (project folder / agent folder) with a meaningful name.
- [ ] Exports match the requested format/size/color mode (SVG text outlined for logos; PDF pages per
      artboard; PNG at 1×/2× as asked).
- [ ] `document.preflight` clean for print/PDF work; overflow and spelling resolved or intentionally accepted.
- [ ] Final artboard was rendered and visually checked after the last change.
- [ ] Message to the user: 1–3 lines of concept, file paths, fonts/colours, anything they should know.
