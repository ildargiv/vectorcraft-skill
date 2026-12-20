# Cookbook — verified VectorCraft recipes

Copy-paste snippets for the MCP tools (`command_run`, `draw_shape`, `draw_path`, `add_text`, `apply_effect`,
`command_batch`, `export`, …) and for the Python helper `scripts/vc.py`. Every recipe here was exercised
against VectorCraft 0.26 headless; parameter rules are documented in [commands/](commands-index.md),
[mcp-tools.md](mcp-tools.md), [effects.md](effects.md) and [formats.md](formats.md).

Conventions used below:

- Tool calls are shown as `tool({…arguments…})` — the same object goes to MCP `tools/call`.
- `vc.run("id", {…})` / `vc.call("tool", {…})` are the `vc.py` equivalents; `→` shows a typical return.
- Colours are `"#rrggbb"`; opacity in **tools** is 0–100 (%), aspect ratios/stop opacities are 0–1.
- **Always pass both `fill` and `stroke`** on `draw_shape`/`draw_path`: omitted fields inherit white fill +
  1 pt black stroke. Use `stroke:"none"` for clean fills.

---

## 1 · Canvas presets (`file.new`)

`file.new {width, height, units, colorMode, rasterEffectsPpi, bleed?, name?}` — coordinates are points;
points = pixels at 72 dpi. `units` only affects rulers/UI; width/height are always pt.

| Purpose | `file.new` |
|---|---|
| Poster 4:5 (social/print-at-home) | `{width:1080, height:1350, units:"Pixels", colorMode:"rgb", rasterEffectsPpi:150}` |
| Poster 2:3 (1200×1800) | `{width:1200, height:1800, units:"Pixels"}` |
| Story / reel 9:16 | `{width:1080, height:1920, units:"Pixels"}` |
| Square 1:1 | `{width:1080, height:1080, units:"Pixels"}` |
| Link card / OG image | `{width:1200, height:630, units:"Pixels"}` |
| Slide 16:9 | `{width:1920, height:1080, units:"Pixels"}` |
| A4 portrait (print) | `{width:595.28, height:841.89, units:"Millimeters", colorMode:"cmyk", rasterEffectsPpi:300}` |
| A3 portrait (print) | `{width:841.89, height:1190.55, units:"Millimeters", colorMode:"cmyk", rasterEffectsPpi:300}` |
| US Letter | `{width:612, height:792, units:"Points"}` (also the default new document) |
| Business card 3.5×2 in | `{width:252, height:144, units:"Inches", rgb or cmyk, rasterEffectsPpi:300}` |
| Logo candidate board | `{width:500, height:500, units:"Points"}` |
| Icon | `{width:24, height:24, units:"Pixels"}` (or 48/64 for detail) |
| Web hero | `{width:1440, height:900, units:"Pixels"}` |

Bleed and units later: `vc.run("document.setup", {"bleed": 8.5})` (3 mm ≈ 8.5 pt; accepts one number, an
array `[top,bottom,left,right]` or an object). Raster-effect resolution for an existing document:
`document.rasterEffectsSettings`.

Multiple artboards: `vc.run("artboard.new", {"x":1140, "y":0, "width":500, "height":500, "name":"C2 — Ridge"})`
(artboards are placed in the same document space; `doc_inspect.artboards` gives each `{index, name, x, y, width, height}`).

---

## 2 · Backgrounds & gradients

**Atmosphere gradient (full bleed)** — gradient coordinates are **document space**, not relative to the shape:

```json
{"tool": "draw_shape", "arguments": {"shape": "rectangle", "x": 0, "y": 0, "width": 1080, "height": 1350,
 "name": "Sky", "stroke": "none",
 "fill": {"gradient": {"kind": "linear", "start": [0, 0], "end": [0, 1350], "stops": [
   {"offset": 0, "color": "#050817"}, {"offset": 0.45, "color": "#101A4A"},
   {"offset": 0.78, "color": "#2B1B55"}, {"offset": 1, "color": "#3A1D4E"}]}}}}
```

