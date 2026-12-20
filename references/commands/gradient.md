# `gradient` — 6 commands

[← command index](../commands-index.md)

## `gradient.presets.apply` — Apply Gradient Preset

currently disabled

````text
{name: a preset's name (gradient.presets.list), stroke?, item?, ids?|id?, defaultsOnly?, target? (as paint.editGradient)} give the gradient behind the active proxy (or the targeted fill or stroke) the preset's type, stops, method, spread and repeats (a freeform preset's: the first three), and a fill its dither, keeping its placement; a solid or no paint becomes the gradient. One undo step, as paint.editGradient (while the Live Paint Bucket, or for a fill the Shape Builder, is the active tool and no ids, id or item are given (a null ids or id counts as none), or `defaultsOnly: true` is given, only the default changes, by the active proxy) → {name, ids: the objects painted (none: only the default changed)}
````

## `gradient.presets.delete` — Delete Gradient Preset

currently disabled

````text
{name?: a saved preset (default: the saved preset the active proxy's gradient is)} remove a saved preset; built-in presets can't be deleted, and painted art keeps its gradient → {deleted}
````

## `gradient.presets.list` — Gradient Presets

````text
{} → {presets: [{name, library: the built-in library (theme) it comes from, null for a saved one, builtIn, gradient: {kind, stops, method?, dither?, spread?, repeats?} (as paint.setFill's `gradient`)}]} the Gradient panel's presets: the built-in ones by library, then the saved ones; names are unique
````

## `gradient.presets.save` — Save Gradient Preset

currently disabled

````text
{name?: (default: a new "Gradient Preset N"; unique, any case, and not a built-in preset's)} save the gradient behind the active proxy (paint.toggleActive picks Fill or Stroke) as a preset, kept with the preferences: its type, stops, method, dither, spread and repeats (stops linked to a swatch keep their colour, unlinked) → {name}
````

## `gradient.selectMidpoint` — Select Gradient Midpoint

````text
{index: index of the stop the midpoint follows (0 = between the first two stops) | null to clear} select the midpoint diamond between stop `index` and the next stop of the gradient behind the active proxy, as a click on it in the Gradient panel does, and with an index clear the selected stop when it is on the same gradient, the stop a running preview shows as selected included (null clears only the midpoint): the panel's Location field then shows and sets that midpoint; Undo selects the midpoint that was selected before the step it undoes, and Redo the midpoint that was selected before that Undo; null clears the midpoint on a gradient of any kind; refused with an index on a freeform gradient unless the proxy in front shows the Live Paint Bucket's default paint or the Shape Builder's default fill, and with either value while an object of a symbol instance's art is selected, except while the proxy in front shows the default paint that way → {index}
````

## `gradient.selectStop` — Select Gradient Stop

````text
{index: stop index (0 = the start) | null to clear} select a stop of the gradient behind the active proxy (the first selected object's, else the default paint; the default paint's while the Live Paint Bucket, or with the Fill proxy in front the Shape Builder, is the active tool), and with an index clear the selected midpoint (`gradient.selectMidpoint`) when it is on the same gradient (null clears only the stop): the stop the Gradient tool's annotator, the Gradient and Color panels and Delete/arrow keys act on; Undo selects the stop that was selected before the step it undoes, and Redo the stop that was selected before that Undo; refused while an object of a symbol instance's art is selected, except while the proxy in front shows the default paint that way → {index}
````
