# `object` — 170 commands

[← command index](../commands-index.md)

## `object.align` — Align

currently disabled · menu: Window › Align

````text
{horizontal?: "left"|"center"|"right", vertical?: "top"|"center"|"bottom", to?: "selection"|"artboard"|"key"|"auto" ("auto": resolve at each call from the current selection: the key object, key anchor or key guide while set, else the artboard for exactly one selected object without selected anchors, else the selection; default: the key object when the selection has one, select.key, else the selection; a key guide, select.key {guide}, stays put and the objects line up on its line: a vertical guide sets where left, center and right go and vertical alignment leaves them, a horizontal one the other way round; aligning to the key, the other selected ruler guides move too: a vertical guide to the key's left edge, center or right edge, a horizontal one to its top, center or bottom; aligning to the artboard moves selected guides to its edges too (#3463), and with only guides selected aligning to the selection moves them to their collective bounds), artboard?: index (0-based; with to: "artboard", or "auto" choosing the artboard, the artboard to align to; the app passes the active one; default: the artboard under the center of the selection, else the first), bounds?: "preview"|"geometric" (default: the Use Preview Bounds preference; preview bounds take in strokes, geometry effects and projected 3D art), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles)} With anchor points selected (Direct Selection), the points align instead: to their own bounds, to the artboard (#1180), or, aligning to the key, to the key object's edges or center, or to the key anchor (select.key {id, anchor}); the key object or key anchor stays put, the key object with all its points; pixel snapping can move a key anchor when alignment makes its segment horizontal or vertical. Align by Optical Center (prefs alignOpticalCenters) uses painted outlines and glyphs for object centers, with bounds centers as fallback. A closed stroke-only shape with a brush uses its enclosed area when the stroke draws and falls back to its bounds center when the stroke leaves no paint. Calligraphic and bristle brushes and unresolved brush names use the stroke paint, and art, scatter, and pattern brushes use their artwork's paint. In preview mode, geometry-changing and projected 3D effects fall back to the preview bounds center. When Align to Glyph Bounds is enabled for the selected point or area text, the fallback uses its original glyph ink bounds if the text has ink, including the character stroke outset in preview mode. Align to Selection weights the centers by outline or bounds area when any outline is usable. If every object falls back, Align to Selection uses the center of the collective bounds. Align to Artboard and Align to Key Object use the center of their target
````

## `object.arrange.bringForward` — Bring Forward

shortcut `Cmd+]` · currently disabled · menu: Object › Arrange

````text
{ids?: [id…] (selected first; default: the selection)}
````

## `object.arrange.bringToFront` — Bring to Front

shortcut `Cmd+Shift+]` · currently disabled · menu: Object › Arrange

````text
{ids?: [id…] (selected first; default: the selection)}
````

## `object.arrange.sendBackward` — Send Backward

shortcut `Cmd+[` · currently disabled · menu: Object › Arrange

````text
{ids?: [id…] (selected first; default: the selection)}
````

## `object.arrange.sendToBack` — Send to Back

shortcut `Cmd+Shift+[` · currently disabled · menu: Object › Arrange

````text
{ids?: [id…] (selected first; default: the selection)}
````

## `object.arrange.sendToCurrentLayer` — Send to Current Layer

currently disabled · menu: Object › Arrange

````text
{ids?: [id…] (selected first; default: the selection)}
````

## `object.blend.createSpine` — Create Spine

````text
{mode?: auto|always|never} the Blend panel's Create Spine: whether new blends get a spine (auto and always: the straight lines between the key centers, as before; never: no spine to show, edit, reverse or release, and no easing, until Replace Spine gives one); with no `mode`, reads it; blends already made keep theirs (a tool setting kept with the preferences, not an undo step) → {mode}
````

## `object.blend.expand` — Expand

currently disabled · menu: Object › Blend

````text
{} replace the selected blends by groups of their keys and steps, each keeping the blend's id, name, transparency (knockout and isolation included), opacity mask and appearance; a step of one subpath is a plain path, also between compound paths → {ids}
````

## `object.blend.info` — Blend Info

````text
{} the options of the first selected blend, else those new blends start with → {target: blend|defaults, id?, spacing: smooth|steps|distance, steps, distance, orientation: page|path, easingType?: easeIn|easeOut|easeInOut|easeOutIn, ramp?: pct, colorShift?: pct, keys?: [ids], starts?: [anchor|null], hasSpine?: false for a blend made without a spine (no `spine` then), spine?: {anchors: [{x, y, in: [x, y], out: [x, y]}], closed, keyAnchors: [anchor each key sits on] | null (keys spread evenly: a spine from Replace Spine), explicit: false for the straight lines between the key centres}}
````

## `object.blend.make` — Make…

shortcut `Cmd+Alt+B` · currently disabled · menu: Object › Blend

````text
{ids?, steps?: n | distance?: pt | smooth?: bool, orientation?: page|path (default: the Blend Options set with nothing selected, else smooth colour and page), starts?: [anchor index | null, …] (per object of `ids`, else of the selection in paint order: the anchor the blend starts from, counted through the object's subpaths, a compound path's members and a group's paths in order, and an error past the last one or at an interior open anchor; a closed subpath starts there, and an open path's last anchor runs it the other way. A start anchor makes rectangles blend anchor by anchor.), spacing?: smooth|steps|distance (with value), value?: n, easingType?: easeIn|easeOut|easeInOut|easeOutIn, ramp?: pct (0..100), colorShift?: pct (-100..100; 0: even), createSpine?: auto|always|never (default: the mode object.blend.createSpine sets; never: a blend without a spine, which takes no easing)} blend the selected objects (paint order) into a live blend; a blend among them takes the others in as more key objects (keeping its options, name, transparency and whether it has a spine) instead of nesting; run as a command it makes the blend at once, while the menu item and its shortcut open Blend Options first (a live preview; OK makes the blend and keeps its spacing and orientation for new blends) → {id}
````

## `object.blend.options` — Blend Options…

menu: Object › Blend

````text
{id?: id, spacing?: smooth|steps|distance, value?: n, steps?: n, distance?: pt, orientation?: page|path, smooth?: bool, easingType?: easeIn|easeOut|easeInOut|easeOutIn, ramp?: pct, colorShift?: pct, starts?: [anchor index | null, …], defaults?: bool} set the options of the selected blends (or of the blend `id` alone; a hidden or locked one is an error); starts (needs `id`) gives, per key object of that blend in order, the anchor the blend starts from on it, counted as object.blend.make counts them, and null keeps that key's own (open paths require endpoints; more entries than keys, an interior open anchor, or an index past a key's last anchor is an error); easingType chooses the distribution, ramp sets its strength (0..100; 0 = even), colorShift (-100..100; 0 = even) shifts colours independently of shape/position easing (each blend keeps its own value for every option omitted; out of range is an error and changes nothing; no undo step when nothing changes); with no blend selected and no `id`, or with `defaults: true` whatever is selected (an `id` with it is an error), the options new blends start with (spacing and orientation only; a tool setting, not an undo step) → {defaults?: true}
````

## `object.blend.release` — Release

shortcut `Cmd+Alt+Shift+B` · currently disabled · menu: Object › Blend

````text
{} release the selected blends: the key objects come back and the spine (if the blend has one) stays as a path with no fill or stroke, below them; a blend with a name, opacity, blend mode, isolation, opacity mask or appearance of its own comes back as a group keeping them (and its knockout) → {ids (the keys), spines: [ids], groups: [ids]}
````

## `object.blend.replaceSpine` — Replace Spine

currently disabled · menu: Object › Blend

````text
{} use the selected path as the spine of the selected blend (the path is consumed); a blend made without a spine gets this one
````

## `object.blend.reverseFrontToBack` — Reverse Front to Back

currently disabled · menu: Object › Blend

````text
{} reverse the stacking order of the selected blends
````

## `object.blend.reverseSpine` — Reverse Spine

currently disabled · menu: Object › Blend

````text
{} reverse the order of the key objects along the spine; an error when a selected blend has no spine
````

## `object.blend.setEasing` — Blend Easing

currently disabled

````text
{id? (default: the first selected blend), easingType?: easeIn|easeOut|easeInOut|easeOutIn, ramp?: pct (0..100), colorShift?: pct (-100..100)} set one blend's easing and color shift, as the blend widgets on the canvas do; omitted ones keep their value. easingType and ramp need a blend whose steps follow a spine (a replaced or edited spine, or Align to Path); a blend made without a spine takes them once Replace Spine has given it one; out of range, a hidden or locked blend and a blend with no spine are errors. A value that changes nothing records no undo step → {id, easingType, ramp, colorShift, changed}
````

## `object.blend.spine.addAnchor` — Add Spine Point

currently disabled

````text
{id? (default: the selected blend), x, y} add a point to the blend's spine where it passes nearest (x, y) → {anchor}
````

## `object.blend.spine.convertAnchor` — Convert Anchor Point

currently disabled

````text
{id? (default: the selected blend), anchor: index, to: smooth|corner, x?, y?} convert a blend spine point: dragging a corner creates symmetric smooth handles, clicking a point with handles retracts both. Without x/y, smooth uses the neighbouring spine points
````

## `object.blend.spine.moveAnchor` — Move Spine Point

currently disabled

````text
{id? (default: the selected blend), anchor: index, x, y, with?: [index…], handle?: in|out, independent?: bool, symmetric?: bool, link?: bool} move a point of the blend's spine (its handles along), and the points `with` names by as much, or with `handle` place that handle's end at (x, y) (a smooth point keeps the other handle in line unless `independent`; `symmetric` mirrors the opposite handle about the anchor without changing its kind, except at an open end of the spine; `link` makes the point smooth with the other handle in line at its own length, a retracted one pulled out to the moved handle's length where a segment leaves the point on its side; `symmetric` and `link` need `handle`, `symmetric` cannot go with `independent`, and `link` cannot go with `independent` or `symmetric`; all default false). A key object sitting on a moved point moves with it. The first edit turns the straight spine into a path
````

## `object.blend.spine.removeAnchor` — Delete Spine Point

currently disabled

````text
{id? (default: the selected blend), anchor: index} delete a point of the blend's spine that no key object sits on
````

## `object.blend.spine.reshapeSegment` — Reshape Spine Segment

currently disabled

````text
{id? (default: the selected blend), segment: index, t: 0..1, dx, dy, perpendicular?: bool, keepAngles?: bool (default: prefs reshapeKeepsHandleAngles)} bend a segment of the blend's spine so its point at t moves by (dx, dy), as path.reshapeSegment bends a path's (perpendicular and keepAngles too): a straight spine turns into a curve (#1111)
````

## `object.clippingMask.editContents` — Edit Contents

currently disabled · menu: Object › Clipping Mask

````text
{} select the clipped art of each selected clip group, or of the nearest clip group holding a selected object; art the selection filters leave out, such as locked guides, is skipped, and an error is returned when nothing is left to select → {count}
````

## `object.clippingMask.editMask` — Edit Clipping Path

currently disabled · menu: Object › Clipping Mask

````text
{} select the clipping path of each selected clip group, or of the nearest clip group holding a selected object; a path the selection filters leave out, such as a locked guide, is skipped, and an error is returned when nothing is left to select → {count}
````

## `object.clippingMask.make` — Make

shortcut `Cmd+7` · currently disabled · menu: Object › Clipping Mask

````text
{ids?: [id…] (selected first; default: the selection)} the topmost selected object (a path, compound path, text, or plain group of those; paths, compound paths and text lose their paint, and a group keeps its own appearance while its members lose their paint) clips the others: compound holes, even-odd fills and glyph outlines clip as drawn, and a group clips where all of its visible members overlap. Paint given to a path, compound path or text clipping path later (paint commands with its id) shows: its fill behind the clipped art, its stroke over it → {id} of the clip group
````

## `object.clippingMask.release` — Release

shortcut `Cmd+Alt+7` · currently disabled · menu: Object › Clipping Mask

````text
{ids?: [id…] (selected first; default: the selection)} a selected clip group made by Make is taken apart: its members take its place and are selected along with any unrelated selected objects, the clipping path on top of the art it clipped. Other clip groups (made another way, or hidden or with transparency settings, an appearance, an opacity mask or another setting such as a text wrap of their own) become plain groups. The clipping path keeps its current paint: paths, compound paths and text have none unless painted after Make, while a group may retain its own appearance from before Make
````

## `object.compoundPath.make` — Make

shortcut `Cmd+8` · currently disabled · menu: Object › Compound Path

````text
{ids?: [id…] (selected first; default: the selection)} make one compound path of the selected paths, with the backmost object's paint and transparency (opacity, blend mode, Isolate Blending, Knockout Group, Knockout Shape and opacity mask); a selected group's transparency applies to the backmost path in it, with the two opacities multiplied
````

## `object.compoundPath.release` — Release

shortcut `Cmd+Alt+Shift+8` · currently disabled · menu: Object › Compound Path

````text
{ids?: [id…] (selected first; default: the selection)} release the selected compound paths into their paths, each with the compound path's paint and transparency (opacity, blend mode, Isolate Blending, Knockout Group, Knockout Shape and opacity mask; a path keeps its own opacity mask when the compound path has none); a path of several subpaths (an SVG `d` with several `M`s) splits into one path per subpath
````

## `object.compoundShape.expand` — Expand Compound Shape

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} the selected compound shapes (and those holding the selected objects) become the path, or compound path, of the area they draw, painted as they are, selected → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.compoundShape.make` — Make Compound Shape

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), mode?: "add"|"subtract"|"intersect"|"exclude" (default add; Alt-clicking a Shape Mode button gives its mode)} the two or more selected objects (paths, compound paths, groups, compound shapes, type, blends, envelopes) become the members of one compound shape, each with the shape mode, in their stacking order where the frontmost was: it draws as the area they make from the backmost up (open paths closed; a blend as its steps, an envelope as its distorted art, an object with a warp or other geometry effect as it draws), painted with the appearance and transparency of the topmost member in Add, Intersect or Exclude mode (with every member in Subtract, the backmost), and the members stay editable (Direct Selection, Layers panel, isolation mode) → {id, warning?: when a member is or holds a line or another open path that encloses no area once closed, and so contributes no area}
````

## `object.compoundShape.release` — Release Compound Shape

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection)} the selected compound shapes (and those holding the selected objects) become their members again, as they were before Make Compound Shape, selected → {ids}
````

## `object.compoundShape.setMode` — Shape Mode

currently disabled · menu: Window › Pathfinder

````text
{mode: "add"|"subtract"|"intersect"|"exclude", ids?: [id…] (selected first; default: the selection)} the members of compound shapes that the selected objects are or are in take the shape mode (what clicking a Shape Mode button does with members selected); the backmost member's mode doesn't change the shape → {ids}
````

## `object.convertDocumentColorMode` — Convert Document Color Mode

currently disabled

````text
{…as file.documentColorMode} same as file.documentColorMode: {mode: "cmyk"|"rgb", convert?: true, intent?, grays?} → {changed} (an alias kept for older scripts; the command palette leaves it out)
````

## `object.createObjectMosaic` — Create Object Mosaic…

currently disabled · menu: Object

````text
{columns=10, rows=10 (whole numbers, kept within 1..1000), width?, height? (new size in pt, 0.1..1000000; default the image's), percentages?: bool (width and height are percentages of the image's size, default 100), constrain?: "width"|"height"|null (Constrain Ratio: the mosaic keeps the image's proportions, the named side's size leads and the other side's is worked out from it, both growing or shrinking in proportion to keep the sizes within 0.1..1000000), useRatio?: bool|"width"|"height" (square tiles as drawn, spacing taken off: the count on the side named, or with true on the constrained side, columns by default, stays and the other is the count, 1..1000, whose tiles come closest to square), spacingX=0, spacingY=0 (pt between tiles), gray?: bool, deleteRaster?: bool} a group of rectangles colored by the selected image's average tile colors; on an image changed by Perspective Distort or Free Distort each tile is its cell placed between the image's corners, a four-sided shape, and spacing is measured at the mean length of the image's sides → {id, tiles, columns, rows}
````

## `object.createTrimMarks` — Create Trim Marks

currently disabled · menu: Object

````text
{style?: "roman"|"japanese" (default: the japaneseCropMarks preference; japanese: double lines at the trim and bleed edges plus centre marks), allArtboards?: bool (default: true when nothing is selected), offset?: pt (9, roman), length?: pt (18), bleed?: pt (8.5, japanese), weight?: pt (0.3)} trim marks stroked in [Registration] (printing on every plate) around the selection, or around every artboard, one group each, as one undo step → {id: the first group, ids}
````

## `object.cropImage` — Crop Image

currently disabled · menu: Object

````text
{rect?: [x, y, width, height] | trim?: true (to the pixels that aren't fully transparent, pixel for pixel; an image with none to cut is left as it is, trimmed: false), ppi?: number (without trim: the cropped image's resolution in pixels per inch, resampled from the cut pixels; 1 to 2400, at most the image's own, or 300 for a linked image; default the image's own; a rect over the whole image with a new ppi only resamples it)} crop the selected image (default: to the artboard it sits on); a linked image that shows its preview is an error: embed or relink it first → {id, width, height, trimmed? (with trim), warning? (without trim: the image couldn't be decoded, as object.rasterize says)}
````

## `object.distort` — Free Distort

currently disabled

````text
{corners: [[x,y]×4] (TL, TR, BR, BL), from?: [x0,y0,x1,y1] (default: selection bounds; required if exact measurement reaches its work limit), angle?: degrees (counter-clockwise; `from`, or the selection bounds, is then a box in the frame turned by it, as a rotated bounding box is; default 0), ids?} projective warp of anchors and handles; an image's four corners go exactly where the warp takes them and its pixels are drawn in perspective between them (an error, and nothing changes, when an image's corners would fold over, fall on one line, cross the warp's horizon or lie too close together for a perspective map); the corners of a type object's or symbol instance's box go exactly where the warp takes them too, and it stays type or an instance, drawn through the warp after any projection it had (the same errors, naming the object); a linked opacity mask's art is warped with its object, an unlinked one stays; each warped object's bounding box (the objects inside groups and the art of linked masks too) turns as the warp turns the art at its center (object.resetBoundingBox squares it again); corners where the box already stands change nothing and add no undo step
````

## `object.distribute` — Distribute

currently disabled · menu: Window › Align

````text
{horizontal?: "left"|"center"|"right", vertical?: "top"|"center"|"bottom", spacing?: pt (used with a key, select.key: the key object, or the key guide, select.key {guide}, stays put and the lines are placed this far apart, outward from its line, in their order on that line; 0 puts them all on its line; a key guide along the axis leaves everything where it is; not used without a key, or with anchor points selected and no key object or key anchor), to?: "selection"|"artboard"|"key" (default: the key while there is one, else the selection; "key" without spacing distributes as "selection" does, except that with anchor points selected a key object's own points stay put; with anchor points selected, with "selection" or "artboard" the key anchor is not the key and all the points are spaced as without one; not used with spacing and a key object; with a key guide, "selection" or "artboard" distributes without it as the key), artboard?: index (0-based; with to: "artboard", the artboard to distribute across; the app passes the active one; default: as object.align's), bounds?: "preview"|"geometric" (default: the Use Preview Bounds preference; preview bounds take in strokes, geometry effects and projected 3D art), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles)} space the selected objects' left edges, centers or right edges (top edges, centers or bottom edges) in their order on that line, with the selected ruler guides across the axis (vertical ones for horizontal; #1597): a guide has no size, so its edges and center are its line, and guides along the axis stay. Without spacing and a key they are spaced evenly, the first and last stay put, and fewer than three don't move; with spacing and a key, see spacing (two are enough); with to: "artboard", the first one's left (top) edge goes to the artboard's left (top) edge, the last one's right (bottom) edge goes to the artboard's right (bottom) edge, and two are enough. With anchor points selected (Direct Selection), the points are spaced evenly between the first and the last along the axis instead (#1636); with spacing and a key object or a key anchor (select.key {id, anchor}), the key stays put and the other points are placed spacing apart, outward from its line, in their order along the axis; with a key object, no spacing and to omitted or set to key, its own points stay put and the others are spaced among themselves. Negative spacing reverses the steps and can move points across the reference line or bounds. Pixel snapping can move a key anchor on a newly horizontal or vertical segment. Align by Optical Center (prefs alignOpticalCenters) uses painted outlines and glyphs for center distribution, with bounds centers as fallback. A closed stroke-only shape with a brush uses its enclosed area when the stroke draws and falls back to its bounds center when the stroke leaves no paint. Calligraphic and bristle brushes and unresolved brush names use the stroke paint, and art, scatter, and pattern brushes use their artwork's paint. In preview mode, geometry-changing and projected 3D effects fall back to the preview bounds center. When Align to Glyph Bounds is enabled for the selected point or area text, the fallback uses its original glyph ink bounds if the text has ink, including the character stroke outset in preview mode
````

## `object.distributeSpacing` — Distribute Spacing

currently disabled · menu: Window › Align

````text
{axis?: "horizontal"|"vertical" (default: "horizontal"), spacing?: pt (the key object, select.key, or the key guide, select.key {guide}, stays put and the others are spaced from it; a key guide along the axis leaves everything where it is), to?: "selection"|"artboard"|"key" (used without spacing, and with a key guide; with anchor points selected, with "selection" or "artboard" the key anchor is not the key and all the points are spaced as without one; default: the key while there is one, else the selection; "key" without spacing spaces as "selection" does, except that with anchor points selected a key object's own points stay put), artboard?: index (0-based; with to: "artboard", the artboard to space across; the app passes the active one; default: as object.align's), bounds?: "preview"|"geometric" (default: the Use Preview Bounds preference; preview bounds take in strokes, geometry effects and projected 3D art), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles)} without spacing, make the gaps between the selected objects equal, in the order of their left (top) edges, with the selected ruler guides across the axis as items with no size (#1597; guides along the axis stay): the first item's left (top) edge and the last one's right (bottom) edge stay put, or with to: "artboard" go to the artboard's left (top) and right (bottom) edges. With anchor points selected (Direct Selection), the points are spaced evenly along the axis instead, or `spacing` apart from the first (#1636), or with a key object or a key anchor (select.key {id, anchor}) `spacing` apart outward from the key anchor or the full bounds of the key object, which stays put; with a key object, no spacing and to omitted or set to key, its own points stay put and the others are spaced among themselves. Negative spacing reverses the steps and can move points across the reference line or bounds. Pixel snapping can move a key anchor on a newly horizontal or vertical segment
````

## `object.envelope.editContents` — Edit Contents

currently disabled · menu: Object › Envelope Distort

````text
{editing?: bool} toggle Edit Contents / Edit Envelope; leaving Edit Contents measures an envelope's boundsMargin again when the content's strokes reach differently than when Edit Contents began → {editing}
````

## `object.envelope.expand` — Expand

currently disabled · menu: Object › Envelope Distort

````text
{trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} replace the selected envelopes by groups of their distorted content (type outlined), keeping name, opacity, blend mode, isolation, knockout and opacity mask → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.envelope.info` — Envelope Info

currently disabled

````text
{} the selected envelope's settings, or with none selected the defaults new envelopes get → {id: n|null, type: warp|mesh|topObject, style, bend, h, v, horizontal, version (a warp's map: 1, each style as one Bézier patch; 0, the earlier map), rows, cols, fidelity, antiAlias, preserveShape: clippingMask|transparency, distortAppearance, distortLinearGradients, distortPatternFills, boundsMargin?: [top, bottom, left, right] (shares of the content's height and width, a side shorter than 1e-6 pt taking the other side's, reported only when not zero: with distortAppearance, how far the box the content maps from reaches past its geometric bounds), editing}
````