Short form: `{"gradient": {"kind": "linear", "angle": 45, "stops": [{"offset": 0, "color": "#3cf2c8"},
{"offset": 1, "color": "#7c5cff"}]}}` (angle for simple fills). Other kinds: `radial`, `conic` (a.k.a.
`angle`/`conical`), `diamond`, `freeform`, `contour`; options `method` (`classic|perceptual|hue-clockwise|
hue-counterclockwise`), `spread` (`pad|repeat|reflect`), `repeats: 1..100`. Stop fields: `offset` 0..1,
`color`, optional `opacity` 0..1, `midpoint`.

**Radial glow / halo** — `start` is the centre, `end` a point at the radius:

```json
{"shape": "ellipse", "x": 620, "y": 120, "width": 360, "height": 360, "stroke": "none", "name": "Moon halo",
 "fill": {"gradient": {"kind": "radial", "start": [800, 300], "end": [980, 300], "stops": [
   {"offset": 0, "color": "#FFF2C9", "opacity": 0.55},
   {"offset": 0.5, "color": "#FFE6A6", "opacity": 0.16},
   {"offset": 1, "color": "#FFE6A6", "opacity": 0}]}}}
```

**Fade-out ribbon fill** (top and bottom fade to transparent):

```json
"fill": {"gradient": {"kind": "linear", "start": [0, 260], "end": [0, 760], "stops": [
  {"offset": 0, "color": "#3CF2C8", "opacity": 0.0},
  {"offset": 0.35, "color": "#3CF2C8", "opacity": 0.85},
  {"offset": 1, "color": "#3CF2C8", "opacity": 0.0}]}}
```

Re-aim a gradient after creation: `paint.setGradientGeom {start:[x,y], end:[x,y], aspect?, focal?}` (or edit
stops with `paint.editGradient`).

---

## 3 · Live effects (`apply_effect`)

Signature: `apply_effect {ids:[ids], effect:"family.name", params:{…}}` (omit `effect` to fetch the
catalogue). Engine equivalent: `effect.apply {effect, params, ids}`. `effects` can also be passed inline to
`draw_shape`/`draw_path`: `"effects":[{"effect":"blur.gaussian","params":{"radius":24}}]`.

| Intent | Effect id | Useful params (defaults in [effects.md](effects.md)) |
|---|---|---|
| Soft blur / haze | `blur.gaussian` | `{radius: pt}` (raster) |
| Zoom / spin blur | `blur.radial` | `{amount, method:"spin"\|"zoom", quality}` |
| Drop shadow | `stylize.dropShadow` | `{x, y, blur, opacity, color:"#000000", mode:"multiply", shade:"color"}` (raster) |
| Outer / inner glow | `stylize.outerGlow` / `stylize.innerGlow` | `{blur, opacity, color, mode}` / + `source:"edge"\|"center"` |
| Soft edges | `stylize.feather` | `{radius}` |
| Rounded corners (non-destructive!) | `stylize.roundCorners` | `{radius}` (vector, live) |
| Sketchy hand-drawn fill | `stylize.scribble` | `{angle, strokeWidth, spacing, curviness}` |
| Hand-cut / organic edges | `distort.roughen` | `{size, detail, points:"smooth"\|"corner", relative, seed}` (vector) |
| Wobble / waves | `distort.zigZag`, `warp.wave`, `warp.flag`, `warp.arc` | `{size, ridges}` / `{bend, horizontal, vertical, orientation}` |
| Twist, pucker, bulge, tweak | `distort.twist` `{angle}`, `distort.puckerBloat` `{amount}`, `distort.tweak` `{h, v, seed}` | vector |
| Offset path (outline / sticker border) | `path.offsetPath` | `{offset: pt, joins:"round", miterLimit}` |
| Grain / print texture | `texture.grain` | `{intensity, contrast, grainType}` (raster) |
| Painterly / sketch | `artistic.watercolor`, `artistic.filmGrain`, `sketch.charcoal`, `sketch.graphicPen`, `brushStrokes.inkOutlines`, `artistic.posterEdges` | each family has 5–15 styles; see [effects.md](effects.md) |
| Vector halftone / duotone | `addon.color.halftone`, `addon.color.duotone` | `{frequency, angle, color, mode, shape}` / `{tones:[{color, curve}]}` (vector) |
| 3D | `threeD.extrude` `{depth, bevel, lightIntensity}`, `threeD.revolve`, `threeD.inflate` | see [effects.md](effects.md) |
| Colour shaping | `adjust.hueSaturation`, `adjust.brightnessContrast`, `adjust.curves`, `adjust.levels`, `adjust.temperatureTint`, `sharpen.unsharpMask` | non-destructive colour clips |
| Live booleans on a group | `pathfinder.add/subtract/intersect/exclude/divide/trim/merge/crop/outline/hardMix/softMix/minusBack/trap` | non-destructive, unlike the `pathfinder` tool |
| Emboss/print marks | `cropMarks` | registration trim marks in `[Registration]` |
| Custom SVG filter | `svg.filter` | `{name, xml, scale, origin}` |
| Make raster | `rasterize` | `{resolution, background, antiAlias}` |

