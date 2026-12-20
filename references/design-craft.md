# Design craft — the art-direction brain behind the VectorCraft skill

VectorCraft gives you the hands: 1 719 commands, 134 live effects, real vector geometry, type, colour,
gradients, patterns, graphs, 24 export formats. This file gives you the **taste, process and judgement**
that turn commands into design people remember. Read it before any open-ended creative brief; skim the
checklist on every revision.

> One-line philosophy: **decide the idea before you draw, draw fewer things better, then look at the
> result again and again until the weakest element is gone.**

---

## 1. Art direction first — the design manifesto

Before creating a document, write (for yourself or the user) 4–6 sentences that commit to a point of
view. This is borrowed from the strongest competitor craft skills (Anthropic's `canvas-design`,
`oil-ui`, `huashu-design`, `logo-design-skill`) because it is the single biggest quality differentiator
between "AI slop" and work that feels authored.

Template:

1. **Subject & promise** — what is this piece, for whom, and what should the viewer feel or do in 3 seconds?
2. **Conceptual hook** — the one idea/metaphor/visual tension the piece is built on (e.g. "aurora as a ribbon
   of sound", "a logo that is also a mountain ridge", "data as a city skyline"). Never say it literally if a
   visual metaphor is stronger.
3. **Visual system** — palette (named hex values), type pairing, shape language, texture/motion, grid.
4. **North star** — one concrete reference quality to aim for ("a printed festival poster pinned on a wet
   Reykjavík wall", "a Stripe-quality icon set"), not a vague adjective.
5. **Deliberate restraint** — what you will *not* use (no lens flares, max 3 colours, no more than 2 type families…).

For **open-ended creative briefs** ("make me something beautiful", "a poster for my fantasy world"):

- Generate **6 quick candidates** on one multi-artboard document (one artboard each, blockout fidelity),
  each from a genuinely different direction. Render the sheet, pick the **3 strongest**, develop those, then
  commit to **1 hero** (plus variants if useful). For logos use the stricter protocol in §9.
- For **literal briefs** (layout, dimensions, copy), skip exploration and go straight to craft.

**When to ask the user vs decide.** Decide everything that is a craft choice (typeface, palette, layout).
Ask only when the answer changes the deliverable and cannot be inferred: brand colours, mandatory copy,
exact dimensions, language, file format. If the user is not available, state your assumption in one line
and proceed; deliver a result, not a questionnaire.

---

## 2. Visual hierarchy and composition

**The eye must know where to go first, second, third.** Before decoration, establish three visual levels:

| Level | Typical share of attention | How you create it (pick 1–2, not all) |
|---|---|---|
| Primary (focal point) | ~60 % | Size, isolation/negative space, highest contrast, saturated accent on muted field, a face/gaze, a break in pattern |
| Secondary (headline / supporting shape) | ~30 % | Medium scale, tonal step, alignment with the primary, grouping |
| Tertiary (details, captions, texture) | ~10 % | Small scale, low contrast, repeated rhythm, generous tracking |

**Layout rules that always pay off**

- **Margins & containment** — nothing accidentally touches an edge. Use a consistent margin (e.g. 6–8 % of the
  short side on posters/social; 12-column grid with gutters on editorial). Deliberate full-bleed backgrounds
  are fine, *text* must respect safe zones.
- **One alignment spine.** Left-align most text on one vertical line; let the eye use it. Break alignment
  only for a deliberate tension (e.g. one right-aligned date block).
- **Negative space is an element.** 40–60 % of quiet field is normal for premium work. When a layout feels
  weak, try *removing* an element before adding one.
- **Balance** — symmetric = stable/classical/trust; asymmetric = dynamic/editorial/modern. An asymmetric
  layout needs a counterweight: a small dark/bright anchor opposite the heavy mass.
- **Depth layers** — back (sky/gradient/field) → middle (big shapes/mountains/panels) → subject (focus) →
  atmosphere (glow, haze, shadows, grain) → type. Build in this order; it also gives clean layers.
- **Scale contrast** — make big things *really* huge (headline spanning 80–90 % of the width) and small
  things small. Timid medium sizes look amateur. Extreme scale contrast is the fastest route to a
  professional look.
- **Grid** — place elements on a grid (8-pt spacing, columns) then apply optical corrections. Mathematical
  centring rarely looks centred: circular/play-triangle shapes need nudging toward their visual weight.
- **Rhythm & repetition** — repeat an element (stars, ticks, lines, dots) with variation in size/intensity; a
  pattern with zero variation looks mechanical.
- **Corners & eye path** — on posters/social, the Z-pattern (top-left → top-right → bottom-left → bottom-right)
  or F-pattern for text-heavy pieces. Put brand/eyebrow top-left, date/CTA bottom.
- **Consistency** — same corner radii, stroke weights, spacing steps, opacity values across the piece. Set
  design tokens (palette, spacing, type scale) before building and reuse them.

---

## 3. Colour

**Value first, hue second.** Squint (or render a 200 px thumbnail): if the composition still reads as
light/mid/dark masses with clear hierarchy, the colour will work.

- **60-30-10** — dominant field (~60 %), secondary mass (~30 %), accent (~10 %). One accent colour used
  sparingly hits harder than five used everywhere.
- **Dark scenes** — avoid pure `#000000`. Use a deep hue (navy `#0b1030`, aubergine `#1b0f2e`) and step toward
  a lighter, slightly warmer or more saturated hue toward the light source. This is the recipe behind
  premium "aurora / night sky / fintech dark" looks.
- **Hue harmonies** — monochromatic (calm, premium), analogous (harmonious, natural), complementary (energy,
  contrast; let one dominate), split-complementary (balanced contrast), triadic (playful; mute two).
- **Saturation discipline** — large fields: saturate moderately (30–60 %); accents: full saturation; shadows:
  keep some chroma so they do not look dirty. Near-neutral greys with a hue bias (blue-grey, warm grey) feel
  designed; pure `#808080` feels default.
- **Contrast & accessibility** — body text ≥ 4.5:1 against its background, large display text ≥ 3:1, UI
  strokes/icons ≥ 3:1. When text sits over a gradient or busy art, add a subtle scrim (dark/light gradient
  layer at 20–50 % opacity) or a soft shadow — never rely on luck.
- **Gradients** — the workhorse of modern vector design:
  - *Atmosphere background*: 3–5 stops, low-chroma dark → mid → slightly lighter; linear top-to-bottom.
  - *Light ribbon / aurora*: a wide ribbon path filled with a linear gradient whose end stops are the same
    hue at opacity 0, plus a blurred (`blur.gaussian`) body at 35–60 % opacity.
  - *Glow*: radial gradient with alpha: `0 → 0.55`, `0.5 → 0.16`, `1 → 0` of a warm colour.
  - *Metal / sheen*: multi-stop light-dark-light across one axis at an angle.
  - Avoid rainbow gradients on large fields unless the style is explicitly psychedelic/Y2K.
- **Palettes you can start from** (swap one hue to make them yours):

| Mood | Field | Secondary | Accent | Highlight / text |
|---|---|---|---|---|
| Aurora night (premium event) | `#050817` → `#101A4A` | `#2B1B55` | `#3CF2C8` mint | `#7C5CFF`, `#FF5DA2`, cream `#F7F3EA` |
| Warm editorial | `#F5EFE6` | `#E7D8C9` | `#D4482E` vermilion | ink `#1F1B16`, gold `#B8893B` |
| Botanical calm | `#F2F4EF` | `#DCE5D5` | `#2F6B4F` | ink `#1C2A22`, clay `#C97B5A` |
| Tech / data trust | `#0E1726` | `#16233A` | `#4F8CFF` | cyan `#5FE1E6`, text `#E8EEF7` |
| Luxury noir | `#121212` | `#1F1B18` | `#C9A227` gold | ivory `#F4EFE6` |
| Playful pop | `#FFE45E` | `#FF6B6B` | `#3D5AFE` | ink `#161616`, mint `#3CF2C8` |
| Risograph print | `#FAF3E3` paper | `#FF4F79` pink | `#1F3A93` blue (multiply overlaps) | ink `#1A1A1A` |
| Desert sunset | `#2B1327` | `#8E2F4F` | `#FF8A3D` | sand `#F6D9B8`, cream `#FFF3E0` |
| Nordic minimal | `#FFFFFF` | `#F1F1EF` | `#1D4ED8` | ink `#111111`, grey `#6B7280` |
| Cyber neon | `#0A0A1A` | `#160B2E` | `#00F0FF` | magenta `#FF2ED2`, lime `#C6FF3D` |

- **Extract, don't guess.** On existing documents use `color.used {limit}` to list real colours before
  designing with them; use global swatches (`swatch.new`, `paint.setFill {swatch}`) so a retheme is one edit.

---

## 4. Typography

**Type carries 70 % of perceived quality.** Rules:

- **Query before you choose**: `command_run text.fontList {}` lists the 167 installed families;
  `text.fontList {family}` returns valid `styles` and variable axes. Never invent a style string.
- **Pair by contrast, not similarity**: a characterful display face (Montserrat Black, Futura Md BT,
  Bodoni Bd BT, Impact, Clarendon Blk BT, Geometr415 Blk BT) + a neutral text face (Inter, Calibri, Georgia,
  Franklin Gothic Medium). Two families max (plus a monospace: Cascadia Code / JetBrains Mono / Consolas).
- **Roles**: eyebrow/kicker (12–24 pt, all caps or small, tracking +150…+300, accent colour) → headline
  (huge, tracking −10…−40) → subhead/deck (medium, tracking +40…+120) → body (regular, tracking 0, leading
  1.35–1.5) → meta/caption (small, tracking +60…+200).
- **Size is relative** — poster headline 150–220 pt on a 1080-wide canvas; social headline 70–110 pt;
  body never below 14 pt on print, 24–34 px on 1080-wide social; minimum legible final size ~16 px.
- **Tracking (letter-spacing in 1/1000 em in `text.setStyle`)**: large display −20…−40; medium titles
  −10…0; body 0; all-caps eyebrows +120…+300. Tighten before shrinking type.
- **Leading**: display 0.95–1.15× size; body 1.35–1.5×; never cramp multi-line body text.
- **Avoid the default look**: the engine's default font/size makes every AI piece look alike. Choose
  deliberately; if using a common family, make weight, tracking and size do the work.
- **Text as art**: outline display type for logos/SVGs (`export {outlineText:true}` or `type.createOutlines`);
  text on a path (`add_text {path, mode:"onPath", pathEffect?}`); area type with wrap (`text_wrap`);
  OpenType features / variable weights (`text.setStyle {features, font, style}`).
- **Never let text overflow or collide**: `add_text` returns `overflow:true` when area/path text does not fit;
  check `doc_inspect` bounds against artboard margins; area type `fit:"autoHeight"|"shrinkText"` fixes frames.
- **Proof it**: `text.spelling.check` for copy; `document.fontCoverage` for glyph coverage of non-Latin text.
- **Line length**: 45–75 characters for body; 1–3 lines for a headline; split long headlines by meaning.

---

## 5. Shape language, iconography and detail

- **Pick a shape grammar and repeat it**: rounded (friendly), sharp (bold/technical), organic curves
  (human/natural), geometric primitives (modern/systematic), hand-drawn/rough (warm/authentic). Mixing
  grammars needs a reason.
- **Geometric primitives are the blockout**: circles, rectangles, triangles, stars, polygons, lines; drop
  shadows, glows and blurs add depth later.
- **Layering depth** — overlap shapes to create foreground/midground; use tonal steps (each layer darker
  toward the viewer on a dark scene, lighter on a light scene) rather than outlines.
- **Texture** — use sparingly and at low intensity: grain (`texture.grain`), roughen edges
  (`distort.roughen`), inner glow for cut-paper, soft noise overlays. One texture per piece.
- **Icons** (see §9 for family rules): 2 px strokes on a 24 px grid, rounded joins/caps, consistent corner
  radius, 2 px safe padding, optically balanced optical weight, tested at 16 px filled-black.
- **Illustration built from vectors**: reduce to 3–5 tonal values, use big simple silhouettes, add
  gradients inside shapes for volume, keep light direction consistent (one direction for every highlight and
  shadow). Detail is clustered at focal points and absent elsewhere.

---

## 6. Style directions (pick one, execute fully)

| Style | Visual recipe in VectorCraft |
|---|---|
| **Swiss / International** | Strict grid; white/off-white field; 1–2 type sizes, left-aligned Helvetica-like (Inter/Franklin Gothic); one red/blue accent block; geometric shapes; no effects except flat colour; generous space |
| **Minimal luxury / editorial** | Dark or ivory field; serif display (Bodoni Bd BT, Georgia, Garamond); thin hairlines; gold/warm accent; small tracked caps; large negative space; subtle radial glow |
| **Neo-geo / Bauhaus** | Primary-ish palette; circles, half-circles, triangles, thick lines; overlapping transparency; bold geometric type (Futura Md BT, Geometr415) |
| **Brutalist** | Oversized type bleeding off edges; monochrome + one acid accent; raw grids/table lines; no gradients; asymmetric |
| **Retro futurism / space** | Deep navy-violet gradients; sun disc with horizontal cut lines; chrome/synthwave grid floor; Orbitron-like geometric type (Montserrat/Futura); glow, grain |
| **Art Deco** | Symmetry; fan/sunburst motifs, stepped frames, gold on deep green/black; high-contrast serif or tracked caps; ornamental lines |
| **Risograph / print** | Paper cream field; 2–3 spot colours at multiply blend (`object.setProps {blend}`); `distort.roughen` + `texture.grain`; misregistration-style offset shapes |
| **Japanese minimal / Ma** | Asymmetric balance; huge empty space; one accent disc or line; restrained palette (ink, vermilion, paper); vertical type option (`vertical:true`); sans or Mincho |
| **Psychedelic / 70s** | Saturated analogous gradients; wavy ribbons (`warp.wave`, `distort.zigZag`); bubbly rounded shapes; heavy display type; concentric rings |
| **Technical / data** | Monospace labels (Cascadia Code, JetBrains Mono); thin grids, crosshairs, coordinates; restrained palette; charts (`create_graph`); annotation lines |
| **Organic / botanical** | Muted earth palette; leaf/blob shapes from Bézier `draw_path`; soft shadows; rounded serif/neutral sans; flowing curves |
| **Flat illustration** | 3–5 flat colours, no gradients; simplified geometric characters/objects; subtle texture optional |
| **Isometric / 3D** | 30° grid; extruded shapes (`threeD.extrude`/`threeD.revolve`) or hand-built iso faces in 3 tones; cool background, warm highlight |
| **Cyberpunk / neon** | Near-black blue-violet; neon cyan/magenta/lime; `stylize.outerGlow` on lines/type; scanline or grid overlays; glitch slivers |
| **Y2K / acid** | Chrome-like gradients, blobs, stars/sparkles, stretched type (`transform {scaleX}`), metallic lilac/lime/silver |
| **Cut-paper / collage** | Layered rounded shapes with `stylize.dropShadow` (soft, tinted) and subtle `distort.roughen`; warm flat palette |
| **Monoline luxury** | Thin consistent strokes on dark field; geometric marks; metallic gradient on key strokes; lots of space |

Decide the style in the manifesto, then make **every** element obey it. Mixed styles read as mistakes.

---

## 7. Posters, social, print and screen — format craft

- **Poster / key visual**: one focal image/metaphor (60–70 % of attention), tiny eyebrow, huge headline,
  short deck, date/place/CTA at the bottom, one accent detail. Safe margin 6–8 %. Works as a thumbnail.
- **Social squares (1:1)** and **story (9:16)**: keep text inside central-safe zones; 9:16 needs bigger type
  and more vertical rhythm; export at scale 1 with 1080 px width (or 2× for crispness).
- **Presentations (16:9)**: one idea per slide; 28–40 pt minimum body; consistent header/eyebrow/pageno
  positions on every artboard.
- **Print (PDF/EPS/CMYK)**: set `colorMode:"cmyk"`, add 3 mm bleed (≈8.5 pt), keep text ≥ 14 pt, ensure
  raster effects `rasterEffectsPpi` ≥ 300, run `document.preflight {output:"pdf"|"print", minPpi:300}`, export
  PDF with all artboards. Convert brand spot colours through swatches if needed.
- **Web/SVG**: `outlineText:true` for logo/hero SVG (no font dependency), keep live text for accessible
  documents; optimise PNG/JPG size via `options.quality`.
- **Thumbnail test**: `render_preview {max_side: 200}` — if it still reads clearly and feels balanced, the
  hierarchy is strong.

---

## 8. Data, diagrams and information design

- **One message per chart**: title states the insight ("Latency fell 40 % after the rewrite"), not the metric
  name. Remove gridlines/chartjunk; label data directly instead of legends where possible.
- **Chart choice**: comparison → bars; trend → line; composition → stacked bar or (≤4 parts) donut; flow →
  diagram with arrows (`stroke.set {endArrow}`); hierarchy → tree; process → numbered steps.
- **Use `create_graph`** for real graphs (column, bar, line, pie, area, scatter…; pass `csv` or
  `series`/`categories`/`rows`) and restyle with `graph.design`, `graph.setType`, `graph.setData`.
- **Diagrams**: build on a grid; align nodes with `object.align` / `object.distributeSpacing`; consistent
  node radius, stroke and arrowheads; start at top-left and flow downward/rightward.
- **Colour in charts**: one accent for the point being made, everything else in neutral steps; colour-blind
  safe pairs (blue/orange) over red/green.

---

## 9. Brands, logos and icon systems

**Logo process** (distilled from the best competitor: `kaankiziltug/logo-design-skill`):

1. **Brief** — name, category, audience, personality, 3–5 keywords, mandatory elements, what to avoid.
2. **Category study** — list the clichés everyone uses in this category and *deliberately avoid the top ones*.
   Make a word map: literal, metaphorical, structural, linguistic (letters/initials) directions.
3. **One-liners** — write 8–12 concept one-liners; pick the **3 strongest and most different**.
4. **Build black-first** — draw each concept in pure black on white on its own artboard (grid: 500×500 pt,
   mark inside a 360 pt live area). No colour, no gradients yet: if the shape does not work in black, colour
   will not save it. Use `draw_shape`/`draw_path`/`pathfinder`/`path.offsetPath`/`distort.roughen`.
5. **Test & refine loop** (at least 2 rounds): render; check at **16 px** (`render_preview` or
   `export {selection:true}` of the mark), **one-colour**, **reversed on dark**, **squint/thumbnail**,
   **mirrored**, **on a busy background**, and next to competitor marks ("shelf test"). Correct optical
   weight, gap sizes at junctions, curves flatter than geometry, baseline of wordmark vs mark height.
6. **Checkpoint** — show the 3 concepts with a short recommendation and stop for the user's choice (or pick
   the strongest yourself and present the other two as explored alternates). Do not skip to a full kit unasked.
7. **Kit** — chosen mark in full colour (primary, secondary, gradient/accent), horizontal & stacked lockups,
   clear-space rule, favicon/app icon on a tile, and 1 page of do/don't guidelines. Export SVG (outlined),
   PNG tiles, PDF brand sheet.

**Icon set process**:

- Grid 24×24 pt per icon, own artboard each (e.g. `icon / <name>`), live area 20×20 (2 pt padding).
- Use a consistent stroke (typically 2 pt, round caps/joins) or consistent filled geometry — never mix.
- Shared corner radius, shared optical overshoot for circles (+0.5–1 pt beyond geometric size).
- Build the first 3 icons slowly as templates; rest in `command_batch` with the same parameters.
- Render a contact sheet; compare visual weight side by side; fix outliers; export each icon as SVG and a
  sprites sheet PNG.

**Wordmarks**: adjust tracking before drawing letters; `type.createOutlines` + `object.pathfinder.unite` to merge
touching letters into one shape; keep live text version too.

---

## 10. The looking loop — how to verify quality like a director

You cannot judge what you have not looked at. `render_preview`, `screenshot` and `export` are your eyes —
**call them after every significant stage and actually inspect the returned image** (not just the JSON).

**Critique rubric** (score 1–5 each, write it down; pass ≥ 4 on all, ≥ 5 on the starred ones for hero work):

| Criterion | Question |
|---|---|
| ★ Hierarchy | Can I name primary / secondary / tertiary in 2 seconds? Does the thumbnail still read? |
| ★ Brief fit | Does it show the required content, format and tone? |
| Composition | Balanced? Deliberate margins, alignment, negative space? Anything colliding or cramped? |
| Contrast | Text legible over every background? Values distinct in squint test? |
| Colour | Coherent palette? 60-30-10? Accent used sparingly? Any muddy or clashing area? |
| Typography | Right faces, consistent roles, sensible tracking/leading, no widows/orphans, no overflow? |
| Craft | Consistent radii/strokes/spacing? No stray points, no cut-off strokes, clean joints, aligned to grid? |
| Originality | Could this be any template? Is there one distinctive, memorable move? |
| Restraint | Is anything unnecessary? What can be removed? |

**Iteration discipline**:

- Fix the **lowest-scoring criterion first**, one focused change per round, then re-render.
- **Refine, don't add.** The final pass is *subtractive*: remove the weakest element, soften a competing
  colour, straighten an alignment, equalise spacing.
- **"The second edit is part of the workflow"**: when editing existing art, keep object ids stable (use
  `document.find` and update objects in place with `object.setProps`, `transform`, `paint.setFill`, …), do
  not rebuild from scratch, and tell the user what changed.
- Stop when three consecutive looks reveal no 5 → 4 issue, or when all rubric scores pass. Never ship the
  first render of any hero piece.

**Common failure modes to hunt for:**

- Text floating over a busy area with weak contrast; text colliding with a decorative shape (moon behind title).
- Everything centred and same-weight → no hierarchy.
- Default-looking Arial/Regular at medium size everywhere.
- Too many colours, radii, shadows or effects competing.
- Detail lost at thumbnail; elements touching edges; inconsistent margins between artboards.
- Gradients with grey dead zones (interpolate in the bright/dominant hue).
- Emoji-style or clip-art illustration where a custom geometric metaphor would be stronger.

---

## 11. Design tokens & governance (for multi-step or multi-artboard work)

Before building, define and reuse:

```text
PALETTE   ink #050817 · field #101A4A · violet #2B1B55 · mint #3CF2C8 · magenta #FF5DA2 · cream #F7F3EA
TYPE      display Montserrat Black / tracking -30 · deck Montserrat Medium / tracking +120
          body Inter Regular 22/34 · eyebrow Montserrat SemiBold 24 / tracking +300
SPACING   8 pt base step · margin 76 pt on 1080×1350 · gutter 24 pt
RADII     0 (sharp geometric) · 12 pt (cards) · full (pills)
LAYERS    bg → shapes → atmosphere → subject → type → accents
```

- Create global swatches (`swatch.new {name, color}`), then paint with `{swatch:"name"}`. A later palette
  change is then 1–3 `swatch.edit` calls.
- Use layers (`layer.new {name, color}`) for every stage, name every significant object (`name`), and
  group with intent (`object.group`). Named layers make `doc_inspect`, later edits and multi-artboard
  exports easy.
- For long projects keep a `DESIGN.md` next to the output (palette, type, decisions, what changed) — the
  convention that makes AI design work auditable and iterative.

---

## 12. Quick self-check before delivering

- [ ] Manifesto / concept exists; style direction executed consistently.
- [ ] Rendered the final artboards and looked at them (full size + 200 px thumbnail).
- [ ] Hierarchy, margins, alignment, spacing checked; nothing overlaps text accidentally.
- [ ] Type: installed family + valid style, consistent roles, tracking/leading, no overflow, spelling checked.
- [ ] Colour: ≤ 3 main colours + accent, contrast on text OK, gradients clean.
- [ ] Craft: radii/strokes/spacing consistent, layer/object names sensible.
- [ ] Deliverables: native `.vectorcraft` saved + correct export formats/sizes; SVG with outlined text for
      logos; print preflight passed when printing.
- [ ] Report to user: what was made, file paths, fonts used, anything intentional/unfinished.