## `object.envelope.makeWithMesh` — Make with Mesh…

shortcut `Cmd+Alt+M` · currently disabled · menu: Object › Envelope Distort

````text
{ids?, rows?: 1..50 (4), cols?: 1..50 (4), columns?: as cols} envelope the selected objects with a mesh of rows × cols patches over their bounds (type measured by its glyph outlines) → {id}
````

## `object.envelope.makeWithTopObject` — Make with Top Object

shortcut `Cmd+Alt+C` · currently disabled · menu: Object › Envelope Distort

````text
{ids?} the topmost selected path becomes the envelope of the others: its outline splits into four sides at its corners, and each piece of a side takes a share of the content in proportion to its control polygon's length, and a side whose pieces are all one curve split at anchors follows that curve's parameter (type maps from its glyph outline bounds) → {id}
````

## `object.envelope.makeWithWarp` — Make with Warp…

shortcut `Cmd+Alt+Shift+W` · currently disabled · menu: Object › Envelope Distort

````text
{ids?, style?: arc|arcLower|arcUpper|arch|bulge|shellLower|shellUpper|flag|wave|fish|rise|fisheye|inflate|squeeze|twist (arc), bend?: % -100..100 (50), h?: horizontal distortion % -100..100 (0), v?: vertical distortion % (0), horizontal?: bool (true) | orientation?: horizontal|vertical, horizontalDistortion?: as h, verticalDistortion?: as v, version?: 0|1 (1: each style bends the bounds as one Bézier patch; 0: VectorCraft's earlier map)} envelope the selected objects with a warp (Envelope Options from object.envelope.options with nothing selected; type maps from its glyph outline bounds) → {id}
````

## `object.envelope.options` — Envelope Options…

currently disabled · menu: Object › Envelope Distort

````text
{fidelity?: 0..100, antiAlias?: bool, preserveShape?: clippingMask|transparency, distortAppearance?: bool, distortLinearGradients?: bool, distortPatternFills?: bool (the last two work with distortAppearance; on an envelope with boundsMargin, distortAppearance also switches the content between the box with the margins and its geometric box), style?, bend?, h?, v?, horizontal? (warp envelopes), horizontalDistortion?: as h, verticalDistortion?: as v, orientation?: horizontal|vertical, version?: 0|1 (warp envelopes' map, as makeWithWarp)} set the selected envelopes' options; with no envelope selected, the options new envelopes get (see object.envelope.info)
````

## `object.envelope.release` — Release

currently disabled · menu: Object › Envelope Distort

````text
{} release the selected envelopes into their content and their shape (a grey gradient mesh for warp and mesh envelopes, the path for a top-object envelope; the content keeps the envelope's opacity, blend mode and opacity mask) → {ids}
````

## `object.envelope.resetWithMesh` — Reset with Mesh…

currently disabled · menu: Object › Envelope Distort

````text
{rows?: 1..50, cols?: 1..50 (unset: a mesh envelope's own, else 4), maintainShape?: bool (true: the mesh follows the current envelope shape; false: a flat grid over the content, type measured by its glyph outlines), columns?: as cols} make the selected envelopes mesh envelopes, keeping their content
````

## `object.envelope.resetWithWarp` — Reset with Warp…

currently disabled · menu: Object › Envelope Distort

````text
{style?, bend?, h?, v?, horizontal? | orientation? (as makeWithWarp; unset: the envelope's current warp, else arc 50 %), horizontalDistortion?: as h, verticalDistortion?: as v, version?: as makeWithWarp (unset: a warp envelope's own, else 1)} make the selected envelopes warp envelopes, keeping their content
````

## `object.envelope.setMeshPoint` — Move Envelope Mesh Point

currently disabled

````text
{id, index, x, y, handle?: 0 right|1 left|2 down|3 up} move a point of a mesh or warp envelope (its handles follow), or with `handle` place that handle end at (x, y); a warp's points are those of its grid (4×4 patches, or 8×8 or 16×16 where 4×4 draws more than 0.1% of its diagonal away from the warp), and its first edit makes it a mesh envelope on that grid in the same undo step (a warp no such grid follows is refused: Reset with Mesh first); object.mesh.movePoint, movePoints, addLine and deletePoint edit mesh and warp envelopes too
````

## `object.exitIsolation` — Exit Isolation Mode

currently disabled

````text
{all?: bool (default false)} leave isolation mode; from an isolated sublayer, go up one level to its parent layer instead (the next call goes up again), unless all is true or the parent layer is hidden or locked; no undo step for the move up; while a symbol is edited, a group isolated in its art goes back to the symbol's layer first, with or without all; leaving an isolated Live Paint group adds the paths, compound paths and groups of them drawn in it (shown and unlocked with everything in them) to the group as livePaint.merge does, in one undo step, and leaves type, images and other objects in it as they are; object.isolate on a level outside the group does the same. Leaving a Live Paint group drawn in another isolated Live Paint group, and that group too, does this for each, innermost first, one undo step each
````

## `object.expand` — Expand…

currently disabled · menu: Object

````text
{trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry), object?: true (symbol instances without effects (their fills' and strokes' included) and not in perspective → their art, as Break Link to Symbol places it (the instances that art holds stay instances), type → outlines (its own fills and strokes on paths of its whole outline, which Fill and Stroke expand), live shapes → paths, effects baked, blends → groups of their steps, including blends inside generated steps (too many generated objects fail the entire Expand), repeats → groups of their instances, Intertwine groups → groups of their objects and of the parts drawn over the others (clip groups), gradient meshes → groups of flat-colored pieces in their place (as object.mesh.expand), envelopes → their distorted content, placed documents → editable copies of their art, as placing the file without link gives, its symbols, patterns, swatches and images joining the document), fill?: true (gradient fills → `gradient` art, pattern fills → their tiles in a clip group shaped like the object), stroke?: true (strokes → filled outlines, the stroked paths that baking effects leaves included), gradient?: "objects" (default: `steps` solid strips, concentric ellipses for radial gradients, wedges around the center for conic ones, nested squares for diamond ones) | "mesh" (a gradient mesh); both in a clip group shaped like the object (freeform gradients always become a mesh shaped like it), steps?: 1..1000 (255; a gradient that repeats or reflects gets the same whole number of them in each run, at least one, so a run starts on an object's edge; one that needs more than 256 runs across the box stays a gradient)} one undo step; a dimension whose art an option changes becomes a plain group of its art, except one selected with art it measures, directly or in groups without fills, strokes or effects of their own: its lines and label stay as they are, and if the new art no longer fits its link it stays where it was, no longer linked → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.expand.info` — Expand Options

currently disabled

````text
{} what each Expand option would change in the selection → {object, fill, stroke, gradient, appearance, symbolArt?: {fill, stroke, gradient}} (true: something to expand; gradient: a gradient fill that Fill expands (in type, on the outline Object makes of a character, or of the whole type for the type object's own fills), which Expand Gradient To applies to; appearance: appearance attributes Expand Appearance expands first, for which Object › Expand… is dimmed in the menus, as it is when object, fill and stroke are all false; symbolArt, when the selection holds symbol instances that Object expands: true when only their art holds it, which Fill and Stroke reach only with Object on)
````

## `object.expandBrush` — Expand Brush Strokes

currently disabled

````text
{ids?|id?, trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} replace brushed paths, compound paths and compound shapes (in the selection; an object in a compound stands for it, as in brush.apply) with groups of the brush art; a compound shape's art follows the outline of the area its members make, and the shape stays editable in the group when it has a fill or a stroke without a brush; visible Appearance effects on a visible, painted brushed stroke of a compound shape must be turned off or expanded with Expand Appearance first; visible painted brush rows must all be above or all below the other painting rows, preserving that order around one editable compound; interleaved paint is refused before any edit because it would require splitting that compound (hidden and unpainted rows do not affect order); a target naming a missing brush is refused before editing; replacements keep object visibility and composite each stroke row once → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.expandShape` — Expand Shape

currently disabled · menu: Object › Shape

````text
{} convert live shapes to plain paths
````

## `object.flattenTransparency` — Flatten Transparency…

currently disabled · menu: Object

````text
{preset?: "high"|"medium"|"low" or a saved preset's name (see flattener.presets.list; default medium), balance?: 0..100 (raster/vector balance; 0 rasterizes everything), lineArtPpi?: 1..2400, gradientPpi?: 1..2400 (areas only gradients and meshes reach; an image larger than 64 Mpx or 32,768 px a side is made at a lower resolution), textToOutlines?, strokesToOutlines?, clipComplexRegions? (clip images to the region outlines, else rectangles), antiAlias?, preserveAlpha? (composite over nothing instead of white), preserveOverprints? (areas showing one paint keep its colour and overprint; false clears overprints), options?: {the same keys}, ids?|id?, trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} overlapping transparent objects become one group of flat-colour regions (CMYK colours composited ink by ink in CMYK documents), regions where one non-dithered linear or radial gradient is the only art without a flat color can stay gradient-filled (up to 256 stops within 1/255 at sample points, Normal/Multiply/Screen/Exclusion contributors only, no painted clipping groups or layers, differing hard endpoint padding or spread expansion exceeding output limits), plus an image where other gradients, meshes, patterns, images, masks or raster effects reach (only where a clip group's or clipping layer's clipping path shows them, over its fill; transparent objects such a path hides entirely are removed); placed documents without a visible fill or stroke of their own flatten as the art they show (image pixel alpha alone does not count); objects without transparency stay; a frame of threaded text that is outlined or flattened leaves its thread with the text it shows → {ids, rasterized: images made, vector: regions made, options, warning?: a stroke outline was too complex to trim or an image in the art couldn't be decoded, as object.rasterize says}
````

## `object.group` — Group

shortcut `Cmd+G` · currently disabled · menu: Object

````text
{ids?: [id…] (selected first; default: the selection)} → {id}
````

## `object.hide` — Selection

shortcut `Cmd+3` · currently disabled · menu: Object › Hide

````text
{ids?: [id…] (selected first; default: the selection, selected ruler guides included; in isolation mode, only the objects inside the isolated object)}
````

## `object.hide.above` — All Artwork Above

currently disabled · menu: Object › Hide

````text
{} hide objects in the same layer that are above and overlap the selection, deselecting every selected object left hidden or locked (the key object too); in isolation mode, hide the selected objects and the objects above them inside the isolated object → {count}
````

## `object.hide.otherLayers` — Other Layers

currently disabled · menu: Object › Hide

````text
{} hide every layer that holds no selected object; in isolation mode, change nothing and return a count of 0 → {count}
````

## `object.hide.unselected` — Unselected Artwork

shortcut `Cmd+Alt+Shift+3` · currently disabled · menu: Object › Hide

````text
{} hide, in one undo step, every object select.all takes that is not selected and holds no selected object; in a group that holds one it hides the other members one by one, and a clip group, compound path or other object that holds one stays as it is; the objects of a selected layer count as selected; while Lock Guides is on, guide paths count as selected and stay as they are; in isolation mode, only art inside the isolated object is affected; object.showAll shows them again → {count}
````

## `object.intertwine.arrange` — Arrange Intertwine Area

currently disabled

````text
{id?: Intertwine group (default: the selected one), at?: [x,y] (the overlap area under this point, as a click picks it) | area?: [[x,y]…] (a closed polygon drawn around overlap areas: every area whose inside it encloses), order?: toggle|front|forward|backward|back (toggle: the object drawn right below the top comes to the front, so two objects swap; forward and backward move an object one place up or down among the objects in that area; the others keep their order there), member?: id (front, forward, backward and back: the object to move; default: front and forward move the object right below the top, back and backward the top one), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} → {count: areas changed (an area already in that order is not changed, and with none changed there is no undo step), top: [id of the object now on top in each changed area], warning?: a stroke outline was too complex to trim}
````

## `object.intertwine.edit` — Edit

currently disabled · menu: Object › Intertwine

````text
{} choose the Intertwine tool for the selected Intertwine group (Esc or Enter goes back to the tool before)
````

## `object.intertwine.make` — Make

currently disabled · menu: Object › Intertwine

````text
{ids?: two or more objects (default: the selection)} put the objects in an Intertwine group and choose the Intertwine tool, which arranges its overlap areas (object.intertwine.arrange) → {id}
````

## `object.intertwine.release` — Release

currently disabled · menu: Object › Intertwine

````text
{} give the objects of the selected Intertwine groups back as they were made, dropping the arranged areas → {ids}
````

## `object.isolate` — Enter Isolation Mode

currently disabled

````text
{id?} isolate a group, a layer or a single object (default: the first selected object); type, a ruler guide, a hidden or locked object, an object in a hidden or locked group or layer, and a guide path while Lock Guides is on are refused, and so is every object while an opacity mask is edited
````

## `object.liquify` — Liquify

currently disabled

````text
{tool: warp|twirl|pucker|bloat|scallop|crystallize|wrinkle, points: [[x,y,pressure?]…] (the brush stroke; pen pressure 0..1, default 1), diameter?|width?, height? (pt, default 100), angle? (deg clockwise: the brush's width axis from level), intensity? (0..1 or %), usePressure?: bool (each point's pressure is the intensity there), detail? (1..10), simplify?: 0..100, simplifyOn?: bool (default true; both for warp, twirl, pucker, bloat), rate? (twirl °, positive turns clockwise), complexity? (0..15), horizontal?, vertical? (wrinkle, 0..1 or %), affectAnchors?, affectIn?, affectOut?: bool (scallop, crystallize, wrinkle; default true), ids?|id? (default: selection, else every path the brush touches, in isolation mode every one in the isolated object)}
````

## `object.lock` — Selection

shortcut `Cmd+2` · currently disabled · menu: Object › Lock

````text
{ids?: [id…] (selected first; default: the selection, selected ruler guides included; in isolation mode, only the objects inside the isolated object)}
````

## `object.lock.above` — All Artwork Above

currently disabled · menu: Object › Lock

````text
{} lock objects in the same layer that are above and overlap the selection, deselecting every selected object left locked or hidden (the key object too); in isolation mode, lock the selected objects and the objects above them inside the isolated object → {count}
````

## `object.lock.otherLayers` — Other Layers

currently disabled · menu: Object › Lock

````text
{} lock every layer that holds no selected object; in isolation mode, change nothing and return a count of 0 → {count}
````

## `object.lock.unselected` — Unselected Artwork

shortcut `Cmd+Alt+Shift+2` · currently disabled · menu: Object › Lock

````text
{} lock unselected artwork in one undo step, including unselected members of partly selected groups, clipping groups and compound paths, and guides while Lock Guides is on; hidden art and art on locked layers stay unlocked; a selected layer's art counts as selected; in isolation, only art inside the isolated object is affected; object.unlockAll unlocks locked art document-wide, or inside the isolated object in isolation mode → {count}
````

## `object.makePixelPerfect` — Make Pixel Perfect

currently disabled · menu: Object

````text
{ids?|id?} snap each object's edges to the pixel grid (odd stroke weights on half pixels) and round stroke weights
````

## `object.maskImage` — Mask

currently disabled

````text
{} clip the selected image with a rectangle around it (its own outline, rotated with it) and select that clipping path, whose handles then crop it; one undo step → {id: the clip group, path: the clipping path}
````

## `object.mesh.addLine` — Add Mesh Line

currently disabled

````text
{id, x, y, color? (#rrggbbaa and #rgba are refused), keepModel?: bool (as paint.setFill), swatch?, tint?: % (as object.mesh.setPointColor), tolerance?: pt (0)} add a row and a column through (x, y), inside or on the edge, to a gradient mesh (new point in `color` or `swatch`) or a mesh or warp envelope (a warp becomes a mesh envelope, see object.envelope.setMeshPoint); a point outside within `tolerance` of the edge adds them through the nearest point of the edge; at a point that is already a mesh point it adds no line, and records no undo step unless `color` or `swatch` changes a gradient mesh's point (an envelope's points have no color) → {index}
````

## `object.mesh.create` — Create Gradient Mesh…

currently disabled · menu: Object

````text
{ids?, rows?: n (4), cols?: n (4), appearance?: flat|center|edge, highlight?: % (100), at?: [x,y], tolerance?: pt (0), columns?: as cols} convert paths and compound paths into gradient meshes using their fill paint (a color linked to a global or spot swatch: its points are linked to the swatch at the fill's tint; a gradient fill: the color it paints at each point), lightened per `appearance` (with `at`: 1×1 mesh plus lines through that point, or through the nearest point of the edge when `at` is outside within `tolerance`); an embedded image becomes a mesh over its rectangle (its transform kept) whose points take the average color and opacity of the picture around them (an image stored as CMYK keeps its ink amounts; in a CMYK document other images are separated through its color settings; a linked image is refused: embed it first); a path or compound path with more than one drawable subpath is refused (release it first). Target the whole compound path to convert it. An explicit ID for a compound path member is refused, including during Global Edit. Expand a Shaper group to convert its generated paths, including those wrapped in another group, or remove a source from the group to convert that source. Artwork inside a live dimension is refused. A closed one-anchor subpath counts when a round or projecting cap draws a visible dot. A dashed stroke draws a dot there only if its pattern places one there. If the pattern is invalid or too fine, the stroke draws solid. A solid stroke with a width profile draws no dot there. If the last nonempty subpath is closed, an inside-aligned dot counts only if it overlaps the fill area. An outside-aligned dot counts only if it extends past the fill area. The check uses document stroke width. The path stays unchanged if the overlap check reaches its work limit or dot visibility cannot be determined. A gradient fill's colors are sampled over the bounds of the path's segments, excluding lone anchors → {ids, index? (point in the last returned mesh when at is given), skipped?: [{id, reason}] (distorted or linked images, images with unreadable pixels or unusable geometry, compound path members, live Shaper artwork, artwork inside a live dimension, paths and compound paths with multiple drawable subpaths, an inconclusive dot check, or no usable outline, and eligible paths, compound paths, and images beyond the tolerance of `at`. Other object kinds are ignored), warning?: profile warnings and causes of requested skips and refused Global Edit peer conversions, each once, joined by "; ", warningDetails?: the same warnings and reasons as separate strings}
````

## `object.mesh.deletePoint` — Delete Mesh Point

currently disabled

````text
{id, index} delete the mesh lines through a point of a gradient mesh or a mesh or warp envelope (a warp becomes a mesh envelope, see object.envelope.setMeshPoint)
````

## `object.mesh.expand` — Expand Gradient Mesh

currently disabled · menu: Object

````text
{} replace the selected meshes by groups of flat-colored pieces that keep the meshes' effects and other object attributes (perspective plane, text wrap). The selected meshes and their Global Edit peers share a limit of 4,000,000 generated objects and must keep the document within the limits for reopening it (4,194,304 objects and 33,554,432 anchor points, or 524,288 and 4,194,304 in the web build). Exceeding a limit or encountering a damaged mesh refuses the entire edit → {ids}
````

## `object.mesh.movePoint` — Move Mesh Point

currently disabled

````text
{id, index, x, y, handle?: 0 right|1 left|2 down|3 up} move a point of a gradient mesh or a mesh or warp envelope (its handles follow; a warp becomes a mesh envelope, see object.envelope.setMeshPoint), or with `handle` place that handle end at (x, y)
````

## `object.mesh.movePoints` — Move Mesh Points

currently disabled

````text
{id, points: [index…] | items: [{id, index | points}…], dx, dy} move points of gradient meshes or mesh or warp envelopes by (dx, dy), their handles with them (warps become mesh envelopes, see object.envelope.setMeshPoint; one undo step; an index out of range changes nothing, and so does a call that moves no point, with no undo step)
````

## `object.mesh.setPointColor` — Set Mesh Point Color

currently disabled

````text
{id, index | points: [index…] | items: [{id, index | points}…], color? (#rrggbbaa and #rgba are refused), keepModel?: bool (as paint.setFill), swatch?: the name of a colour swatch to use instead of `color` (a global or spot one stays linked), tint?: % of a global or spot `swatch`, opacity?: 0..1} colour and/or opacity of gradient mesh points (one undo step; an index out of range changes nothing, and so does a call that changes no point, with no undo step)
````

## `object.move` — Move…

shortcut `Cmd+Shift+M` · currently disabled · menu: Object › Transform

````text
{ids?: [id…] (selected first; default: the selection), dx, dy, copy?, objects?: bool (Transform Objects, default true; false: the art stays and, with patterns, only its pattern tiles transform), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles), typeAreas?: bool (area type: the frame is reshaped and the text reflows at its size), interpolate?: bool (as path.moveAnchors's; default: prefs interpolateControlPoints)}. With anchors selected with Direct Selection (and no copy), only those anchors and their handles transform, about the centre of their own box. On a path with rounded Live Corners, the uncut corner of each selected anchor moves by (dx, dy) and is cut again at its radius.
````

## `object.newGroup` — Group

currently disabled

````text
{parent?: layer or group id (default: the current layer), index?: n (0 = bottom, or directly above the clipping path in a clipping layer or group; 0 is refused in an Image Trace object, whose source image stays at the bottom; default: on top), compound?: bool (default false; true: an empty compound path instead of a group)} → {id}: an empty group or compound path in a shown, unlocked layer or group (a Shaper group is refused and changes nothing); an omitted key takes its default; null is refused for parent, index and compound; the selection stays as it is
````

## `object.nudge` — Nudge

currently disabled

````text
{dx: -1|0|1, dy: -1|0|1, big?: bool (×10), fine?: bool (÷10; with big, one increment), copy?: bool, patterns?: bool (Transform Patterns: pattern fills and strokes transform with the objects that move whole; default: prefs transformPatternTiles), typeAreas?: bool (area type: the frame is reshaped and the text reflows at its size), objects?: bool (Transform Objects, as object.move), interpolate?: bool (as path.moveAnchors's; default: prefs interpolateControlPoints)} arrow-key nudge by the keyboard increment (the selected anchors (a selected curved segment bends instead: its anchors stay and its handles keep their directions while its middle moves by the step), else objects, along the x and y axes turned by the constrainAngle preference; else ruler guides, along the page axes)
````

## `object.objectsOnPath.attach` — Attach

currently disabled · menu: Object › Objects on Path

````text
{path?: id of the path to attach to (without it: choose the Objects on Path tool, whose click on a path attaches the selection to it), ids?: the objects to attach (default: the selection; the path is left out of it), pivot?: 0-8 (the reference point of each object that attaches to the path, row by row from the top left; default: the Objects on Path tool's Pivot, 4, the center, until its options change it), rotate?: degrees counter-clockwise from upright on the path (default: the tool's Rotate, 0 until its options change it)} put the objects and the path in an Objects on Path group: the path at the bottom, the objects spread evenly along it from its first anchor (the last one at the end of an open path) in their order on the canvas, column by column from left to right and top to bottom in each column, each turned to follow the path; editing the path moves them → {id}
````

## `object.objectsOnPath.detach` — Detach Object from Path

currently disabled

````text
{member?: id of an object of an Objects on Path group (default: the object chosen with the selected group's Select/Move widget); neither the object nor the group may be hidden or locked} take one object off the path, out of its group and just above the group in the Layers panel, where it stays as drawn and is selected alone. The group's other objects move up the path in their order: with Auto Space they spread evenly again, and a Space value and the start are kept. The group and its path stay, even with one object or none left → {group, member}
````

## `object.objectsOnPath.expand` — Expand

currently disabled · menu: Object › Objects on Path

````text
{ids?: Objects on Path groups or objects in them (default: the selection)} make the groups plain groups of the path and the objects where they are → {ids}
````

## `object.objectsOnPath.moveMember` — Move Object on Path

currently disabled

````text
{member: id of an object of an Objects on Path group, target: id of another object of the same group, group?: the group's id (when given, it must be the group of both); neither object nor the group may be hidden or locked} move the object to the target's place along the path; the objects between them each move one place toward where it was, except hidden and locked objects, which keep their places. Only the order along the path changes: Space, the start, Pivot, Rotate and the order in the Layers panel stay. A target that is the object itself changes nothing → {group, member, index}
````

## `object.objectsOnPath.options` — Objects on Path Options

currently disabled

````text
{ids?: Objects on Path groups or objects in them (default: the selection), pivot?: 0-8 (the reference point of each object that attaches to the path, row by row from the top left; 4: the center), rotate?: degrees counter-clockwise from upright on the path, spacing?: points along the path from each object's attachment point to the next one's (0 or more, kept to what the path has room for; or "auto", the default: spread evenly with the last object at the end of an open path), start?: points along the path from its first anchor to the first object's attachment point (default 0)} set how the objects of the groups attach and are spaced → {ids}
````

## `object.objectsOnPath.selectMember` — Select Object on Path

currently disabled

````text
{member: id of an object of an Objects on Path group} select the group alone with that object chosen, as a click on the object's Select/Move widget does; any other selection change clears the choice → {group, member}
````

## `object.path.addAnchorPoints` — Add Anchor Points

currently disabled · menu: Object › Path

````text
{} → {ids}
````

## `object.path.cleanUp` — Clean Up…

currently disabled · menu: Object › Path

````text
{strayPoints?: true, unpaintedObjects?: true, emptyTextPaths?: true, hairlineSlivers?: false (closed paths and compound paths outside template layers with a visible fill, no visible stroke and no effect, whose fill no circle `sliverWidth` across fits inside; a compound path counts as one object, and guides, the clipping paths of groups and layers, objects at 0% opacity and their members, and the members of live and generated art stay), sliverWidth?: pt 0.001..3 (0.03 mm, VectorCraft's own default)} remove them from the visible, unlocked objects (not those on a locked artboard), as one undo step, except the clipping paths of groups and layers and what a group or compound path used as one holds → {removed, warning?: how many shapes hairlineSlivers could not measure (too complex, or past the run's limit of work) and left as they are}
````

## `object.path.divideObjectsBelow` — Divide Objects Below

currently disabled · menu: Object › Path

````text
{} cut the objects below with the selected path (which is removed) → {ids}
````

## `object.path.offsetPath` — Offset Path…

currently disabled · menu: Object › Path

````text
{offset: pt (negative insets), joins?: "miter"|"round"|"bevel", miterLimit?: 4} → {ids} (new objects above the originals)
````

## `object.path.outlineStroke` — Outline Stroke

currently disabled · menu: Object › Path

````text
{trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} replace stroked paths with filled outlines; a dimension whose lines are outlined becomes a plain group of its art, except one selected with art it measures, directly or in groups without fills, strokes or effects of their own: its lines stay as they are, and if the outlined art no longer fits its link it stays where it was, no longer linked → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.path.simplify` — Simplify…

currently disabled · menu: Object › Path

````text
{tolerance?: pt (1), level?: 0..100 (the Simplify slider, in place of tolerance: 0 fewest anchor points, 50 is 1 pt, every 10 levels halves or doubles it), auto?: bool (Auto-Simplify: the lowest level whose tolerance is at most 1/400 of the selection's longer side, or 100 when that side is under 12.5 pt), cornerAngle?: deg (30), straightLines?: bool, wholePaths?: bool (false: a path with segments direct-selected, or between direct-selected anchors, simplifies only each run of them between its end anchors, which stay as they are, and keeps the runs selected; true simplifies those paths whole)} → {ids, before, after} anchor counts, and the level used with level or auto
````

## `object.path.smooth` — Smooth…

currently disabled · menu: Object › Path

````text
{level?: 0..100 (50; the Smooth slider: 0 minimum smoothing, the path staying within 0.1% of its longer side, 100 maximum: smoothed along its length by up to 5% of it and refitted with curves within up to 2.5% of it, corners kept only where the path turns back, never with more anchor points), auto?: bool (Auto-Smooth: level 50), ids?: [id…] (default: the selection)} smooth each path under the objects, compound path members included, as one undo step; without ids, a path with anchor points or segments direct-selected smooths only the sections between them, which stay selected → {ids, before, after} anchor counts, and the level used
````

## `object.path.splitIntoGrid` — Split Into Grid…

currently disabled · menu: Object › Path

````text
{rows?: 2, columns?: 2, gutter?: pt (12; rowGutter?, columnGutter?: one of the two), totalHeight?, totalWidth?: pt (the grid's size; the selected paths' when left out), height?, width?: pt (each row's and column's size, which then sets the total), addGuides?: false (ruler guides along the row and column edges)} one grid of rectangles over the selected paths replaces them, painted as the topmost one → {ids, guides: count}
````

## `object.pathfinder.crop` — Crop

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.pathfinder.divide` — Divide

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front). When open paths are among them, the command stops with an error and leaves the art unchanged if the paths are too many or too complex to map. This happens when the paths it maps, as it prepares them from the selection, have more than 65,536 segments, have more than 131,072 pieces once cut where they meet, or exceed the sweep's work budget, which counts pairs of segments with overlapping bounds. → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.pathfinder.exclude` — Exclude

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim or a selected object is or holds a line or another open path that encloses no area once closed, and so does not change the result's shape (when such a path leaves the result empty, as in Intersect, the error says so)}
````

## `object.pathfinder.intersect` — Intersect

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim or a selected object is or holds a line or another open path that encloses no area once closed, and so does not change the result's shape (when such a path leaves the result empty, as in Intersect, the error says so)}
````

## `object.pathfinder.merge` — Merge

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.pathfinder.minusBack` — Minus Back

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim or a selected object is or holds a line or another open path that encloses no area once closed, and so does not change the result's shape (when such a path leaves the result empty, as in Intersect, the error says so)}
````

## `object.pathfinder.minusFront` — Minus Front

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim or a selected object is or holds a line or another open path that encloses no area once closed, and so does not change the result's shape (when such a path leaves the result empty, as in Intersect, the error says so)}
````

## `object.pathfinder.options` — Pathfinder Options…

menu: Window › Pathfinder

````text
{precision?: pt 0.001..10 (0.01; how closely the Pathfinder operations follow the paths: results are refit to within it and pieces thinner than it are dropped; Outline treats crossings closer together than precision / 10000 as one point, or than the tolerance for the art's size when that is larger), removeRedundantPoints?: bool (false; the results lose the anchors that don't change their shape), removeUnpainted?: bool (false; Divide and Outline leave out the pieces of objects with no fill)} Pathfinder Options, kept in the preferences and used by every later Shape Mode and Pathfinder operation (not Trap); {} reads them → the options
````

## `object.pathfinder.outline` — Outline

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.pathfinder.trap` — Trap…

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), thickness?: pt 0.01..5000 (0.25; how far the lighter colour reaches into the darker one across vertical edges), heightWidth?: % 1..1000 (100; the reach across horizontal edges as a percentage of the vertical one), tintReduction?: % 0..100 (40; the trap paints the lighter colour at this percentage of its tint), trapsWithProcessColor?: bool (false; a swatch (spot) colour's trap is painted with its CMYK process equivalent), reverseTraps?: bool (false; the darker colour spreads into the lighter one, except a rich black)} adds overprinting traps where the selected objects' visible areas of different solid colours meet, grouped directly above the topmost selected object and selected; the objects stay as they are → {ids}
````

## `object.pathfinder.trim` — Trim

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim}
````

## `object.pathfinder.unite` — Unite

currently disabled · menu: Window › Pathfinder

````text
{ids?: [id…] (selected first; default: the selection), precision?: pt 0.001..10, removeRedundantPoints?: bool, removeUnpainted?: bool (default: the Pathfinder Options, see object.pathfinder.options; the values used join the journal entry), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} operate on the selected objects (back → front) → {ids, warning?: a stroke outline was too complex to trim or a selected object is or holds a line or another open path that encloses no area once closed, and so does not change the result's shape (when such a path leaves the result empty, as in Intersect, the error says so)}
````

## `object.pattern.cancel` — Cancel

currently disabled

````text
{} leave pattern editing mode, discarding changes; a pattern made for this edit is removed with its swatches, and every paint of it, new art's fill and stroke included, becomes none
````

## `object.pattern.done` — Done

currently disabled

````text
{} leave pattern editing mode, saving the tile art into the pattern
````

## `object.pattern.edit` — Edit Pattern

shortcut `Cmd+Shift+F8` · currently disabled · menu: Object › Pattern

````text
{name?} edit a pattern (default: the selected object's fill pattern) in pattern editing mode; refused while an opacity mask is edited
````

## `object.pattern.make` — Make

currently disabled · menu: Object › Pattern

````text
{ids?, name? (trimmed; blank: New Pattern N), tileType?: grid|brickByRow|brickByColumn|hexByColumn|hexByRow, brickOffset?: 0..1 (0.5), width?, height?, edit?: bool (true)} make a pattern swatch from the selection and enter pattern editing mode; refused while an opacity mask is edited → {name}
````

## `object.pattern.replaceArt` — Replace Pattern Art

currently disabled

````text
{name, ids?} make copies of the selected art the tile art of pattern `name`, as Alt-dragging (Option-dragging on macOS) art onto its swatch in the Swatches panel does; the pattern keeps its name, swatch and options; an unpainted rectangle at the back of the art (or at the back of one selected group, as pattern.placeArt places it) becomes the tile and is left out of the tile art, otherwise the tile keeps its size and moves as far as the art's bounds moved from the old tile art's (with Size Tile to Art on, the tile fits the new art); every fill and stroke painted with it draws the new tile, and the art stays on the canvas, selected; one undo step, none when the art and tile match the pattern's already; refused while a pattern is edited, with nothing selected, for an id that names no object, and for art painted with the pattern itself → {name}
````

## `object.pattern.saveCopy` — Save a Copy

currently disabled

````text
{name? (trimmed; blank: <pattern> copy)} while editing, save the current tile as a new pattern swatch → {name}
````

## `object.puppetWarp` — Puppet Warp

currently disabled

````text
{id?|ids? (default: selection), pins: [[x,y]…] (current pin positions), moved: [[x,y]…] (targets, same length), angles?: [deg|null…] (same length: the turn the art takes around each pin, clockwise, as Alt-dragging around a pin does; null leaves it free), expand?: pt, rest?: bool, auto?: bool (as object.puppetWarp.pins reports; ignored)} as-rigid-as-possible mesh warp of anchors and handles. rest: true = the Puppet Warp tool's pins: `pins` are points on the shape the pins started from (object.puppetWarp.pins), each must be on its mesh, the warp replaces the previous one instead of adding to it, and the pins are kept with the document for Undo (an empty list removes them all, leaving the art as it is)
````

## `object.puppetWarp.pins` — Puppet Warp Pins

currently disabled

````text
{id?|ids? (default: selection), expand?: pt} → {ids, pins, moved, angles, expand, rest: true, auto} the Puppet Warp pins on the art: pins = where each sits on the shape they started from, moved = where it is now, angles = the turn it holds (deg clockwise, null = free); auto: none placed yet (the tool's automatic pins: the centre and the end of each limb). Change moved/angles (or add/remove pins) and pass it back to object.puppetWarp
````

## `object.rasterize` — Rasterize…

currently disabled · menu: Object

````text
{ppi?, background?: transparent|white|black|"#rrggbb" (#rrggbbaa and #rgba are refused), antiAlias?: none|art|type (text snapped to pixels)|bool, padding?|addAround?: pt (0–1000), colorModel?: "rgb"|"cmyk"|"grayscale"|"bitmap", clippingMask?: bool (a clip group with the art's outline), ids?: [object id…] (these objects instead of the selection, each directly in a layer or group and not a clipping path of a clip group or clipped layer, unlocked in unlocked layers and groups, containing no locked descendants, off locked artboards, and visible in visible layers and groups; an object inside another listed one is left out, as from a selection; the nearest clip group or clipped layer around each object must be the same one, or none for all; the selection stays as it is, less the objects rasterized), clipBounds?: [x0, y0, x1, y1] (points, y down: only the part of the art's area inside this rectangle; a rectangle that misses it is refused; dimensions within floating-point error of whole pixels use that pixel count, and other fractional dimensions round up), trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} replace the selection with an embedded image (PNG; grayscale makes a gray PNG, and bitmap a 1-bit TIFF or, where it has transparency, a black-and-white gray PNG with alpha; in a CMYK document with its own colour model, a CMYK image of the art's inks, its transparency as its opacity mask); each defaults to document.rasterEffectsSettings; an image larger than 64 Mpx or 32,768 px a side is refused; a frame of threaded text that is rasterized leaves its thread with the text it shows → {id (the image, or its clip group), imageId (the image), width, height, warning?: "an image couldn't be decoded and is missing from the picture" (as raster exports say) or a stroke outline was too complex to trim}
````

## `object.reflect` — Reflect…

currently disabled · menu: Object › Transform

````text
{ids?: [id…] (selected first; default: the selection), axis: "vertical"|"horizontal"|deg (the mirror line, counter-clockwise from horizontal; 0: horizontal; omitted: vertical; vertical and horizontal are the bounding box's own axes, deg a line on the page), origin?, basis?: "box"|"page" (for a named axis; box, the default: the bounding box's axes, turned with rotated objects until Reset Bounding Box; page: the page's axes; a saved step without basis, recorded before it, plays along the page's axes), copy?, objects?: bool (Transform Objects, default true; false: the art stays and, with patterns, only its pattern tiles transform), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles), typeAreas?: bool (area type: the frame is reshaped and the text reflows at its size), guideBox?: bool (default true: the guide paths made from ruler guides get their boxes turned with them, and the journal notes it whatever is selected; false, and a saved step without it, leave their boxes square to the page), guideLines?: bool (default true: a ruler guide turned to an angle other than a multiple of 90° stays a ruler guide at that angle, running edge to edge, and the journal notes it whatever is selected; false, and a saved step without it, make it a guide path, except an angled artboard guide that misses its artboard or touches only one of its corners, which stays a ruler guide)}. With anchors selected with Direct Selection (and no copy), only those anchors and their handles transform, about the centre of their own box.
````

## `object.repeat.expand` — Expand Repeat

currently disabled

````text
{} replace the selected repeats by groups of their instances → {ids}
````

## `object.repeat.grid` — Grid

currently disabled · menu: Object › Repeat

````text
{ids?, hSpacing?: pt, vSpacing?: pt (¼ of the art size), rows?: n (3), cols?: n (3)} grid repeat of the selection → {id}
````

## `object.repeat.mirror` — Mirror

currently disabled · menu: Object › Repeat

````text
{ids?, angle?: deg clockwise from level (the mirror axis; 90 = vertical), offset?: pt (10)} mirror repeat of the selection → {id}
````

## `object.repeat.options` — Options…

currently disabled · menu: Object › Repeat

````text
{instances?, radius?, reverseOverlap?, startAngle?, endAngle?: deg clockwise (0: where the source art sits), center?: [x,y] | hSpacing?, vSpacing?, rows?, cols?, gridType?, brickOffset?, flipRows?, flipCols? | angle?: deg clockwise from level (the mirror axis; 90 = vertical)} set the options of the selected repeats
````

## `object.repeat.radial` — Radial

currently disabled · menu: Object › Repeat

````text
{ids?, instances?: n (8), radius?: pt} radial repeat of the selection (or switch the selected repeat to radial) → {id}
````

## `object.repeat.release` — Release

currently disabled · menu: Object › Repeat

````text
{} release the selected repeats back to their source art → {ids}
````

## `object.repeater.info` — Repeater Info

currently disabled

````text
{} → {repeaters: [{id, boundary: id, shapes: count, copies: count, extentW, extentH, spaceX, spaceY, shiftX, shiftY, content, angle, fixedTileCount, verticalFirst, flipRowsHorizontal, flipRowsVertical, flipColumnsHorizontal, flipColumnsVertical, clipped}]} for the selected Repeaters
````

## `object.repeater.make` — Repeater

currently disabled · menu: Object › Repeat

````text
{ids?: two or more outermost objects (default: the selection), boundary?: id (the path or compound path the copies fill; default: the outermost path or compound path with the largest geometric bounds area, guides excluded, backmost in a tie), extentW?, extentH?: pt (the cell; default: the shapes' size, at least 1 pt wide and high), spaceX?, spaceY?: pt (the gap between cells; default: a quarter of the cell), shiftX?, shiftY?: % (every other row moves across, every other column down, by this much of a step; -1000..1000 inclusive; 0), content?: % of the cell a copy fills (0..1000; 100), angle?: deg clockwise (0), fixedTileCount?: bool (a whole number of cells across and down the boundary), verticalFirst?: bool (draw column by column), flipRowsHorizontal?, flipRowsVertical?, flipColumnsHorizontal?, flipColumnsVertical?: bool (flip every other row or column), clipped?: bool (true: clip the copies to the boundary; false: draw whole copies whose centers are inside it)} make a Repeater: copies of the shapes on a grid that fills the boundary → {id}
````

## `object.repeater.options` — Repeater Options

currently disabled

````text
{ids?: Repeaters (default: the selected ones), extentW?, extentH?, spaceX?, spaceY?, shiftX?, shiftY?, content?, angle?: deg clockwise, fixedTileCount?, verticalFirst?, flipRowsHorizontal?, flipRowsVertical?, flipColumnsHorizontal?, flipColumnsVertical?, clipped? (as object.repeater.make)} set the Grid layout of the Repeaters as one undo step; no undo step when nothing changes → {changed: count}
````

## `object.repeater.tool` — Repeater Tool

currently disabled

````text
{} choose the Repeater tool: with the shapes to repeat selected, a click on a path or compound path makes it the boundary of a new Repeater (Esc or Enter goes back to the tool before)
````

## `object.resetBoundingBox` — Reset Bounding Box

currently disabled · menu: Object › Transform

````text
{} square the bounding box of the selected objects, and of every object inside them (the children of groups, compound paths, clip groups, blends, envelopes, repeats and intertwines, and the art of linked opacity masks), to the page again after a rotation (their geometry stays; one undo step, none when no box is rotated) → {changed: objects reset, the objects inside included}
````

## `object.rotate` — Rotate…

currently disabled · menu: Object › Transform

````text
{ids?: [id…] (selected first; default: the selection), angle: deg (counter-clockwise), absolute?: bool (angle is the bounding box's new angle, not an amount), origin?: [x,y] (default: the bounding box centre, or the pivot), pivot?: "shape"|"box" (without origin; shape, the default: a single live rectangle, ellipse, polygon or star turns about the center it was drawn about, where its center point is drawn; box: the bounding box centre; a saved step without pivot, recorded before it, turns about the bounding box centre), copy?, objects?: bool (Transform Objects, default true; false: the art stays and, with patterns, only its pattern tiles transform), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles), typeAreas?: bool (area type: the frame is reshaped and the text reflows at its size), guideBox?: bool (default true: the guide paths made from ruler guides get their boxes turned with them, and the journal notes it whatever is selected; false, and a saved step without it, leave their boxes square to the page), guideLines?: bool (default true: a ruler guide turned to an angle other than a multiple of 90° stays a ruler guide at that angle, running edge to edge, and the journal notes it whatever is selected; false, and a saved step without it, make it a guide path, except an angled artboard guide that misses its artboard or touches only one of its corners, which stays a ruler guide)} → {ids}. With anchors selected with Direct Selection (and no copy), only those anchors and their handles transform, about the centre of their own box. Selected ruler guides that can be edited rotate too (without ids), each as the line view.guides.release makes of it, and the default origin is the center of the objects' box and those lines together (an angled artboard guide that touches only one corner of its artboard adds that corner, though view.guides.release leaves it a ruler guide): a guide that ends up vertical or horizontal stays a ruler guide, and one at any other angle stays a ruler guide at that angle, running edge to edge (with guideLines false, a selected guide path along its line, its bounding box at the angle turned, which absolute then reads; see guideBox). absolute with only ruler guides selected is an error.
````

## `object.rotateBoundingBox` — Rotate Bounding Box…

currently disabled · menu: Object › Transform

````text
{angle: degrees (counter-clockwise), absolute?: bool (true: turn the box to angle; default false: turn it by angle from the angle the selected objects share, 0 when theirs differ)} turn the bounding box of the selected objects to one angle without moving their art; the objects inside them (the children of groups, compound paths, clip groups, blends, envelopes, repeats and intertwines, and the art of linked opacity masks) turn with them and keep their angle relative to them; a path of a compound path selected on its own turns only its own box; one undo step, none when every box is already at the angle; object.resetBoundingBox squares the boxes again; a missing or non-numeric angle is an error → {angle: the new angle of the boxes, in (-180, 180], changed: objects whose box turned, the objects inside the selected ones included}
````

## `object.scale` — Scale…

currently disabled · menu: Object › Transform

````text
{ids?: [id…] (selected first; default: the selection), sx: % (along the bounding box's width), sy?: % (along its height), origin?: [x,y] (a page point), basis?: "box"|"page" (box, the default: sx and sy follow the bounding box, turned with rotated objects until Reset Bounding Box; page: the page's axes; a saved step without basis, recorded before it, plays along the page's axes), copy?, strokes?: bool (Scale Strokes & Effects: stroke weights, dashes and effect distances scale; off keeps them, type strokes included), corners?: bool (Scale Corners: live corner radii scale), objects?: bool (Transform Objects, default true; false: the art stays and, with patterns, only its pattern tiles transform), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles), typeAreas?: bool (area type: the frame is reshaped and the text reflows at its size), guideBox?: bool (default true: the guide paths made from ruler guides get their boxes turned with them, and the journal notes it whatever is selected; false, and a saved step without it, leave their boxes square to the page), guideLines?: bool (default true: a ruler guide turned to an angle other than a multiple of 90° stays a ruler guide at that angle, running edge to edge, and the journal notes it whatever is selected; false, and a saved step without it, make it a guide path, except an angled artboard guide that misses its artboard or touches only one of its corners, which stays a ruler guide)} (strokes/corners default to the preferences). With anchors selected with Direct Selection (and no copy), only those anchors and their handles transform, about the centre of their own box.
````

## `object.setBounds` — Set Bounds

currently disabled

````text
{x?, y?, width?, height?, reference?: whole number >= 0 (9-point grid 0..8; 0.0 equals 0; a whole number past 8 is read as 8; omitted: center, 4), proportional?, basis?: "box"|"page" (default: "box"; "page": width, height and the reference point are those of the bounds square to the page, as the Transform panel's fields set them, and a size scales along the page's axes, which slants art turned by an angle that is not a multiple of 90 unless the scale is proportional), origin?: [x, y] (a page point to keep in place before pixel snapping; omitted or null: use the reference point; an error with x or y, or with anchor points selected that move on their own), strokes?, corners?, copy?: bool, patterns?: bool (Transform Patterns), clampPreview?: bool (default true when previewing whole-object sizing: apply a minimum scale of 1e-4 on resizable axes; page basis also clamps the magnitude of mirrored scales and can refit the unclamped side of an unlinked preview; box basis clamps nonnegative scales; false disables the minimum scale; with Use Preview Bounds, a negative size adds twice any fixed margin that increases the measured size to the requested magnitude), typeAreas?: bool (area type: the frame is reshaped and the text reflows at its size; an explicit origin that moves the reshaped frame past its coordinate limit rejects the edit), objects?: bool (Transform Objects, as object.move), interpolate?: bool (with anchor points selected and only x or y changed: as path.moveAnchors's; default: prefs interpolateControlPoints), guideBox?: bool (as object.rotate's), guideLines?: bool (as object.rotate's)} (Transform panel; with basis "box", whole-object width/height and the reference point follow the bounding box, rotated with rotated objects; hidden group members transform with the group; visible members set its box when any are present; x, y are page coordinates; with Use Preview Bounds the values measure the visual bounds; with the typeGlyphBounds preference, each point type object selected as an object (not inside a selected group) is measured by its glyphs' ink (underline and strikethrough included), which the scale gives the size asked for; strokes/corners as object.scale; when the pixel-grid snap would leave a width or height given more than half a point off its fitted target, a pixel-aligned selection is sized again for the nearest whole-point size (Page sizing accounts for fixed preview margins when rounding the geometric size and keeps the reflection), kept only when its snapped size is nearer after Global Edit propagation, linked dimension rebuilds, path placement, and connector routing, with copies measured at their own path stops and with their bindings released; whole-object Box sizing compares the placed box axes, and Page sizing compares the page axes; sizing requires exact bounds within the work limit for transformed art and preview effects; position edits can use estimated bounds; page-based edits and edits with an explicit origin report a warning when pixel alignment takes precedence; with anchor points selected (Direct Selection) during an object edit without copy, the values are the combined bounds of those points and whole objects, square to the page regardless of basis, and only that selected art moves or scales, as with object.move (#1824))
````

## `object.setLiveShape` — Live Shape Properties

currently disabled

````text
{id?, ids?, radius?: pt, kind?: "round"|"invertedRound"|"chamfer", recoverRoundedCorners?: bool (make recognizable circular corners editable on expanded paths), relativeRadii?: bool (Relative rounding: store radii as fractions of each corner's maximum so they scale with the shape; it applies to a whole live rectangle, live polygon or path with Live Corners; a plain path, an ellipse and a line are left as they are, with no undo step), corners?: [i…], rectanglesOnly?: bool (only the live rectangles among the targets; the other objects stay as they are), items?: [{id, corners?: [i…]}] (several objects, each with its own corners, in place of ids and corners: the canvas's corner widgets across a selection), sides?: n (a new side count, or a resize that changes its drawn corner layout, drops the polygon's key anchor, selected anchors and segments), polygonAngle?: degrees (counter-clockwise from its first vertex straight up), polygonRadius?: pt (centre to vertex), sideLength?: pt (sets the radius), makeSidesEqual?: true (a polygon scaled unevenly: drops the uneven scale and shear, keeping its centre, angle and mean radius), points?: n (a live star's point count, a whole number from 2 to 1000; its corners keep the radius they shared; a new point count drops its selected anchors and segments; not with radius or kind), ratio?: above 0 and up to 1 (a live star's inner radius over its outer radius; the outer radius stays; a change to the corners a rounded star cuts drops its selected anchors and segments, and is an error with radius or kind), pieStart?, pieEnd?: degrees (an ellipse's pie, counter-clockwise from 3 o'clock; 0 to 360 is the whole ellipse; a change to effective partial pie angles, or between a partial pie and a whole ellipse, drops its key anchor, selected anchors and segments), invertPie?: true (swaps them: the other part of the ellipse), constrainPie?: bool (Constrain Pie Angle: with one of pieStart and pieEnd, not both and not with invertPie, the other angle moves by as much, so each ellipse keeps its span), lineLength?: pt (a live line's length, above 0; its first end stays), lineAngle?: degrees (a live line's angle, counter-clockwise from 3 o'clock, from its first end to its second; it turns about its midpoint), rectangleAngle?: degrees (a live rectangle's, counterclockwise from level), ellipseAngle?: degrees (a live ellipse's, counterclockwise from level; its pie turns with it), strokes?, patterns?: bool (Scale Strokes & Effects and Transform Patterns, as object.scale takes them; default: the preferences)} (a new angle, polygon radius or side length, makeSidesEqual, lineLength or lineAngle moves, scales or turns the object as a transform does, so a linked opacity mask, placed gradients and (with `patterns`) pattern tiles go with the shape, and with `strokes` its strokes and effects scale, while corner radii in the mask keep their size; a line takes the turn and even scale that take its old ends to its new ones; the bounding box keeps its angle; rectangleAngle, ellipseAngle and polygonAngle turn each shape of that kind about its own center and leave other objects as they are; a pixel-aligned shape then goes back on the pixel grid, as after other edits, which can move its center or change its size; an angle that is not a number is an error, and `null` counts as an omitted key; a shape that a turn would take past the coordinate limit (±4,000,000 pt) is an error that changes nothing; Live Corners on any path: radius and kind set its corners (anchors that aren't smooth, where two sides, straight or curved (#1144), meet at an angle): `corners` (anchor indices of the path with its corners uncut, counting every subpath's anchors in order: a rectangle's 0 top-left, 1 top-right, 2 bottom-right, 3 bottom-left; a polygon's from the first vertex clockwise), else the corners with a Direct-Selected anchor, else every corner; each radius is drawn no larger than half the corner's shorter side allows; a path that isn't a live shape keeps its uncut outline so its corners stay editable, and is plain again once no corner stores a radius or a corner kind other than round (a corner that an anchor move straightens draws no arc but keeps its radius and the path stays live); sides: a polygon's, which keep the radius they shared; the polygon params apply in that order: sides, makeSidesEqual, polygonAngle, then sideLength or else polygonRadius; a line's lineLength applies before its lineAngle)
````

## `object.setOverprint` — Overprint

currently disabled

````text
{fill?: bool, stroke?: bool, item?: appearance item index|null, ids?|id?, target?: "object"|"contents"} make fills and/or strokes overprint (Overprint Preview, Separations Preview) or knock out: item's, else every fill or stroke of the painted objects (groups: their contents; type: its characters too; a grayscale or 1-bit image colorized by paint.setFill: without item, the fill flags set whether its color overprints). Without item and ids, the Appearance panel's active item stands in when it is of that kind. A whole Live Paint group (also its contents with `item`) takes the fill flags on its faces and the stroke flags on its edges, and its hidden source paths keep theirs → {changed: objects}
````

## `object.setPixelAligned` — Align to Pixel Grid

currently disabled

````text
{ids?|id?, on?: bool (default true)} → {ids (the objects whose property changed)} (Transform panel › Align to Pixel Grid: on, each object's horizontal and vertical straight segments move to whole points, or half points when a visible, painted centered stroke has an odd weight, its stroke weights of 1 point or more become whole points (a weight below 1 point is kept), and every later move, scale, rotation, reflection, Transform Each, Align move, Transform panel change, move of direct-selected anchors or of one anchor (path.moveAnchor), path.setAnchors, object.setLiveShape, move of a compound path's path on its own, artboard move or resize that carries the art (artboard.move, artboard.setProps) or copies it (artboard.move with copy, Duplicate Artboards), every copy that edit.duplicate or a paste moves and object.slice.move of an object slice snaps them again, as does every stroke.set, stroke.weightUp or stroke.weightDown edit (which also rounds a new weight of 1 point or more) and every appearance.setItem, appearance.addStroke, appearance.removeItem, appearance.clear, appearance.reduceToBasic, appearance.showAllHidden, appearance.transfer, appearance.copyFrom, paint.setStroke or graphicStyle.apply edit, and every other command that changes the object; diagonal segments and curves keep their shape apart from the anchors they share with those segments, and coordinates that differ stay at least 1 point apart; a live rectangle, polygon, line or pie moves and scales as a whole to the snapped bounds (a full ellipse, all curves, stays as it is), and a path with Live Corners snaps the outline its corners are cut from; a compound path snaps its paths with its own stroke, Make Compound Path from an aligned path or compound path gives an aligned compound path whose paths drop the property, and Release Compound Path gives each path the compound path's property; off, the object keeps its geometry and stops snapping. Only paths and compound paths can be aligned: type, images, groups, guides, paths inside a compound path and other objects are an error and nothing changes. One undo step; nothing changes and no undo step is made when every object already has the value. Saved in the native file)
````

## `object.setProps` — Object Properties

currently disabled

````text
{ids?|id?, name?, visible?, locked? (visible: false or locked: true deselects every selected object hidden or locked after the call, the key object included), opacity?: 0..100, blend?: "Multiply"…, isolate?, knockout?: "on"|"off"|"neutral"|bool (true = on, false = neutral), knockoutShape?: bool, data?: {key: "value" | null (removes it)} (the object's own data, SVG data-* attributes: {pivot: "100,180"} is data-pivot; document.node → attrs.data)}. On a path directly in a graph series, the graph also stores the object's opacity and blend mode, and on a series group the group's opacity, blend mode, isolate, knockout and knockoutShape (exceptions: docs/mcp.md); on a graph label, or a graph's axis line, tick mark or radar ring, the graph stores that object's opacity and blend mode for every label or line of its kind. A path directly in a Live Paint group can't take the name Face or Edge, which name the group's faces and edges, unless it has it already
````

## `object.shape.convertToShape` — Convert to Shape

currently disabled · menu: Object › Shape

````text
{} turn paths that are rectangles (any rotation) or axis-aligned ellipses into live shapes → {converted}
````

## `object.shear` — Shear…

currently disabled · menu: Object › Transform

````text
{ids?: [id…] (selected first; default: the selection), angle: deg (-359 to 359, sheared by its tangent, so 120 slants as -60; 0 and ±180 have no slant and, without copy, change nothing; ±90 and ±270 are an error; positive turns the vertical edges clockwise with the horizontal axis, the top to the right; the horizontal edges clockwise with the vertical axis, the right side down), axis?: "horizontal"|"vertical"|deg (the line the art slides along, counter-clockwise from horizontal on the page, -359 to 359; 0: horizontal, 90: vertical; omitted: horizontal), origin?, copy?, objects?: bool (Transform Objects, default true; false: the art stays and, with patterns, only its pattern tiles transform), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles), typeAreas?: bool (area type: the frame is reshaped and the text reflows at its size), guideBox?: bool (default true: the guide paths made from ruler guides get their boxes turned with them, and the journal notes it whatever is selected; false, and a saved step without it, leave their boxes square to the page), guideLines?: bool (default true: a ruler guide turned to an angle other than a multiple of 90° stays a ruler guide at that angle, running edge to edge, and the journal notes it whatever is selected; false, and a saved step without it, make it a guide path, except an angled artboard guide that misses its artboard or touches only one of its corners, which stays a ruler guide)}. With anchors selected with Direct Selection (and no copy), only those anchors and their handles transform, about the centre of their own box.
````

## `object.showAll` — Show All

shortcut `Cmd+Alt+3` · currently disabled · menu: Object

````text
{scope?: "document"|"group" (default document, which in isolation mode is the isolated object; group: only the objects inside the groups that hold the selected objects, a selected group holding its own; the in-window menu item chosen with Shift+Alt)} show the hidden objects and select them; document scope outside isolation mode also shows ruler guides hidden on their own → {count}
````

## `object.slice.clipToArtboard` — Clip to Artboard

currently disabled · menu: Object › Slice

````text
{on?: bool} toggle (or set) Clip to Artboard: on, slices are clipped to the artboards and auto slices fill them; off, auto slices cover the art and the slices → {on}
````

## `object.slice.combine` — Combine Slices

currently disabled · menu: Object › Slice

````text
{} replace the two or more selected slices with one user slice over their bounds (the first one's options; object slices are released) → {id}
````

## `object.slice.create` — Create Slice

currently disabled

````text
{x, y, width, height} a user slice over that rectangle, selected (the Slice tool's drag) → {id}
````

## `object.slice.delete` — Delete Slices

currently disabled

````text
{slices?: [id…] (default: the selected slices)} delete the user slices and release the object slices (their objects stay) → {count}
````

## `object.slice.deleteAll` — Delete All

currently disabled · menu: Object › Slice

````text
{} delete every user slice and release every object slice → {count}
````

## `object.slice.divide` — Divide Slices…

currently disabled · menu: Object › Slice

````text
{rows?: slices down, rowHeight?: pt per slice, columns?: slices across, columnWidth?: pt per slice} cut each selected slice into a grid of user slices (evenly by count, or by size with a smaller last one; an object slice is released); the pieces are selected → {ids}
````

## `object.slice.duplicate` — Duplicate Slice

currently disabled · menu: Object › Slice

````text
{dx?: pt (default 10), dy?: pt (default 10)} copy the selected slices as user slices with their options, offset by dx, dy; the copies are selected → {ids}
````

## `object.slice.fromGuides` — Create from Guides

currently disabled · menu: Object › Slice

````text
{} replace the user slices with the grid the ruler guides cut the artboards into (two vertical and two horizontal guides give 9) → {ids}
````

## `object.slice.fromSelection` — Create from Selection

currently disabled · menu: Object › Slice

````text
{ids?|id?} a user slice over the visual bounds of the selected objects (or ids), selected → {id}
````

## `object.slice.make` — Make

currently disabled · menu: Object › Slice

````text
{ids?} make each selected object (or ids) an object slice: its slice follows the object's bounds → {ids: the new object slices}
````

## `object.slice.move` — Move Slices

currently disabled

````text
{slices?: [id…] (default: the selected slices), dx, dy} move the slices: user slices move, object slices move their objects → {ids}
````

## `object.slice.options` — Slice Options…

currently disabled · menu: Object › Slice

````text
{kind?: "image"|"noImage"|"htmlText" (object slices of type only), name?, url?, target?, message?, alt?: (image), text?: cell text; HTML allowed (noImage), background?: ""|"matte"|"#rrggbb" (#rrggbbaa and #rgba are refused), hAlign?: "default"|"left"|"center"|"right", vAlign?: "default"|"top"|"middle"|"baseline"|"bottom"} set the selected slices' options as one undo step; no options: read them → the first slice's {kind, name, url, target, message, alt, text, background, hAlign, vAlign, htmlText: whether HTML Text applies}
````

## `object.slice.release` — Release

currently disabled · menu: Object › Slice

````text
{} release the selected slices: an object slice leaves its object as it was, a user slice becomes an unpainted rectangle; the objects end up selected → {ids}
````

## `object.slice.select` — Select Slices

currently disabled

````text
{slices?: [id…] (user slice ids or ids of objects with an object slice; none: deselect the slices), toggle?: bool (Shift: add the unselected ones, drop the selected ones)} select slices as the Slice Selection tool does; the objects are deselected → {selected: [id…]}
````

## `object.slice.setRect` — Set Slice Rectangle

currently disabled

````text
{id: user slice, x, y, width, height} move or resize a user slice (an object slice follows its object) → {id}
````

## `object.stepAndRepeat` — Step and Repeat…

currently disabled · menu: Object › Transform

````text
{rows?: n (default 1), columns?: n (default 1), fill?: bool (rows and columns are as many as fit the sheet, ignoring `rows` and `columns`; the first copy goes to the sheet's top-left corner plus `margin`), sheet?: {x, y, width, height} (pt; default the artboard that holds the selection's center, else the first), margin?: pt (fill only, default 0, not negative), gap?: pt (between neighbors, both axes), gapX?: pt, gapY?: pt (default `gap`, default 0; measured between the bounds of `cutId`, else of the selection, not between centers; a negative gap overlaps neighbors and must be smaller than the width or height it is between), cutId?: id (a selected object whose geometric bounds measure the spacing and the 180° turn; default the selection), cutLayer?: string (with cutId: move the original editable path or compound path and its copies to a unique, visible, unlocked top-level layer, creating it if needed; clipped or masked containers, live artwork containers and active container effects that change geometry are refused; extraction also refuses to remove an emptied group with an export asset, variable binding, saved selection membership, object slice, or custom metadata), cutStroke?: {color: hex or color object, or swatch: name, tint?: percent} (with cutLayer: recolor the top visible stroke that paints, or add a 1 pt stroke), spacing?: bounds|contour (bounds by default; contour measures nonnegative gaps between the actual sides of one closed cutId or one selected path, to 0.001 pt on curves; a contour that needs more than 2,000 edges is refused; artwork and bleed do not affect pitch, and a cut contour inside an envelope must be expanded first), bridges?: {width: pt, count: 1–512 or spacing: maximum pt, placement?: even|extremes (default even; extremes starts at the top, bottom and sides and subdivides the intervals)} (leave real uncut spans in one closed cutId, or in the sole selected path; the cut must start outside clipped, masked or live containers and containers with active geometry-changing effects; each gap must separate its endpoints, and each cut between bridges must span, more than one HP-GL step (0.025 mm) on at least one axis at document size; the opened cuts may hold at most 1,000,000 anchors across all cells; the opened cuts lose their fills; without cutStroke, a fallback stroke is added if no local or inherited stroke supplies paint for export; with cutStroke, a 1 pt stroke is added when SVG writes the opacity or width of the stroke it would recolor as zero; drawn strokes must be centered, undashed and of constant width, with gradients that keep their placement; caps must stay clear of each other and the neighboring stroke, and retained strokes must leave each gap center clear; painted patterns, freeform gradients and rasterized gradients whose alpha may round to zero alone trigger a fallback stroke; vector gradients with transparent stops must be checked on each cut when they supply the only candidate paint; strokes and gradient stops that SVG writes at zero opacity supply no cut paint, and a gap center counts as clear only when it is also clear with the numbers SVG writes; the cut and its final containers must be visible and not fully transparent; Global Edit must be off), rotate?: "none"|"columns"|"rows" (turn every other column or row by 180° about its cell's center, the same clockwise or counter-clockwise; default none), patterns?: bool} copy the selection into a grid of cells, left to right and top to bottom, the first cell being the selection itself (moved to the sheet's corner with fill); when the selection holds a pixel-aligned object, every cell moves by whole points (the pitch is rounded up, with fill the first cell's place is rounded toward the sheet's inside and only cells that still fit are counted, and a turned cell turns about a center up to half a point right of and below its own, with extra pitch only between alternating columns or rows and fill reserving the turn offset on both axes only where turned cells fit), so the copies stay on the pixel grid and the objects in each copy keep their places against each other; otherwise gaps are exact; when a cell has several artwork roots they are grouped before copying; a cut contour stays with its artwork in each copy unless cutLayer is given; a grid of more than 10,000 cells, or one whose new copies (every cell but the first) would hold more than 250,000 objects in all (including any separate cut, the art of opacity masks, and a group wrapping multiple remaining artwork roots), is refused; one undo step; a single cell that neither moves, groups nor bridges the artwork and has no cut layer output and leaves the selection unchanged adds no undo step; the artwork and cut copies are selected → {ids: [id…] (one per cell, the artwork when there is any, otherwise the cuts), cutIds?: [id…] (on cutLayer), rows, columns, count}
````

## `object.tag.add` — Attributes

currently disabled

````text
{id, name?: string, value?: string} adds a tag after the object's others ("" for a name or value left out), as one undo step; an object has at most 64 tags, each name and value at most 65,536 bytes → {tag}
````

## `object.tag.remove` — Attributes

currently disabled

````text
{id, tag} deletes the tag, as one undo step → {}
````

## `object.tag.removeAll` — Attributes

currently disabled

````text
{ids?|id?} deletes every tag of the objects in ids or the selection, as one undo step → {changed: objects}
````

## `object.tag.set` — Attributes

currently disabled

````text
{id, tag, name?: string, value?: string} changes the tag's name or value, as one undo step; a value it already has changes nothing → {changed: bool}
````

## `object.tags` — Attributes

currently disabled

````text
{id} → {tags: [{tag, name, value}]} the object's tags in order; `tag` tells each apart from the others while its name and value change
````

## `object.textWrap.make` — Make

currently disabled · menu: Object › Text Wrap

````text
{offset?: pt (6), invert?: bool, ids?} area type below the selected objects (same layer) wraps around them; a selected type object with another selected object above it in its layer is the text to wrap, not a wrap object, and loses a wrap it had; offset -1000 to 1000 (a negative one lets the text that far into them); an offset outside that range or not a number, or an invert that is not true or false, is an error → {ids (the wrap objects), warning? (no area type lies below any of them)}
````

## `object.textWrap.options` — Text Wrap Options…

currently disabled · menu: Object › Text Wrap

````text
{offset?: pt, invert?: bool, ids?} set the options of the selected wrap objects, leaving out the type selected below them as Make does (offset -1000 to 1000; a negative one lets text into the objects); an offset outside that range or not a number, or an invert that is not true or false, is an error; no options → the current {offset, invert}
````

## `object.textWrap.release` — Release

currently disabled · menu: Object › Text Wrap

````text
{ids?} → {ids}
````

## `object.transform` — Transform

currently disabled

````text
{matrix: [a,b,c,d,e,f], copy?: bool, ids?, strokes?: bool, corners?: bool, typeAreas?: bool, anchors?: bool, objects?: bool (Transform Objects, default true; false: the art stays and, with patterns, only its pattern tiles transform), patterns?: bool (Transform Patterns: pattern fills and strokes transform with the art; default: prefs transformPatternTiles), releaseOutside?: bool, interpolate?: bool (with anchors and a matrix that only moves them: the handles of each segment with one moved end are re-mapped, as path.moveAnchors's; default: prefs interpolateControlPoints), drawBehind?: bool (with copy: in Draw Behind, view.drawMode, each copy goes directly below its original instead of above it, as the Selection and Direct Selection tools' Alt-drags send; default false), guideBox?: bool (as object.rotate's), guideLines?: bool (as object.rotate's)} apply an affine to the selection (or ids); anchors (without ids or copy): paths with anchors selected with Direct Selection have only those anchors and their handles transformed, as the Transform tools and object.move/rotate/scale/reflect/shear do (default: the whole objects), and a matrix that only moves them moves the uncut corners of a path with rounded Live Corners, which is cut again at its radii; strokes/corners: Scale Strokes & Effects / Scale Corners (default: the preferences); typeAreas: area type among them (not type inside a group) reshapes its frame by the matrix and its text reflows at its size, as a bounding-box handle drag does (default: the type transforms too); releaseOutside (without copy or anchors): a Shaper Group's original shape that ends wholly outside the bounds the group's original shapes had before takes shaper.releaseSource in the same undo step, named Remove from Shaper Group, as the Selection tool's moves in Construction mode do
````

## `object.transformAgain` — Transform Again

shortcut `Cmd+D` · currently disabled · menu: Object › Transform

````text
{copy?, strokes?, corners?, patterns?, typeAreas?, interpolate?: bool (as object.transform's; default: the value the transform it repeats used, else object.transform's default), guideBox?: bool (as object.rotate's when it repeats a transform kept as a matrix; default: the value the transform it repeats used; a saved step without it leaves the boxes square; repeating Transform Each or a perspective transform leaves selected ruler guides unchanged and notes no guideBox value), guideLines?: bool (the same, as object.rotate's; a saved step without it makes guide paths)} the last transform's matrix on the selection (after a perspective move or scale: that plane-space transform, without these params)
````

## `object.transformEach` — Transform Each…

shortcut `Cmd+Alt+Shift+D` · currently disabled · menu: Object › Transform

````text
{scaleH?: % (100), scaleV?: % (100), relative?: bool (true: scaleH and scaleV are percentages of each object's size, as the dialog's Relative; false: Absolute, scaleH and scaleV are the width and height in pt each object becomes, measured on its own bounds, and a side left out keeps its size), moveH?: pt, moveV?: pt (down = +), rotate?: deg (counter-clockwise), reflectX?: bool (flip left-right, as Reflect X in the Transform Each dialog), reflectY?: bool (flip top-bottom, as Reflect Y), random?: bool, seed?: n, reference?: 0..8 (9-point grid, 4 = centre), copy?: bool, strokes?: bool (Scale Strokes & Effects), corners?: bool (Scale Corners; both default to the preferences), objects?: bool (Transform Objects, default true; false: the art stays and, with patterns, only its pattern tiles transform), patterns?: bool (Transform Patterns; default: prefs transformPatternTiles)} transform every selected object about the reference point of its own box, along its own axes → {ids}
````

## `object.ungroup` — Ungroup

shortcut `Cmd+Shift+G` · currently disabled · menu: Object

````text
{ids?: [id…] (selected first; default: the selection)}
````

## `object.unlockAll` — Unlock All

shortcut `Cmd+Alt+2` · currently disabled · menu: Object

````text
{scope?: "document"|"group" (default document, which in isolation mode is the isolated object; group: only the objects inside the groups that hold the selected objects, a selected group holding its own; the in-window menu item chosen with Shift+Alt)} unlock the locked objects and select them; document scope outside isolation mode also unlocks ruler guides locked on their own → {count}
````

## `object.vectorHalftone` — Vector Halftone…

currently disabled · menu: Object

````text
{shape?: "circle"|"ellipse"|"square"|"diamond"|"line"|"euclidean"|"elliptical"|"merging" (circle; with AM screening from 1% up to full tone circle, ellipse and diamond dots stay inside their cell, sized to preserve the tone's coverage; below 1% these three shapes draw no dot; euclidean: round dots that become diamonds with rounded corners from 39% and meet corner to corner at 50%, then light holes, diamonds with rounded corners at first and round from 61%; elliptical: long dots that join into chains at 40% and on all sides at 60%, then long holes; merging: round dots that touch at the middle of each side at 78.5%, then merge along the sides toward each corner past touching (a little over 78.5%; a corner's tone is the mean of the surrounding cells, with clip only those that reach into the art, when any does), leaving curved holes on the corners that shrink to points; with AM at full tone every shape but line is the cell's square, for euclidean, elliptical and merging once the surrounding cells are at full tone too; euclidean, elliptical and merging dots of one color that share a cell side join into one outline without that side, and separate color paths stay separate), style?: "custom"|"grid"|"gridAngle"|"gridDots"|"gridDotsAngle"|"mergingDots"|"mergingDotsAngle"|"gridEllipses"|"gridEllipsesAngle"|"gridSquares"|"gridSquaresAngle"|"gridDiamonds"|"gridDiamondsAngle"|"gridLines"|"gridLinesAngle"|"gridChains"|"gridChainsAngle" (custom; sets shape and angle unless they are given: grid euclidean, gridDots circle, mergingDots merging, gridEllipses ellipse, gridSquares square, gridDiamonds diamond, gridLines line and gridChains elliptical, each at 0°, and the same name ending in Angle at 45°), frequency?: lines per inch 1–300 (20), angle?: deg clockwise (45; 0: level rows of dots; CMYK: the black screen's, cyan −30°, magenta +30°, yellow −45° from it), mode?: "mono"|"cmyk" (mono), color?: mono dot colour ("#000000"; #rrggbbaa and #rgba are refused), invert?: bool (dots for light tones), clip?: true (clip the dots to the art's outline), screening?: "am"|"hybrid"|"scattered" (am; hybrid: below minDot dots keep that size and fewer cells get one, and above 100 − minDot the light holes keep that size and fewer corners get one, so the coverage still follows the tone; circle, ellipse, diamond, euclidean, elliptical and merging only, square and line screen as am; scattered: round dots at irregular positions, about one per cell, that run together into blobs with round necks as the tone rises, the coverage over an area following the tone; shape, style and angle are not used, and each CMYK screen has its own positions), minDot?: percent of the cell 1–20 (10; the smallest dot or hole hybrid screening draws), spread?: percent 0–100 (50; how readily scattered dots run together, from dots that join only where they touch to heavy blobs), seed?: whole number 0–999999 (0; picks the positions of scattered dots), keepOriginal?: false} the selection as vector halftone dots sized by its tone, a group of one path per screen (CMYK screens multiply), as one undo step → {id, dots (scattered dots that have run together count as one), warning? (an image in the art couldn't be decoded, as object.rasterize says)}
````