```json
{"tool": "apply_effect", "arguments": {"ids": [55], "effect": "blur.gaussian", "params": {"radius": 34}}}
{"tool": "apply_effect", "arguments": {"ids": [12], "effect": "stylize.dropShadow",
 "params": {"x": 0, "y": 14, "blur": 28, "opacity": 45, "color": "#000000"}}}
```

Inspect and manage existing effects: `vc.run("effect.list", {"ids":[id]})`, `effect.setParams`,
`effect.remove`, `effect.duplicate`, `effect.move`, `effect.expandAppearance`; baking a vector effect into
geometry: `object.expand {ids}` / `object.expandShape {ids}`.

---

## 4 · Shapes, paths and curves

`draw_shape` shapes: `rectangle` (`x,y,width,height,radius?`), `ellipse` (`x,y,width,height,anchors?=4`),
`polygon` (`cx,cy,radius,sides`), `star` (`cx,cy,radius1,radius2,points`), `line` (`x1,y1,x2,y2,stroke,strokeWidth`).
Common optional args: `fill, stroke, strokeWidth, dash, cap, join, opacity (0–100), name, rotation (degrees
clockwise), effects`.

```json
{"shape":"rectangle","x":68,"y":1128,"width":80,"height":6,"fill":"#3CF2C8","stroke":"none","name":"Accent"}
{"shape":"star","cx":540,"cy":300,"radius1":140,"radius2":58,"points":5,"fill":"#FFD166","stroke":"none","rotation":0}
{"shape":"line","x1":68,"y1":1100,"x2":1012,"y2":1100,"stroke":"#B9C2E6","strokeWidth":1.5,"dash":[8,8],"name":"Rule"}
```

`draw_path` — SVG path data `d` (absolute/relative commands, `Z` to close) or `points`:

```json
{"tool":"draw_path","arguments":{"d":"M 60 900 L 190 720 L 320 830 L 450 640 L 590 820 L 720 720 L 860 850 L 990 760 L 1060 830 L 1060 1370 L 60 1370 Z",
 "fill":{"gradient":{"kind":"linear","start":[0,640],"end":[0,1100],"stops":[{"offset":0,"color":"#1A2461"},{"offset":1,"color":"#0A0F2E"}]}},
 "stroke":"none","name":"Mountains far"}}
```

Bézier anchors with handles (`in`/`out` are absolute control-point coordinates):

```json
{"tool":"draw_path","arguments":{"points":[
  {"x":200,"y":400,"out":[290,260]}, {"x":520,"y":380,"in":[420,240],"out":[640,520]}, {"x":860,"y":420,"in":[760,300]}],
 "closed":false,"fill":"none","stroke":"#F7F3EA","strokeWidth":3,"cap":"round","join":"round","name":"Flow line"}}
```

**Sine ribbon helper (Python)**:

```python
import math
def ribbon(y0, amp, thick, x0=-80, x1=1160, n=6):
    top = [(round(x0 + (x1-x0)*i/n), round(y0 + math.sin(i*1.15)*amp)) for i in range(n+1)]
    bot = [(x, round(y + thick + i*14)) for i, (x, y) in enumerate(top[::-1])]
    return "M " + " L ".join(f"{x} {y}" for x, y in top + bot) + " Z"
```

