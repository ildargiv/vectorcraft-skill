# `stroke` — 17 commands

[← command index](../commands-index.md)

## `stroke.arrowheads.edit` — Edit Arrowheads

currently disabled

````text
{} open the arrowheads file (a native document next to the preferences; created first with one example head when it is missing). Each symbol in it is one custom arrowhead named after the symbol: it points right, its registration point is the tip, and its height is drawn as wide as the built-in heads; its visible fills and outlined strokes make the head. Saving the file reloads the heads. Under automation read roots, a file outside them is an error, and nothing is made or opened → {path, created: whether the file was made now}
````

## `stroke.arrowheads.list` — Arrowheads

````text
{} → {arrowheads: [{name (stroke.set `startArrow`/`endArrow` as {custom: name}), reach, halfWidth (in head weights)}], file: the arrowheads file's path or null (no file here, as on the web, or the file is outside the automation read roots), skipped: [{name, reason}] symbols of the file that are not heads, error: why the file could not be read (naming the file by its file name outside the read roots), or null} the custom arrowheads, listed after the built-in ones in the Stroke panel's arrowhead menus
````

## `stroke.arrowheads.reload` — Reload Arrowheads

currently disabled

````text
{} read the arrowheads file again (a save of it from VectorCraft does this already; under automation read roots, a file outside them is an error and is not read) → {count, skipped: [{name, reason}]}
````

## `stroke.set` — Stroke Options

currently disabled · menu: Window › Stroke

````text
{weight?: pt, cap?: butt|round|square, join?: miter|round|bevel, miterLimit?, align?: center|inside|outside, dash?: [d,g,…]|null (a 0 dash with a round or projecting cap draws dots or squares; a new pattern keeps the current offset and alignment), dashOffset? (exact dashes only), alignDashes?: bool (true: dashes fitted to corners and path ends, every run between them holding whole periods with a dash centred on each corner and end; false, the default for a new pattern: exact lengths), startArrow?, endArrow?: Arrow|NotchedArrow|ArrowOpen|LineArrow|Barbed|Concave|DoubleArrow|HalfArrowLeft|HalfArrowRight|Chevron|Feather|Swallowtail|Triangle|TriangleOpen|TriangleReverse|TriangleBar|Kite|Leaf|Drop|Circle|CircleOpen|HalfCircle|Oval|Target|Square|SquareOpen|Tag|TagOpen|Diamond|DiamondOpen|Hexagon|HexagonOpen|Star|Cross|Plus|Bar|DoubleBar|DotOnBar|Slash|DoubleSlash|Bracket|Fork|null|{custom: name} (a custom arrowhead of the arrowheads file, stroke.arrowheads.list)|{Custom: {name, path, stop?}} (a custom head with its art, as document.inspect reports one; stop: where the stroke ends under the head, in head units back from the tip, 0..64 (otherwise, or without one, halfway along the head); refused when the path fills no area, parts thinner than a millionth of a head unit counting as none, or has more than 4096 anchors, more than 4096 subpaths or a point more than 64 head units from the tip) (HalfArrowLeft/Right: one barb, left or right of the direction the head points), arrowAlign?: "extend" (tip past the end point, default)|"tip" (tip on the end point; the stroke is shortened), profile?: "uniform"|"lens"|"taperStart"|"taperEnd"|"pinch"|"teardrop"|"wave"|a saved profile's name (stroke.widthProfile.list), widthPoints?, gradientMode? (as document.inspect reports them in strokeOptions, so those read back unchanged; ignored here: a custom profile is set with the Width tool, gradientMode with paint.editGradient), item?: stroke item index|null (omitted: the Appearance panel's active item if it is a stroke, else the top stroke, created when missing: a selected or given group's or layer's own (a layer targeted in the Layers panel stands for its art) when it has one and `target` is not "contents", else that of each object in it; for an object in a compound path or compound shape, the outermost compound's), ids?|id?, objectOnly?: bool (requires ids or id; keeps new-art paint, the active proxy and remembered colors), defaultsOnly?: bool, target?: "object"|"contents", aligned?: bool (index and item are rows of the stack of the first of ids, else of the first selected object's reference stack (see docs/mcp.md for compound members and Contents edits): each other target edits its equal one, as the Appearance panel does for a mixed selection; with the art of a graph design in a series given first, rows of the art's stack: docs/mcp.md)} Without a stroke item, type takes weight, cap, join, miterLimit, align (around its glyph outlines; the type stays live) and the dash options as its characters' stroke (every run; text.setRangeStyle `strokeOptions` styles a range), and images and symbol instances (also in groups) are left alone; a Live Paint group takes them on its edges only. With nothing selected (and no ids) they set up the next object drawn (appearance.newArt; weight always does). On a path directly in a graph series, the graph also stores a weight it changes on the topmost visible stroke (docs/mcp.md); on a graph label's stroke row, the graph stores the label's topmost visible fill and stroke rows for every label of its kind, and on its characters the stroke options they take; on a graph's axis line, tick mark or radar ring, the graph stores the paint, weight, opacity and blend mode of its topmost visible fill and stroke rows that the edit changes, and the weight it writes to the topmost visible stroke, for every line of its kind, and not its caps, joins, dashes, alignment or arrowheads. While the Live Paint Bucket is the active tool and no ids, id or item are given (a null ids or id counts as none), or `defaultsOnly: true` is given (refused with ids, id or item), only the stroke for new art changes (the bucket paints edges with its color and weight) → {objects: how many objects took the stroke options}
````

## `stroke.setAdvanced` — Stroke Options

currently disabled

````text
{arrowScale?: [start %, end %], swapArrows?: bool, flipProfile?: "along"|"across", brush?: name|null, item?: stroke item index|null, aligned?: bool (as stroke.set), ids?|id?, defaultsOnly?: bool (as stroke.set; refused with brush), target?: "object"|"contents"} Stroke panel extras (selected type paths without ids or id edit their own stroke rows, as stroke.set; with nothing selected, all but brush set up the next object drawn, and so while the Live Paint Bucket is the active tool, or with `defaultsOnly: true`, and no ids, id, item or brush are given, saved steps counting a null ids or id as none; without item, a group's or layer's own stroke takes them when it has one and `target` is not "contents", as stroke.set, except with brush, which goes to the objects in it; a Live Paint group's edges take them and its faces are left alone)
````

## `stroke.weightDown` — Stroke Weight Down

shortcut `Cmd+Alt+,` · currently disabled

````text
{ids?|id?, defaultsOnly?: bool (as stroke.set)} lower each selected stroke's weight by one step, as stroke.weightUp raises it, down to a quarter unit (a thinner weight is kept) → {objects}
````

## `stroke.weightUp` — Stroke Weight Up

shortcut `Cmd+Alt+.` · currently disabled

````text
{ids?|id?, defaultsOnly?: bool (as stroke.set)} raise each selected stroke's weight by one step of Units › Stroke (a quarter unit below one unit, then whole units; up to 1000 pt), each from its own weight: the selected objects' active or top stroke (a group's or layer's own when it has one, as stroke.set), type's stroked characters; objects without a stroke, and a Live Paint group's faces, are left alone. With nothing selected (and no ids), the weight of the next object drawn, and so while the Live Paint Bucket is the active tool and no ids or id are given (a null one counts as none), or `defaultsOnly: true` is given. On a path directly in a graph series, the graph also stores the new weight of the topmost visible stroke, and on a graph label the new weight of its characters' stroke or its stroke row for every label of its kind, and on a graph's axis line, tick mark or radar ring its rows for every line of its kind (docs/mcp.md) → {objects}
````

## `stroke.widthPoint.copy` — Copy Width Point

currently disabled

````text
{id, index: the width point to copy, t: 0..1 where the copy goes} → {index} (Alt-drag with the Width tool). Landing on another point makes a discontinuous point, as a stroke.widthPoint.set move does
````

## `stroke.widthPoint.remove` — Delete Width Point

currently disabled

````text
{id, index | indices: [..]} remove width points (removing the last one leaves a uniform stroke). On a stroke whose subpaths are all closed, removing the point at t 0 or 1 while their widths match sets both to the stroke's weight
````

## `stroke.widthPoint.set` — Width Point

currently disabled

````text
{id, t: 0..1 (fraction of the path length), left, right: side widths in pt, index?: width point to edit or move, adjustAdjoining?: bool (the nearest points either side change their widths in proportion, using the sampled widths for a new point), outIndex?, outLeft, outRight: the outgoing half of the discontinuous point whose incoming half is index, single?: "incoming" | "outgoing"} → {index}. Without index a point already at t is replaced; a point moved onto another one's t joins it as a discontinuous point (on the side it came from), so the width steps there. With outIndex both halves change in one step and keep their place (t must be theirs); adjustAdjoining then changes the nearest point before from the incoming half and the nearest point after from the outgoing half. single keeps only that half's widths, leaving one continuous point. Creates a uniform profile first if needed. On a stroke whose subpaths are all closed, a width set on either of the matching points at t 0 and 1 sets both. A new point at t 0 or 1 also sets both when they match. When editing a matched seam, adjustAdjoining adjusts each adjoining point once. When editing one adjoining point, adjustAdjoining adjusts the matched seam once. Non-finite width factors are an error.
````

## `stroke.widthProfile.add` — Add to Profiles

currently disabled

````text
{name?} save the selected stroke's variable width to the Profile list (kept with the preferences) under `name` (default "Width Profile N"; unique, not a built-in's) → {name}
````

## `stroke.widthProfile.delete` — Delete Profile

currently disabled

````text
{name?} remove a saved profile from the Profile list (default: the selected stroke's); built-in profiles can't be deleted, and strokes keep their widths → {deleted}
````

## `stroke.widthProfile.list` — Width Profiles

````text
{} → {profiles: [{id (stroke.set `profile`), label, builtIn, points: [[t, left, right]…]}], current: the selected stroke's profile id or name (nothing selected: the next object drawn's), "custom" when it isn't listed, null without a stroke}
````

## `stroke.widthProfile.move` — Move Width Profile

````text
{name: a profile's id or label (stroke.widthProfile.list; not Uniform, which stays first), to: its new place among the profiles after Uniform (0 = right after Uniform)} reorder the Profile list (kept with the preferences) → {order: the ids after Uniform}
````

## `stroke.widthProfile.rename` — Rename Profile

currently disabled

````text
{name: a saved profile's name, to: its new name (trimmed; unique, not a built-in's, and not its current name; a change of case alone is allowed)} rename a saved profile in its place in the Profile list (kept with the preferences, no undo step); built-in profiles can't be renamed, and strokes keep their widths → {name}
````

## `stroke.widthProfile.reset` — Reset Profiles

currently disabled

````text
{} remove every saved profile, leaving the built-ins in their first order → {removed: count}
````

## `stroke.widthProfile.set` — Width Profile

currently disabled

````text
{ids?|id?, points: [[t, left, right]…] (width factors, 1 = the stroke weight) | null = uniform} Selected type paths without ids or id edit their active or top stroke row; explicit item and aligned parameters are not accepted.
````
