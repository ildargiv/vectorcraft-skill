# `select` — 87 commands

[← command index](../commands-index.md)

## `select.add` — Add to Selection

currently disabled

````text
{ids: [id…]} all ids must be non-negative integers naming existing objects → {count, ids} (resulting selection)
````

## `select.all` — All

shortcut `Cmd+A` · currently disabled · menu: Select

````text
{} → {count}; while the Type tool edits text, all of that text instead → {editing, start, end} (byte offsets); in a frame of threaded text, the whole story: the tool edits the thread's first frame that holds text (selected when it was not) with the text of every frame selected → {editing, start, end, story: [id…] (the frames in thread order)}
````

## `select.allOnArtboard` — All on Active Artboard

shortcut `Cmd+Alt+A` · currently disabled · menu: Select

````text
{artboard?: index (0-based whole number; the app passes the active one; default, or null: the first)}
````

## `select.anchors` — Select Anchors

currently disabled

````text
{id, anchors: [[subpath, anchor]…], mode: "set"|"add"|"toggle"}
````

## `select.anchorsMany` — Select Anchors

currently disabled

````text
{items: [{id, anchors}], mode?: "set"|"add"|"toggle"|"subtract" (set by default; add: true is mode add), add?: bool (an older way to ask for mode add), openGroups?: bool (true by default; for toggle and subtract)}: toggle selects the anchors not selected and deselects the others, subtract deselects them; a path left with none leaves the selection; a path (or other object) that toggle or subtract changes inside a selected group or compound path starts from all its anchors, unless some of its own are selected: the outermost selected object around it gives way to the objects inside it on the way down, so the rest of the group stays selected. Live objects such as Objects on Path and Live Paint groups stay selected. Set openGroups: false to leave any enclosing group selected
````

## `select.byNote` — Select by Note

currently disabled

````text
{note, caseSensitive?: bool, wholeWord?: bool} select the objects whose Attributes note (attributes.set) holds `note`, without its leading and trailing spaces (1 to 1,024 bytes): anywhere in the note and in any letter case by default; caseSensitive (default false) asks for the same letter case, and wholeWord (default false) for no letter, digit or _ right before or after it. It looks at the objects Select All takes and the objects inside them, leaving out hidden and locked objects and art on a locked artboard; an object whose note matches is selected without the objects inside it. The objects found replace the selection, in paint order. No object found is an error that leaves the selection as it was. Not an undo step; Select > Reselect repeats it. The Actions panel's Select Object step (ui.action.insertSelectObject) runs this → {count, ids} (resulting selection)
````

## `select.color` — Select by Color

currently disabled