**Edits**: `set_paint {ids, fill, stroke, strokeWidth}`; `stroke.set {ids?, weight?, cap:"round"|"butt"|"square",
join:"round"|"miter"|"bevel", align, dash:[d,g,…], dashOffset, startArrow:"Triangle", endArrow:"Arrow"}`;
`object.setProps {ids, opacity: 0..100, blend:"Multiply", name}`; `transform`; live `addon.path.*` effects
(`addon.path.smooth`, `addon.path.simplify`, `addon.path.close`, `addon.path.reverse`, `addon.path.dashes`…).

---

## 5 · Typography

**Point text (x,y = baseline) + restyle** — `add_text` accepts `font`, `size`, `color`, `justify`; weight/style
and tracking come from `text.setStyle` (or use the engine command `text.create` which takes `style` directly):

```json
{"tool":"add_text","arguments":{"text":"AURORA","x":60,"y":410,"font":"Montserrat","size":196,"color":"#F7F3EA"}}
→ {"id": 61}
{"tool":"command_run","arguments":{"id":"text.setStyle","params":{"ids":[61],"style":"Black","tracking":-30}}}
```

`text.setStyle {ids, font?, style?, size?, leading?: pt|"auto", tracking?: 1/1000 em, justify?:
"left"|"center"|"right"|"justifyLeft"|…, fill?, stroke?, strokeWidth?, features?:["liga","salt=2","-dlig"], …}`.
Check the style string first: `vc.run("text.fontList", {"family":"Montserrat"})` →
`styles: ["Thin","ExtraLight","Light","Regular","Medium","SemiBold","Bold","ExtraBold","Black"]`, `axes: [{tag:"wght", min:100, max:900}]`.

**Common settings** — eyebrow/over-line: SemiBold 24 pt, `tracking: 300`; subhead/deck: Medium 34 pt,
`tracking: 120`; date/CTA: Bold 40 pt, `tracking: 20`; meta: Medium 26 pt, `tracking: 180`; body: Regular
22–26 pt, `leading: 34`.

**Area text (auto-wrap, fit)** — `width` + `height` → area type; `fit:"autoHeight"` grows the frame,
`fit:"shrinkText"` with `fitMinPercent` scales down to fit; `justify:"left"|"center"|"right"|"justifyAll"`.
Return `overflow:true` means lines are clipped → fix before delivery:

```json
{"tool":"add_text","arguments":{"text":"Three days of light, sound and ice.","x":68,"y":880,"width":420,"height":120,
 "font":"Inter","size":26,"color":"#E8EEFF","justify":"left","fit":"autoHeight"}}
```

**Text on a path** — draw the path first, then `mode:"onPath"` (`pathEffect` optional:
`rainbow|skew|3dRibbon|stairStep|gravity`):

```json
{"tool":"add_text","arguments":{"text":"ROUND AND ROUND THE MIDNIGHT SUN","path":14,"mode":"onPath","font":"Montserrat","size":22,"color":"#3CF2C8","x":0,"y":0}}
```
`add_text` has no `style` argument: weight/tracking are set afterwards with
`text.setStyle {ids, style:"Bold", tracking}` (see `references/traps.md` §5).

**Outlines (logos, exports without fonts)**: `vc.run("type.createOutlines", {"ids":[id]})` or export with
`outlineText:true` (SVG). Missing glyphs: `document.fontCoverage {characters}`; spell check:
`vc.run("text.spelling.check", {})` → `{words:[{id, word, start, end, lang}]}` (unknown words — ignore
brand names, fix typos with `text.spelling.change` or rewrite via `add_text` + delete).

---

## 6 · Batch power (`command_batch`)

Steps run in order; step `id` is any engine command **or** `draw_shape`/`draw_path` (tool arguments as
`params`). `atomic:true` makes one undo step named by `label`. Use `"$N.path"` / `"$last.path"` to pass a
field of an earlier step's result. Limit: 256 steps.

**Star field (52 dots in one undo step)**:

