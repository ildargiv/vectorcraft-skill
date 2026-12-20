# `transparency` — 17 commands

[← command index](../commands-index.md)

## `transparency.disableOpacityMask` — Disable Opacity Mask

currently disabled · menu: Window › Transparency

````text
{id?|ids?} keep the mask but stop applying it
````

## `transparency.editOpacityMask` — Edit Opacity Mask

currently disabled · menu: Window › Transparency

````text
{id?} edit the mask art of `id` (default: the first selected object with a mask) in place, as clicking the mask thumbnail in the Transparency panel does; refused in isolation mode and in pattern editing mode → {layer}
````

## `transparency.enableOpacityMask` — Enable Opacity Mask

currently disabled · menu: Window › Transparency

````text
{id?|ids?}
````

## `transparency.info` — Transparency Info

currently disabled

````text
{id?|ids?} → {ids, opacity: 0..100, blend, isolate, knockout: "on"|"off"|"neutral", knockoutShape, editingMask, pageIsolatedBlending, pageKnockoutGroup} the Transparency panel's values for `ids`, the selection, or the object whose mask is being edited. A value is null where those objects differ (or there are none). Without ids or id, with an object of a dynamic symbol instance selected by Direct Selection, opacity and blend are that object's for this instance, as transparency.set changes them; editingMask is the id of the object whose mask is being edited, or null; the page values are the document's
````

## `transparency.linkOpacityMask` — Link Opacity Mask

currently disabled · menu: Window › Transparency

````text
{id?|ids?}
````

## `transparency.makeOpacityMask` — Make Opacity Mask

currently disabled · menu: Window › Transparency

````text
{ids?, clip?, invert?} the topmost of the selected objects (or of `ids`) becomes the mask of the others (grouped if several; a layer among several stands for its art, so the topmost object of a layer on top is the mask; an object in `ids` that is hidden, locked or on a locked artboard is refused). One object gets an empty mask and enters mask editing: draw the mask, then transparency.stopEditingOpacityMask; one target (an object or a layer) is refused in isolation mode and in pattern editing mode → {id, editing}
````

## `transparency.opacityMaskInfo` — Opacity Mask Info

currently disabled

````text
{id?|ids?} → [{id, clip, invert, disabled, linked, art}] the opacity masks of `ids`, the selection, or the object whose mask is being edited
````

## `transparency.releaseOpacityMask` — Release Opacity Mask

currently disabled · menu: Window › Transparency

````text
{id?|ids?} put the mask art back above each masked object (default: the selection, or the object whose mask is being edited, which leaves mask editing)
````

## `transparency.set` — Transparency

currently disabled · menu: Window › Transparency

````text
{ids?|id?, opacity?: 0..100, blend?: name, isolate?, knockout?: "on"|"off"|"neutral"|bool (true = on, false = neutral), knockoutShape?: bool, item?: appearance item index|null, target?: "object"|"contents", aligned?: bool (index and item are rows of the stack of the first of ids, else of the first selected object's reference stack (see docs/mcp.md for compound members and Contents edits): each other target edits its equal one, as the Appearance panel does for a mixed selection; with the art of a graph design in a series given first, rows of the art's stack: docs/mcp.md)} for `ids`, the selection, or the object whose opacity mask is being edited; opacity and blend go to the targeted fill/stroke item (omitted: the Appearance panel's active item, else the objects; when every target is a gradient mesh with points picked by the Mesh tool, Direct Selection or the Lasso, those points take the opacity themselves). Object flag edits with no opacity or blend do not require the reference object among the targets. An explicit aligned item index must exist in the reference stack, including a graph design's stack. With only type paths selected and no ids or id (saved steps replay null targets as omitted), an explicit or active item is required: only opacity and blend of that row are supported, matched by kind and rank in paint order from the first listed type path, skipping paths without that row; a missing first row, invalid blend names or non-string blends, requests with neither opacity nor blend (saved steps replay null opacity as omitted), object transparency, object-only keys and target contents are refused. With an object of a dynamic symbol instance selected by Direct Selection and no ids, id or item, opacity and blend change that object for this instance only (isolate, knockout, knockoutShape, aligned and target are refused). On a path directly in a graph series (for a fill or stroke item, a series group's id stands for those paths), the graph also stores the opacity and blend mode of the object and of the topmost visible fill and stroke, and on a series group without an item, the group's own opacity, blend mode, isolate, knockout and knockoutShape (exceptions: docs/mcp.md); on a graph label, or a graph's axis line, tick mark or radar ring (for a fill or stroke item, a graph's Axes group stands for the lines and labels directly in it, its Legend group for the labels; when their rows differ, `item` needs `aligned` and is a row of the backmost one), the graph stores that object's opacity and blend mode for every label or line of its kind, and with `item` its topmost visible fill and stroke rows too
````

## `transparency.setOpacityMask` — Opacity Mask Options

currently disabled

````text
{id?|ids?, clip?, invert?, disabled?, linked?} change the opacity masks of `ids`, the selection, or the object whose mask is being edited
````

## `transparency.stopEditingOpacityMask` — Stop Editing Opacity Mask

currently disabled · menu: Window › Transparency

````text
{} leave mask editing (the object thumbnail) → {id}
````

## `transparency.toggleNewMasksClipping` — New Opacity Masks Are Clipping

menu: Window › Transparency

````text
{value?} → {value}
````

## `transparency.toggleNewMasksInverted` — New Opacity Masks Are Inverted

menu: Window › Transparency

````text
{value?} → {value}
````

## `transparency.togglePageIsolatedBlending` — Page Isolated Blending

currently disabled · menu: Window › Transparency

````text
{value?} make the page an isolated group (default: toggle): blend modes of top-level objects don't blend with what lies under the page; saved with the document and written to PDF → {value}
````

## `transparency.togglePageKnockoutGroup` — Page Knockout Group

currently disabled · menu: Window › Transparency

````text
{value?} make the page a knockout group (default: toggle): its layers (the contents of neutral layers) hide what they cover instead of showing it through their transparency; saved with the document and written to PDF → {value}
````

## `transparency.unlinkOpacityMask` — Unlink Opacity Mask

currently disabled · menu: Window › Transparency

````text
{id?|ids?} the object moves without its mask
````

## `transparency.viewOpacityMask` — View Opacity Mask

currently disabled · menu: Window › Transparency

````text
{on?: bool (default: toggle), id?} show only the opacity mask of `id` (default: the object whose mask is edited, else the first selected object with a mask) on the canvas, as greyscale coverage, and edit it, as Alt-clicking the mask thumbnail does; off shows the artwork again (still editing); refused in isolation mode and in pattern editing mode → {on, id}
````