````text
{fill?: colour, stroke?: colour (as paint.setFill's color, #rrggbbaa and #rgba refused; at least one)} select the objects whose fill (and stroke) reads as that colour in #rrggbb, as document.inspect reports colours, whatever its swatch or tint; with both, the objects that match both. No object needs to be selected first; Select > Reselect repeats it → {count}
````

## `select.editSaved` — Edit Selection…

currently disabled · menu: Select

````text
{name, newName?: rename, delete?: bool} | {edits: [{name, newName?, delete?}…]} rename or delete saved selections, all in one undo step; names are those before the edit and must stay unique
````

## `select.font` — Select Text by Font

currently disabled

````text
{family, style?, scope?: "document" (default) | {artboards: [index, …] (0-based whole numbers)} | {layers: [id, …] (layers or sublayers)}} select the text objects using the font, the instances of the symbols whose art uses it, the text whose inline graphics draw such a symbol, the objects painted with a pattern whose art uses it (by a visible fill or stroke whose opacity is above 0, a stroke wider than 0) and the objects whose opacity mask uses it (in type that is not hidden or locked in that art), that are not hidden or locked, in a hidden or locked group or layer, or on a locked artboard; a pattern swatch that nothing paints, or a layer's mask, selects nothing; with scope, only those on one of the artboards (as All on Active Artboard takes them: their bounds overlap it or their center is on it) or in one of the layers → {count}
````

## `select.globalEdit` — Start Global Edit

currently disabled · menu: Select

````text
{appearance?: bool, size?: bool, artboards?: "all" | range such as "1, 3-5", includeCanvas?: bool} (each defaults to the Global Edit Options) while Global Edit is off: start it on the one selected object (a path, compound path, symbol instance or group of them), with the objects of the same shape, moved, scaled or rotated copies of it and not reflected ones (for a group: the groups holding objects like its own, at the same places) (and, with `appearance`, the same fill and stroke; with `size`, the same width and height, for a rotated copy before its rotation) on the artboards given (and, with `includeCanvas`, off every artboard), at most 10000 → {active: true, count, ids}; while on: stop it (Escape does the same) → {active: false}
````

## `select.globalEditExclude` — Leave Out of Global Edit

currently disabled

````text
{id} while Global Edit is on: leave the object `id` of the Global Edit (not the one it started from) out of it, as a Shift-click on it with the Selection tool does: it is no longer highlighted and later edits leave it as it is; with fewer than two objects left, Global Edit ends; not an undo step → {active, count, ids} (the objects left in it; none once it has ended)
````

## `select.globalEditOptions` — Global Edit Options

currently disabled

````text
{appearance?: bool, size?: bool, artboards?: "all" | range such as "1, 3-5", includeCanvas?: bool} set the options Start Global Edit matches with (defaults: shape only, all artboards, objects on the canvas included) → {appearance, size, artboards, includeCanvas, count: the objects Start Global Edit would take now (0 unless one supported object is selected)}
````

## `select.inverse` — Inverse

currently disabled · menu: Select

````text
{}
````

## `select.key` — Cancel Key Object

currently disabled

````text
{id?: a selected top-level object (not a layer, a compound-path member or an object inside another selected object); one of two or more or the only one with ruler guides selected (the Selection tool: a click on one object of a selection of several, or of one with guides; on the key again: no id), guide?: index (a selected ruler guide, guide.list, with one or more objects selected: the Selection tool's click on a selected guide; Align lines the objects up on it and the guide stays put), anchor?: [subpath, anchor] with `id` the path (an anchor point selected with Direct Selection beside at least one other point becomes the key anchor: Align and Distribute move the other points relative to it and it stays put; a click without modifiers on an already-selected anchor point makes it the key anchor)} the key object Align aligns to and Distribute Spacing spaces from; without `id` or `guide` it cancels the key, as does a selection that holds only the key and objects inside it (one object, or a group key and its own members) and no ruler guide, or a key guide with no object selected or taken out of the selection, or a key anchor that is deselected, deleted or left as the only selected point; any other id, guide or anchor is an error that leaves the key as it was → {key, guide?, keyAnchor?} (the resulting key object, or null; guide: the key guide, left out without one; keyAnchor: {id, anchor}, left out without one)
````

## `select.magicWand` — Magic Wand

currently disabled

````text
{id, mode?: set|add|subtract} select objects similar to `id` by the Magic Wand settings; subtract takes one inside a selected group out too, and the rest of that group stays selected → {count}
````

## `select.nextAbove` — Next Object Above

shortcut `Cmd+Alt+]` · currently disabled · menu: Select

````text
{}
````

## `select.nextBelow` — Next Object Below

shortcut `Cmd+Alt+[` · currently disabled · menu: Select

````text
{}
````

## `select.none` — Deselect

shortcut `Cmd+Shift+A` · currently disabled · menu: Select

````text
{}
````

## `select.object.allOnSameLayers` — All on Same Layers

currently disabled · menu: Select › Object

````text
{}
````

## `select.object.areaText` — Area Text Objects

currently disabled · menu: Select › Object

````text
{} → {count}
````

## `select.object.bristleBrushStrokes` — Bristle Brush Strokes

currently disabled · menu: Select › Object

````text
{} objects whose topmost stroke has a bristle brush (type bristle in brush.list), whatever the brush is named → {count}
````

## `select.object.brushStrokes` — Brush Strokes

currently disabled · menu: Select › Object

````text
{} → {count}
````

## `select.object.clippingMasks` — Clipping Masks

currently disabled · menu: Select › Object

````text
{}
````

## `select.object.directionHandles` — Direction Handles

currently disabled · menu: Select › Object

````text
{} direct-select every anchor (showing all handles) of the selected paths and the paths inside the selected objects, leaving out paths that are hidden or locked, inside a hidden or locked object or layer, on a template layer, or outside the isolated group or layer → {anchors}
````

## `select.object.hairlineSlivers` — Hairline Slivers…

currently disabled · menu: Select › Object

````text
{width?: pt 0.001..3 (0.03 mm, VectorCraft's own default)} select, in the document or inside the isolated group, the closed paths and compound paths that object.path.cleanUp's hairlineSlivers removes with this sliverWidth: a visible fill, no visible stroke, no effect, and no circle `width` across fits inside the fill; a compound path counts as one object, and hidden and locked objects, objects at 0% opacity and their members, template layers, clipping paths, guides and the members of live and generated art are left out → {count, warning?: how many shapes could not be measured (too complex, or past the run's limit of work) and were left out}
````

## `select.object.notAlignedToPixelGrid` — Not Aligned to Pixel Grid

currently disabled · menu: Select › Object

````text
{} the paths (not guides) and compound paths whose pixel-aligned property (object.setPixelAligned) is off, looking into groups, clip groups, blends, envelopes, repeats and Intertwine groups but not into compound paths → {count}
````

## `select.object.openPaths` — Open Paths

currently disabled · menu: Select › Object

````text
{}
````

## `select.object.pointText` — Point Text Objects

currently disabled · menu: Select › Object

````text
{} → {count}
````

## `select.object.slices` — Slices

currently disabled · menu: Select › Object

````text
{} select every user and object slice → {count}
````

## `select.object.strayPoints` — Stray Points

currently disabled · menu: Select › Object

````text
{}
````

## `select.object.textObjects` — All Text Objects

currently disabled · menu: Select › Object

````text
{}
````

## `select.recall` — Recall Selection

currently disabled · menu: Select

````text
{name} select the objects of a saved selection, leaving out those deleted since and those that are hidden or locked, inside a hidden or locked object or layer, on a template layer, or outside the isolated group or layer → {count}
````

## `select.recall1` — Saved Selection 1

**UI-only** (needs the open VectorCraft window)

````text
{} select the 1. saved selection
````

## `select.recall10` — Saved Selection 10

**UI-only** (needs the open VectorCraft window)

````text
{} select the 10. saved selection
````

## `select.recall11` — Saved Selection 11

**UI-only** (needs the open VectorCraft window)

````text
{} select the 11. saved selection
````

## `select.recall12` — Saved Selection 12

**UI-only** (needs the open VectorCraft window)

````text
{} select the 12. saved selection
````

## `select.recall13` — Saved Selection 13

**UI-only** (needs the open VectorCraft window)

````text
{} select the 13. saved selection
````

## `select.recall14` — Saved Selection 14

**UI-only** (needs the open VectorCraft window)

````text
{} select the 14. saved selection
````

## `select.recall15` — Saved Selection 15

**UI-only** (needs the open VectorCraft window)

````text
{} select the 15. saved selection
````

## `select.recall16` — Saved Selection 16

**UI-only** (needs the open VectorCraft window)

````text
{} select the 16. saved selection
````

## `select.recall17` — Saved Selection 17

**UI-only** (needs the open VectorCraft window)

````text
{} select the 17. saved selection
````

## `select.recall18` — Saved Selection 18

**UI-only** (needs the open VectorCraft window)

````text
{} select the 18. saved selection
````

## `select.recall19` — Saved Selection 19

**UI-only** (needs the open VectorCraft window)

````text
{} select the 19. saved selection
````

## `select.recall2` — Saved Selection 2

**UI-only** (needs the open VectorCraft window)

````text
{} select the 2. saved selection
````

## `select.recall20` — Saved Selection 20

**UI-only** (needs the open VectorCraft window)

````text
{} select the 20. saved selection
````

## `select.recall21` — Saved Selection 21

**UI-only** (needs the open VectorCraft window)

````text
{} select the 21. saved selection
````

## `select.recall22` — Saved Selection 22

**UI-only** (needs the open VectorCraft window)

````text
{} select the 22. saved selection
````

## `select.recall23` — Saved Selection 23

**UI-only** (needs the open VectorCraft window)

````text
{} select the 23. saved selection
````

## `select.recall24` — Saved Selection 24

**UI-only** (needs the open VectorCraft window)

````text
{} select the 24. saved selection
````

## `select.recall25` — Saved Selection 25

**UI-only** (needs the open VectorCraft window)

````text
{} select the 25. saved selection
````

## `select.recall3` — Saved Selection 3

**UI-only** (needs the open VectorCraft window)

````text
{} select the 3. saved selection
````

## `select.recall4` — Saved Selection 4

**UI-only** (needs the open VectorCraft window)

````text
{} select the 4. saved selection
````

## `select.recall5` — Saved Selection 5

**UI-only** (needs the open VectorCraft window)

````text
{} select the 5. saved selection
````

## `select.recall6` — Saved Selection 6

**UI-only** (needs the open VectorCraft window)

````text
{} select the 6. saved selection
````

## `select.recall7` — Saved Selection 7

**UI-only** (needs the open VectorCraft window)

````text
{} select the 7. saved selection
````

## `select.recall8` — Saved Selection 8

**UI-only** (needs the open VectorCraft window)

````text
{} select the 8. saved selection
````

## `select.recall9` — Saved Selection 9

**UI-only** (needs the open VectorCraft window)

````text
{} select the 9. saved selection
````

## `select.remove` — Remove from Selection

currently disabled

````text
{id} or {ids: [id…]}: each one leaves the selection; one inside a selected group or compound path (Direct Selection's Shift-click on it) leaves it too, and the rest of that group stays selected: the outermost selected object around it gives way to the objects inside it on the way down, leaving out hidden and locked objects. When one target contains another, the targets are applied in the order given. An id that is neither selected nor inside a selected object is left alone; all ids must be non-negative integers naming existing objects → {count, ids} (resulting selection)
````

## `select.reselect` — Reselect

shortcut `Cmd+6` · currently disabled · menu: Select

````text
{}
````

## `select.same.appearance` — Appearance

currently disabled · menu: Select › Same

````text
{}
````

## `select.same.appearanceAttribute` — Appearance Attribute

currently disabled · menu: Select › Same

````text
{item?: appearance item index (0-based whole number; default: the Appearance panel's active item)} the objects sharing an appearance attribute of the first selected object: its fill or stroke at the chosen item, else its first effect, else its topmost fill. In isolation within a compound path, the active item matches the appearance that draws each member, and an explicit `item` matches the member's own stack. Ordinary object selections match the appearance that draws compound members, including within isolated compound shapes. Selected type paths supply their own fill or stroke
````

## `select.same.blendingMode` — Blending Mode

currently disabled · menu: Select › Same

````text
{}
````

## `select.same.fillAndStroke` — Fill & Stroke

currently disabled · menu: Select › Same

````text
{} the objects with the first selected object's fill and stroke colours (tints, compound paths and Live Paint faces as select.same.fillColor)
````

## `select.same.fillColor` — Fill Color

currently disabled · menu: Select › Same

````text
{} the objects filled with the first selected object's fill colour (any tint of its global or spot swatch, the same tint with prefs selectSameTintPercent); a member path of a compound path selected first compares as its compound path, except in isolation mode inside that compound path; from a Live Paint face, the faces of its Live Paint group only, and from any other object, no Live Paint face; every select.same command that compares with the first selected object passes over a selected object that is hidden or locked, on a template layer or outside the isolated group
````

## `select.same.fontFamily` — Font Family

currently disabled · menu: Select › Same

````text
{} → {count}
````

## `select.same.fontFamilyStyle` — Font Family & Style

currently disabled · menu: Select › Same

````text
{} → {count}
````

## `select.same.fontFamilyStyleSize` — Font Family, Style & Size

currently disabled · menu: Select › Same

````text
{} → {count}
````

## `select.same.fontSize` — Font Size

currently disabled · menu: Select › Same

````text
{} → {count}
````

## `select.same.graphicStyle` — Graphic Style

currently disabled · menu: Select › Same

````text
{} select objects that share the first selected object's graphic style. Compound members match by the style that draws them, except that paths in an isolated compound path match by their own links.
````

## `select.same.linkBlockSeries` — Link Block Series

currently disabled · menu: Select › Same

````text
{} select every frame of the threads of the selected type objects (and of the type inside selected groups); type in no thread selects itself; type and frames that are hidden or locked, inside a hidden or locked object or layer, on a template layer, or outside the isolated group or layer neither count as selected nor are selected → {count}
````

## `select.same.opacity` — Opacity

currently disabled · menu: Select › Same

````text
{}
````

## `select.same.shapeType` — Shape

currently disabled · menu: Select › Same

````text
{}
````

## `select.same.strokeColor` — Stroke Color

currently disabled · menu: Select › Same

````text
{} the objects stroked with the first selected object's stroke colour (tints and compound paths as select.same.fillColor)
````

## `select.same.strokeWeight` — Stroke Weight

currently disabled · menu: Select › Same

````text
{}
````

## `select.same.symbolInstance` — Symbol Instance

currently disabled · menu: Select › Same

````text
{} select the instances of the symbol of the first selected object that can be selected, including a group member selected on its own; when that object is not a symbol instance, such as a group, nothing is selected; objects that are hidden or locked, inside a hidden or locked object or layer, on a template layer, on a locked artboard while nothing is isolated (new art while it stays selected excepted), or outside the isolated group or layer are passed over → {count}
````

## `select.same.textFillAndStrokeColor` — Text Fill & Stroke Color

currently disabled · menu: Select › Same

````text
{} select the type objects with characters whose fill and stroke both match the first character of the first selected type → {count}
````

## `select.same.textFillColor` — Text Fill Color

currently disabled · menu: Select › Same

````text
{} → {count}
````

## `select.same.textStrokeColor` — Text Stroke Color

currently disabled · menu: Select › Same

````text
{} → {count}
````

## `select.save` — Save Selection…

currently disabled · menu: Select

````text
{name?} save the current selection under a name, in the document (default "Selection N"; an existing name is replaced; at most 25, names up to 255 characters) → {name}
````

## `select.savedList` — Saved Selections

currently disabled

````text
{} → [name…] for the active document
````

## `select.segments` — Select Segments

currently disabled

````text
{id, segments: [[subpath, segment]…], mode?: "set"|"add"|"toggle"} select path segments; their endpoints move with them, Delete removes only their connections
````

## `select.set` — Select Objects

currently disabled

````text
{ids: [id…]} all ids must be non-negative integers naming existing objects → {count, ids} (resulting selection)
````

## `select.similar` — Select Similar Objects

currently disabled

````text
{by?: "all"|"fillColor"|"fillAndStroke"|"strokeColor"|"strokeWeight"|"opacity"|"blendingMode"|"appearance"|"graphicStyle"|"shapeType"|"symbolInstance"} the Control bar's Select Similar Objects button and its menu: selects the objects like the first selected object by `by`, running the select.same command of that name; `all` selects the objects with its fill and stroke colours, stroke weight, opacity and blending mode (tints, compound paths and Live Paint faces as select.same.fillColor). A `by` given is kept for the session once the selection is made; without it, the kept one (`all` until one is given). Any other `by` is an error that keeps the selection and the kept attribute → {count, by}
````

## `select.storedPath` — Select Path

currently disabled

````text
{id: object id, fingerprint: text ("v1:" and 16 lowercase hex digits)} the Actions panel's Select Path step: select only the path or compound path `id` when its fingerprint (a hash of its kind, fill rule and anchors, its members' for a compound path) is still `fingerprint` and it can be selected: not hidden or locked, nor in a hidden or locked layer or group, a template layer or on a locked artboard, and inside the isolated object in isolation mode. A missing object, another kind of object, a path whose kind, fill rule or anchors changed, or one that cannot be selected is an error, and the selection stays as it was → {count, ids} (the resulting selection)
````

## `select.toggle` — Toggle Selection

currently disabled

````text
{id} or {ids: [id…]}: each selected one leaves the selection, the others join it; all ids must be non-negative integers naming existing objects → {count, ids} (resulting selection)
````

## `select.typePath` — Select Type Path

currently disabled

````text
{ids: [id…], mode?: "set"|"add"|"toggle" (set by default)} select the type path of area type or type on a path, as Direct Selection does with a click on an area's frame or on an anchor of its frame or of a path type's path, and Group Selection with a click on an area's frame. While only type paths are selected, paint.setFill, paint.setStroke, paint.none, paint.swap, paint.default, paint.invert, paint.complement, paint.editGradient, paint.setGradientGeom, stroke.set, stroke.setAdvanced, stroke.widthProfile.set, stroke.weightUp, stroke.weightDown and appearance.setItem without ids or id paint the type paths (drawn behind the characters) instead of the characters, and paint.proxies shows their paint. add and toggle keep the type paths already selected; removing selected type paths keeps the remaining type paths in this mode, and selecting ordinary objects ends it. Attaching selected type to perspective ends type path mode and keeps the object selection. Point type, type in perspective, other objects and targets that are hidden, locked or outside the isolated object are errors that leave the selection unchanged → {count, ids} (resulting selection)
````

## `select.update` — Update Selection

currently disabled · menu: Select

````text
{} make the saved selection last recalled (`select.recall`) hold the selected objects instead of its own, in one undo step → {name}
````