```python
import random
random.seed(7)
steps = []
for _ in range(52):
    x, y, r = random.uniform(40, 1040), random.uniform(40, 760), random.choice([1.5, 2, 2.5, 3.2, 4])
    steps.append({"id": "draw_shape", "params": {"shape": "ellipse", "x": round(x-r, 1), "y": round(y-r, 1),
                  "width": 2*r, "height": 2*r, "fill": "#ffffff", "stroke": "none",
                  "opacity": round(random.uniform(35, 95))}})
res = vc.batch(steps, atomic=True, label="Stars")     # → {"completed": 52, "failed": 0, "created": [...], ...}
```

**Engine-command batch with references** (create → paint the new object):

```json
{"steps":[
 {"id":"shape.star","params":{"cx":540,"cy":300,"radius1":140,"radius2":56,"points":5}},
 {"id":"paint.setFill","params":{"color":"#FFD166"}},
 {"id":"paint.setStroke","params":{"none":true}},
 {"id":"object.setProps","params":{"name":"Hero star"}},
 {"id":"effect.apply","params":{"effect":"stylize.roundCorners","params":{"radius":4}}}
],"atomic":true,"label":"Hero star"}
```

Engine commands without `ids` act on the **current selection** (the last drawn object stays selected).
For `object.setProps`/`object.align` etc. pass `ids` explicitly whenever you are not certain.

---

## 7 · Layers, names, groups, swatches

```python
lay = vc.run("layer.new", {"name": "Accents", "top": True})        # → {"id": 4}
vc.run("layer.setCurrent", {"id": lay["id"]})                       # new art lands here
dot = vc.shape("ellipse", x=120, y=80, width=60, height=60, fill="#ffd166", stroke="none", name="Moon")
grp = vc.run("object.group", {"ids": [a["id"], b["id"]]})           # → {"id": 6}
vc.run("object.setProps", {"ids": [grp["id"]], "name": "Moon group"})
vc.run("swatch.new", {"name": "Brand/Red", "color": "#d62828"})
vc.call("set_paint", {"ids": [a["id"]], "fill": {"swatch": "Brand/Red"}})
tint = vc.run("swatch.new", {"name": "Brand/Red 40", "swatch": "Brand/Red", "tint": 40})
vc.run("swatch.edit", {"name": "Brand/Red", "color": "#b5121b"})    # every linked object updates
```

Other useful layer commands: `layer.setProps {id, name, color, locked, visible, template, printable}`,
`layer.move {ids|id, target, place:"above"|"below"|"inside"}`, `layer.duplicate`, `layer.delete`,
`layer.clippingMask.toggle {id}`. Rename objects as you create them (`name` argument) — `doc_inspect` and
`document.find` stay usable, and the user gets a clean Layers panel.

---

## 8 · Align, distribute, transform, duplicate

```python
vc.run("select.add", {"ids": [a["id"], b["id"]]})     # or pass ids directly (accepted by align)
vc.run("object.align", {"ids": [a["id"], b["id"]], "horizontal": "left", "to": "selection"})
vc.run("object.align", {"ids": [title["id"]], "horizontal": "left", "to": "artboard"})   # 0-based artboard, optional artboard:i
vc.run("object.distribute", {"ids": ids, "axis": "horizontal"})       # or "vertical"; pass ids
vc.run("object.distributeSpacing", {"ids": ids, "axis": "vertical", "spacing": 24})
vc.call("transform", {"ids": [t["id"]], "dx": 0, "dy": -14})          # MCP tool: dx,dy,rotate(CCW deg),scale(%),scaleX,scaleY,reflect,shear,origin,copy
vc.call("transform", {"ids": [s["id"]], "rotate": 24, "origin": [540, 540], "copy": True})
vc.run("object.arrange.bringToFront", {"ids": [bg["id"]]})
```

`transform {rotate}` is **counter-clockwise** degrees; `draw_shape {rotation}` is clockwise. `copy:true`
transforms a copy and returns/selects the copy (chain it for mandalas: `id = res["id"]` then reuse).
Feathers: `object.setProps {ids, feather:?}` — see the command page; blend modes: `blend:"Multiply"`.

---

## 9 · Booleans, outlines, clipping masks, patterns

