# `flattener` — 6 commands

[← command index](../commands-index.md)

## `flattener.presets.delete` — Delete Transparency Flattener Preset

````text
{name} delete a saved preset (built-in ones stay) → {deleted: name}
````

## `flattener.presets.export` — Export Transparency Flattener Presets

````text
{names?: [preset names, built-in ones too] (default: every saved preset), path?} write the presets as a .vcflattener file (JSON) → {path, count}; without path → {data: the file's text, count}
````

## `flattener.presets.import` — Import Transparency Flattener Presets

````text
{path? | data?: file text | dataBase64?, replace?: false (replace saved presets of the same names; else the imported ones get a number)} add the presets of a .vcflattener file (as flattener.presets.export writes) to the saved ones → {imported: [names]}
````

## `flattener.presets.list` — Transparency Flattener Presets

````text
{} → {presets: [{name, builtIn, options}]} the built-in presets (High, Medium and Low Resolution), then the saved ones; any of these names works as `preset` wherever flattener options are taken
````

## `flattener.presets.save` — Save Transparency Flattener Preset

````text
{name?: (default: a new "Flattener Preset N"), newName?: rename it, preset?: the preset to start from (default: the saved preset `name`, else medium), …options (the flattener preset keys of object.flattenTransparency, at the top level or in `options`)} create or change a saved preset (built-in ones can't change) → {name, options, created}
````

## `flattener.preview` — Flattener Preview

currently disabled

````text
{highlight?: "none"|"rasterizedRegions" (areas the raster/vector balance rasterizes whole)|"transparentObjects"|"allAffected"|"expandedPatterns" (pattern art taking part)|"outlinedStrokes"|"outlinedText"|"allRasterized" (default none), overprints?: "preserve"|"simulate"|"discard" (simulate and discard flatten without preserveOverprints), preset?, …flattener preset options as object.flattenTransparency, ids?|id?: (default: the whole document), trimInnerStrokeLobes?: bool (default: the General preference)} what flattening would do, without changing anything → {highlight, regions: [{bounds: {x, y, width, height}, id?}] (the highlighted objects, or areas), counts: {transparentObjects, allAffected, expandedPatterns, outlinedStrokes, outlinedText, rasterizedRegions, allRasterized, vectorRegions}, options, warning?: a stroke outline was too complex to trim}
````
