# `graphicStyle` — 18 commands

[← command index](../commands-index.md)

## `graphicStyle.addFromLibrary` — Add to Graphic Styles

currently disabled · menu: Window › Graphic Style Libraries

````text
{library: id or name, name? | names?: [style names in the library] (default: all of it), apply?: false (also apply the first one to `ids` or the selection, if any, as graphicStyle.apply), add?: false (with apply: add its appearance on top, as Alt-click), ids?} copy library styles into the document's Graphic Styles as one undo step (with the apply). A style the document already has (same name and look) isn't added again; a name taken by another style gets a number ("Halo 2"). The patterns they paint with come along (a name taken by another pattern or swatch gets a number) → {library, added: [names in the document], existing: [names already there], applied?: name}
````

## `graphicStyle.apply` — Apply Graphic Style

currently disabled · menu: Window › Graphic Styles

````text
{name, add?: bool, ids?|id? (layers too), target?: "object"|"contents"} give the objects (default: the selection; a group or layer itself, its fills and strokes painting its members and its effects applying to them as one piece; target contents: the objects inside instead) the style's appearance, opacity, blend mode, isolate and knockout, and link them to it (placed gradients land at the same place relative to each object's bounds); add: true (Alt-click) adds its fills, strokes and effects on top of the existing appearance instead and unlinks. In the contents of a Live Paint group, each face takes only the style's fills and each edge only its strokes, and neither is linked. On a path directly in a graph series (a series group's id stands for those paths), the graph also stores the paint, weight, opacity and blend mode of the topmost visible fill and stroke (with `add`: of the kinds of row the style shows) and, without `add`, the object's opacity and blend mode (exceptions, and the art of a graph design in a series, which is left out: docs/mcp.md); on a graph label, or a graph's axis line, tick mark or radar ring (a graph's Axes group stands for the lines and labels directly in it, its Legend group for the labels), the graph stores that object's topmost visible fill and stroke rows (with `add`: of the kinds of row the style shows) and, without `add`, its object opacity and blend mode for every label or line of its kind. With nothing selected (and no ids) the next object drawn takes the style instead (see appearance.newArt) → {newArt: true}
````

## `graphicStyle.breakLink` — Break Link to Graphic Style

currently disabled · menu: Window › Graphic Styles

````text
{ids?|id?, target?: "object"|"contents"} unlink the objects (default: the selection) from their graphic style; they keep their look. A graph series group's id stands for the group and the paths directly in it, a graph's Axes group for the group and its lines and labels, and its Legend group for the group and its labels
````

## `graphicStyle.delete` — Delete Graphic Style

currently disabled · menu: Window › Graphic Styles

````text
{name} | {names: [name…]} delete styles; their objects keep their look but are unlinked
````

## `graphicStyle.duplicate` — Duplicate Graphic Style

currently disabled · menu: Window › Graphic Styles

````text
{name} a copy of the style at the end of the list, named `<name> copy` (`<name> copy 2`… when that is taken); no object is linked to it → {name}
````

## `graphicStyle.libraries` — Graphic Style Libraries

````text
{} → {libraries: [{id, name, category: "builtIn"|"user" (User Defined: the .vcstyles files in the user library folder, rescanned now)|"loaded" (graphicStyle.loadLibrary), count, path?}], userFolder} every graphic style library the library panel opens, in menu order
````

## `graphicStyle.library` — Graphic Style Library

````text
{library: id or name} → {id, name, category, styles: [{name, fill, stroke, strokeWidth, fills, strokes, effects: [effect id…], opacity, blend, isolate, knockout}] (as graphicStyle.list)}
````

## `graphicStyle.list` — List Graphic Styles

currently disabled

````text
{} → {styles: [{id, name, fill, stroke, strokeWidth, fills, strokes, effects: [effect id…], opacity: 0..100, blend, isolate, knockout: "on"|"off"|"neutral", linked: [object ids]}], selected: the style the selection's style source is linked to (see graphicStyle.new), or null, overrideCharColor}
````

## `graphicStyle.loadLibrary` — Other Library…

menu: Window › Graphic Style Libraries

````text
{path? | data?: file text | dataBase64?, name?: file name (default: the path's)} load a .vcstyles library, or the graphic styles of any document VectorCraft opens (see document.formats), for the library panel (Window → Graphic Style Libraries lists it until the app quits; a file of the user library folder, or a file with the same extension and bytes as one there, opens as that User Defined library; a .ai or EPS style painting with one of the file's gradients by name takes it at the style's angle, fitted to each object it is applied to, VectorCraft's own placement; a .ai or EPS whose style list names styles none of which can be read is refused with its import notes) → {library: id, name, count}
````

## `graphicStyle.merge` — Merge Graphic Styles

currently disabled · menu: Window › Graphic Styles

````text
{names: [name…] (two or more), name?} add a style combining the styles' fills, strokes and effects (each style's on top of the ones before it) with the first one's opacity, blend mode, isolate and knockout → {name}
````

## `graphicStyle.move` — Move Graphic Style

currently disabled

````text
{name, to: index} move the style to position `to` of the list (0 = first, clamped), as dragging it in the Graphic Styles panel does
````

## `graphicStyle.new` — New Graphic Style

currently disabled · menu: Window › Graphic Styles

````text
{name?, id?} a style from object `id` or the selection's style source (requires selected objects): the targeted object or layer, else the first selected object's appearance owner or its outermost selected ancestor. Captures its appearance, opacity, blend mode, isolate and knockout (a group without fills or strokes of its own lends its topmost object's, type its characters'; a graph series group with no fill, stroke, effect, opacity, blend mode, isolation, knockout or style link of its own stands for the topmost path directly in it, and a graph's Axes or Legend group with none of these for its topmost line or label; placed gradients are kept relative to its bounds); links the object, unless it is the art of a graph design in a series. Names are made unique → {name}
````

## `graphicStyle.redefine` — Redefine Graphic Style

currently disabled · menu: Window › Appearance

````text
{name?, id?} | {name, from} replace the style (default: the one the object was last linked to) with the look of object `id` or the selection's style source (see graphicStyle.new) (a graph series group with no fill, stroke, effect, opacity, blend mode, isolation, knockout or style link of its own: the topmost path directly in it; a graph's Axes or Legend group: its topmost line or label); the objects still linked to it update, and that object becomes linked. With `from`, the style takes the look of the style named `from` (its fills, strokes, effects, opacity, blend mode, isolate and knockout) and keeps its own name and place; `from` and the objects linked to it stay as they are, `from` naming the style itself or a style with the same look changes nothing, and `from` with `id` is an error. The art of a graph design in a series keeps its look and is unlinked, as the source or as a linked object. A linked graph series group passes the style to the paths directly in it, a linked Axes group to its lines and labels and a linked Legend group to its labels, other than the source, paths linked to the style whose look was edited and members linked to another style, and is left cleared (as appearance.clear) and unlinked. On a linked path directly in a graph series, the graph also stores the paint, weight, opacity and blend mode of the topmost visible fill and stroke and the object's opacity and blend mode (exceptions: docs/mcp.md); on a graph label, or a graph's axis line, tick mark or radar ring (a graph's Axes group stands for the lines and labels directly in it, its Legend group for the labels), the graph stores that object's topmost visible fill and stroke rows and object opacity and blend mode for every label or line of its kind → {name}
````

## `graphicStyle.rename` — Rename Graphic Style

currently disabled · menu: Window › Graphic Styles

````text
{name, to} (Graphic Style Options; names are unique and linked objects stay linked) → {name}
````

## `graphicStyle.saveLibrary` — Save Graphic Style Library…

currently disabled · menu: Window › Graphic Styles

````text
{path?, names?: [style names] (default: all), name?: library name (default: the document's), user?: false (save into the user library folder, listed under User Defined)} save the document's graphic styles as a .vcstyles library (JSON: the styles, unlinked from swatches, and the patterns they paint with); refuses to save a style whose pattern tile contains an image or placed document → {path, count, library?: id when saved to the user folder}; without path or user → {data: the file's text, count}
````

## `graphicStyle.setOptions` — Graphic Styles Options

````text
{overrideCharColor?: bool} Override Character Color (the preference `overrideCharColor`, on by default): applying a style to type replaces its characters' fill and stroke with the style's fills and strokes → {overrideCharColor}
````

## `graphicStyle.sortByName` — Sort by Name

currently disabled · menu: Window › Graphic Styles

````text
{} sort the styles by name (the Default Graphic Style stays first)
````

## `graphicStyle.unused` — Select All Unused

currently disabled · menu: Window › Graphic Styles

````text
{} → {names: [the styles no object is linked to]} (the panel selects them)
````