```python
# Destructive combine (back to front):
vc.call("pathfinder", {"ids": [circle["id"], square["id"]], "operation": "unite"})   # → {"ids":[...]}
# Options: unite | minusFront | intersect | exclude | divide | trim | merge | crop | outline | minusBack

# Non-destructive alternative: group first, then live pathfinder effect
g = vc.run("object.group", {"ids": [c1["id"], c2["id"]]})["id"]
vc.effect("pathfinder.subtract", ids=[g], params={})

# Sticker outline / inflated shape:
vc.effect("path.offsetPath", ids=[mark_id], params={"offset": 8, "joins": "round"})

# Photo in a shape: shape must be ABOVE the image in z-order
vc.call("file.place", {"path": r"D:\assets\hero.jpg"})
vc.run("object.clippingMask.make", {"ids": [mask_shape_id, placed_id]})
vc.run("object.clippingMask.release", {"ids": [mask_shape_id]})

# Seamless pattern
vc.run("select.add", {"ids": tile_ids})
name = vc.run("object.pattern.make", {"name": "My Pattern", "tileType": "grid", "width": 80, "height": 80, "edit": False})["name"]
vc.call("set_paint", {"ids": [bg_id], "fill": {"pattern": "My Pattern"}})
```

Compound paths: `object.compoundPath.make {ids}` (cut holes); `object.compoundShape.make {ids, mode:"add"|
"subtract"|"intersect"|"exclude"}`.

---

## 10 · Graphs

```json
{"tool":"create_graph","arguments":{"type":"column","x":80,"y":320,"width":920,"height":460,
 "csv":",2025,2026\nJan,42,58\nFeb,48,71\nMar,55,96\nApr,61,88"}}
```

Types: `column, stackedColumn, bar, stackedBar, line, area, scatter, pie, radar` (also `series` +
`categories` + `rows` instead of `csv`). Restyle after creation: `graph.setType {id, …}` (columnWidth,
clusterWidth, legend, ticks, axisMin/Max, valueAxis, …), `graph.setData {id, …}`, `graph.design` (custom
graphic designs), `graph.marker`. Style axes/labels with `document.find`/`doc_inspect` ids + `text.setStyle`

- `paint.setFill`, or pass a graph design.

---

## 11 · Images, tracing, recolour

```python
vc.call("open_file", {"path": r"D:\work\client-logo.svg"})
vc.run("file.place", {"path": r"D:\assets\photo.jpg"})                       # → placed object id
vc.run("imageTrace.makeAndExpand", {"id": raster_id, "preset": "Black and White Logo"})  # names: vc.run("imageTrace.presets", {})
vc.run("color.used", {"limit": 20})                                            # → {colors:[{hex,count,key,…}]}
vc.run("recolor.apply", {"map": [{"from": ["#ff0000"], "to": "#0A5CFF"}]})    # see command page for full map syntax
vc.run("swatch.new", {"name": "Ink", "color": "#111111"})
vc.call("set_paint", {"ids": [obj_id], "fill": {"swatch": "Ink"}})
```

`file.place` also accepts `link:true`, documents (`page`), embedded data. `image.info {id}` gives effective
resolution; `document.preflight` reports low-PPI images.

---

## 12 · Files, previews, exports

```python
vc.call("save_file", {"path": r"D:\out\poster.vectorcraft", "preview": True})          # native, embeds PNG preview
vc.call("export", {"path": r"D:\out\poster.png", "format": "png", "scale": 1})           # 1080x1350 at scale 1
vc.call("export", {"path": r"D:\out\poster@2x.png", "format": "png", "scale": 2})
vc.call("export", {"path": r"D:\out\poster.svg", "format": "svg", "outlineText": True})  # fonts → outlines
vc.call("export", {"path": r"D:\out\poster.pdf", "format": "pdf", "range": "1-2"})       # one page per artboard
vc.call("export", {"path": r"D:\out\card.jpg", "format": "jpg", "scale": 2, "options": {"quality": 88}})
png_bytes = vc.render(max_side=900)                                                      # in-memory preview
```

- `export {path}` writes the file; omit `path` to get `dataBase64`. `selection:true` exports only the
  selected art cropped to its bounds (add `scale` for crisp PNGs). `artboard:i` picks one 0-based artboard;
  `range:"1-3, 5"` is 1-based for PDF/SVG/EPS; raster formats render one artboard (default first).
