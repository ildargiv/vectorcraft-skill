# `shaper` — 5 commands

[← command index](../commands-index.md)

## `shaper.expand` — Expand Shaper Group

currently disabled · menu: Object › Shaper

````text
{id? (default: selection)} keep the visible result as ordinary paths → {id}
````

## `shaper.release` — Release Shaper Group

currently disabled · menu: Object › Shaper

````text
{id? (default: selection)} restore the original paths → {ids}
````

## `shaper.releaseSource` — Remove from Shaper Group

currently disabled

````text
{source: id, group?: id (default: the Shaper Group that holds `source`)} take one original shape out of its Shaper Group: it becomes a path just above the group, keeps its look and is selected, and Construction mode ends; the group's result is computed again from the shapes left, and a group left with none is removed. In Construction mode, a Selection-tool move that ends with an original shape wholly outside the bounds the group's original shapes had does the same in the move's undo step (object.transform's `releaseOutside`) → {id}
````

## `shaper.scribble` — Shaper

currently disabled

````text
{points: [[x,y]…], ids?: [id…] (default: two or more selected objects as-is, even outside isolation, else nearby art within isolation), tolerance?: pt (4)} interior scribbles remove fills; scribbles through several regions merge with the origin fill; ending outside removes fills and boundary strokes; outside scribbles erase stroke pieces. Originals remain editable; in Construction mode or with an original source isolated, the enclosing Shaper Group is replaced and source isolation ends; isolated compound members are refused, isolate the whole compound first → {id, regions, strokes}
````

## `shaper.select` — Select Shaper Face

currently disabled

````text
{point: [x,y], source?: bool, tolerance?: pt (3)} click selects a group, then a face; with the group or one of its faces selected, a click within tolerance of an original shape's outline enters construction isolation and selects that original; source enters construction isolation and selects an original (while an opacity mask or a pattern is edited, it selects the original and the editing layer stays isolated); while a group's originals are isolated, it selects one of that group's originals; in any other isolation mode, only groups in the isolated object are selected → {id}
````
