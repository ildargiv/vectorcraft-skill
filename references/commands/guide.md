# `guide` — 6 commands

[← command index](../commands-index.md)

## `guide.add` — Add Guide

currently disabled

````text
{vertical: bool, pos: pt (x for vertical, y for horizontal), artboard?: index (0-based whole number; an artboard guide: it runs across that artboard only and moves, is copied and is deleted with it; default: a canvas guide, across the whole canvas), layer?: id (the layer it is on, shown, hidden, locked and deleted with it; default the current layer)} → {index}
````

## `guide.list` — Guides

currently disabled

````text
{} → [{index, id (its node, which `layer.setProps` hides or locks on its own), vertical, pos, angle?: deg (an angled guide's, counter-clockwise from horizontal; its pos is its line's distance from the page origin, measured square to the line), selected, artboard?: index (an artboard guide's), layer?: id (the layer it is on), hidden, locked (its own visibility and lock), shown, editable (it and its layer shown and unlocked)}…] the ruler guides
````

## `guide.move` — Move Guide

currently disabled

````text
{index, pos: pt} | {dx?, dy?: pt, copy?: bool, interpolate?: bool (with art selected too: as object.move's)} put ruler guide `index` at `pos`, or move the selected guides (vertical ones by dx, horizontal ones by dy, angled ones by the part of the move square to their line); copy leaves them and selects the moved copies
````

## `guide.remove` — Remove Guide

currently disabled

````text
{index?, indexes?: [index…] (at most 10,000)} delete ruler guide `index` (or guides `indexes`, as dragging their rows onto the Layers panel's trash does), else the selected ones (as Delete / edit.clear does), in one undo step; give `index` or `indexes`, not both, and an index given twice counts once; a hidden or locked guide, or one on a hidden or locked layer, is an error → {count}
````

## `guide.select` — Select Guides

currently disabled

````text
{indexes: [index…] (at most 10,000), toggle?: bool} select ruler guides on their own (deselecting the art); toggle adds or removes them instead, keeping the selected art (a Shift-click on a guide) → {selected: [index…]}
````

## `guide.setLayer` — Move Guide to Layer

currently disabled

````text
{index?, indexes?: [index…] (at most 10,000), layer: id} put ruler guide `index` (or guides `indexes`), else the selected guides, on layer `layer` (a layer or sublayer), as dragging their rows onto that layer's row in the Layers panel does; give `index` or `indexes`, not both, and an index given twice counts once → {count}
````