- `save_file` native `.vectorcraft` (other extensions save SVG/PDF/AI/EPS/template where supported).
- Full per-format options (PNG transparency, JPEG quality, SVG precision, PDF `advanced.outlineText`, bleed
  etc.) are listed in [formats.md](formats.md) and go in `options:{…}`.
- `open_file {path}` opens `.vectorcraft, .drawcraft, .svg, .svgz, .pdf, .ai, .eps, .png/.jpg/.webp/…`;
  `file.newFromTemplate {path}` starts from a `.vctemplate`.

---

## 13 · Quality gates inside the session

```python
info = vc.inspect(depth=0)                                    # layers only (fast on big docs): [{id,name,childCount,bounds,…}]
nodes = vc.inspect(ids=[title_id, body_id])                   # exact nodes: bounds, fill, text, overflow, opacityPct
found = vc.run("document.find", {"kind": "Type", "text": "AURORA"})     # by name/kind/text/within rect/size filters
node = vc.run("document.node", {"id": title_id, "summary": True})
pf = vc.run("document.preflight", {"output": "pdf", "minPpi": 300})    # checks: fonts, links, resolution, text(overflow)
sp = vc.run("text.spelling.check", {})                        # unknown words
cov = vc.run("document.fontCoverage", {"characters": "AURORA — 21–23 REYKJAVÍK"})
cols = vc.run("color.used", {"limit": 12})
```

Reading `doc_inspect`: `opacity` is 0–1, `opacityPct` is 0–100 — feed `opacityPct` back into
`object.setProps {opacity}`. `history` lists undo step names (handy to confirm a batch was atomic).
Preflight findings look like `{kind:"text", code:"overflow", ids:[11], name:"…"}` — fix and re-run.

**The looking loop**: after any meaningful change call `render_preview` (and read the image!), or write a
checkpoint with `export {path:"…/preview.png", format:"png", scale:0.5}` when you want a file for the user.

---

## 14 · Live window recipes (desktop app, AI Integrations on)

```json
{"tool":"agent_folders","arguments":{}}
{"tool":"ui_inspect","arguments":{}}
{"tool":"ui_screenshot","arguments":{"max_side":1200}}
{"tool":"invoke_menu","arguments":{"command":"view.fitArtboard","params":{}}}
{"tool":"open_panel","arguments":{"panel":"swatches"}}
{"tool":"select_tool","arguments":{"tool":"selection"}}
{"tool":"press_key","arguments":{"key":"Z","mods":{"cmd":true}}}          // undo in the app (cmd = Ctrl on Windows)
{"tool":"type_text","arguments":{"text":"Hello"}}
{"tool":"pointer_gesture","arguments":{"tool":"rectangle","events":[
  {"kind":"down","x":100,"y":100},{"kind":"drag","x":200,"y":160},{"kind":"up","x":200,"y":160}]}}
{"tool":"answer_dialog","arguments":{"action":"confirm","set":[{"field":"name","value":"poster"}]}}
```

- UI-only tools (error in headless): `ui_inspect`/`inspect_ui`, `ui_screenshot`/`screenshot {window:true}`,
  `type_text`, `answer_dialog`, `open_panel`, pointer/keyboard tools, `invoke_menu` for `ui:true` commands.
- After `invoke_menu {command:"app.quit"}` or closing a dirty document, replies may be
  `{"pending":"saveChanges"}` — answer with `answer_dialog` (`action:"confirm"` saves, `"cancel"` keeps
  working) or save first with `save_file {path}` inside the agent folders.
- The live window's file access is limited to the folders `agent_folders {}` names (default
  `Documents/ArtCraft/Agents/VectorCraft`); export/save there, or ask the person to save elsewhere.

---

## 15 · Python & CLI scripting

**In-process library (MCP under the hood)** — see [scripting.md](scripting.md) and `examples/aurora-poster/build.py`:

```python
import sys; sys.path.insert(0, r"C:\Users\User\.config\opencode\skills\vectorcraft\scripts")
from vc import VectorCraft
with VectorCraft() as vc:                 # mode="live" attaches to the open window
    vc.run("file.new", {"width": 800, "height": 600, "units": "Pixels", "name": "Demo"})
    r = vc.shape("rectangle", x=60, y=60, width=300, height=180, radius=18,
                 fill="#101A4A", stroke="none", name="Card")
    t = vc.text("Hello", 80, 160, font="Montserrat", size=44, color="#F7F3EA")
    vc.run("text.setStyle", {"ids": [t["id"]], "style": "Bold"})
    vc.effect("stylize.dropShadow", ids=[r["id"]], params={"x": 0, "y": 10, "blur": 18, "opacity": 35})
    vc.preview("preview.png", max_side=800)
    vc.save("demo.vectorcraft"); vc.export("demo.png"); vc.export("demo.svg", outline_text=True)
```

**One-shot CLI batch** (no MCP session; engine command ids only — `draw_shape`/`draw_path`/`add_text` are
MCP tools and are not available here; use `shape.rectangle`, `shape.ellipse`, `text.create`, `paint.setFill`…
or steps with `paint.setFill` after each creation, which act on the new selection):

```json
{"command":"file.new","params":{"width":400,"height":300}}
{"command":"shape.rectangle","params":{"x":0,"y":0,"width":400,"height":300}}
{"command":"paint.setFill","params":{"color":"#101a4a"}}
{"command":"paint.setStroke","params":{"none":true}}
{"command":"shape.ellipse","params":{"x":110,"y":50,"width":180,"height":180}}
{"command":"paint.setFill","params":{"gradient":{"kind":"linear","angle":45,"stops":[{"offset":0,"color":"#3cf2c8"},{"offset":1,"color":"#7c5cff"}]}}}
{"command":"paint.setStroke","params":{"none":true}}
{"command":"text.create","params":{"x":24,"y":275,"text":"Hello batch","font":"Montserrat","style":"Bold","size":26,"color":"#ffffff"}}
```

```powershell
vectorcraft-cli.exe run --commands steps.json --export out.png --export out.svg
vectorcraft-cli.exe convert in.svg out.pdf --outline-text
vectorcraft-cli.exe info poster.vectorcraft
```

(PowerShell redirection `>` writes UTF-16 — prefer Python `subprocess` capture, or decode accordingly; see
[traps.md](traps.md).)

---

## 16 · Effect intent cheat sheet

| I want… | Reach for |
|---|---|
| depth / card lift | `stylize.dropShadow {x:0, y:10, blur:24, opacity:30, color:"#000000"}` |
| neon / glow accent | `stylize.outerGlow {blur:18, opacity:80, color:"#00F0FF", mode:"screen"}` |
| cut-paper / soft edge | `stylize.innerGlow {blur:6, opacity:40, color:"#ffffff", source:"edge"}` + `distort.roughen {size:1.5}` |
| blurred background blob | `blur.gaussian {radius:40..80}` on low-opacity coloured shapes |
| speed / focus | `blur.radial {method:"zoom", amount:20}` |
| rubber-stamp outline | `path.offsetPath {offset:8, joins:"round"}` + a second coloured path |
| hand-drawn charm | `distort.roughen {size:2, detail:30, points:"smooth"}` and/or `stylize.scribble` |
| print grain | `texture.grain {intensity:25, contrast:50, grainType:"soft"}` |
| risograph | halftone (`addon.color.halftone`) + `texture.grain` + `blend:"Multiply"` overlaps |
| vintage print / poster | `artistic.posterEdges` or `artistic.filmGrain` (raster, 150–300 PPI) |
| watercolor / charcoal | `artistic.watercolor`, `sketch.charcoal`, `sketch.graphicPen` |
| warped title | `warp.arc {bend:35}` / `warp.flag {bend:50}` / `warp.wave` |
| ribbon twist / pleats | `distort.zigZag {size:8, ridges:6}` |
| extruded logo / 3D text | `threeD.extrude {depth:40, bevel:"classic", lightIntensity:80}` after outlining text |
| editable halftone photo | `addon.color.halftone {frequency:24, angle:45, color:"#101A4A", mode:"mono"}` |
| duotone image | `addon.color.duotone {tones:[{color:"#0A0F2E"},{color:"#FF5DA2"}]}` |
| trim marks | `object.createTrimMarks {style:"roman"}` or `apply_effect cropMarks` |
