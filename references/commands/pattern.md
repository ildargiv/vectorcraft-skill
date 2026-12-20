# `pattern` — 5 commands

[← command index](../commands-index.md)

## `pattern.delete` — Delete Pattern

currently disabled

````text
{name} delete a pattern and its swatches; every paint of it, new art's fill and stroke included, becomes none → {unpainted: the number of document paints cleared}
````

## `pattern.list` — List Patterns

currently disabled

````text
{} → {patterns: [{name, tileType, width, height, ...}], editing?}
````

## `pattern.options` — Pattern Options

currently disabled · menu: Window › Pattern Options

````text
{name? (default: the pattern being edited), newName? (trimmed; blank: the name is kept), tileType?, brickOffset?, width?, height?, proportional?: bool (a new width changes the height in proportion, or a height given alone the width, as the Pattern Options panel's Constrain Width and Height Proportions link does), hSpacing?, vSpacing?, sizeTileToArt?: bool, moveTileWithArt?: bool (in pattern editing mode, a move of all of the tile art moves the tile with it; off for a new pattern), overlap?: {h: left|right, v: top|bottom}, copies?: 3|5|7|9, dimCopies?: %, showTileEdge?: bool, showSwatchBounds?: bool (outline the part of the tiling the swatch repeats, dashed)}
````

## `pattern.placeArt` — Place Pattern Art

currently disabled

````text
{name, x?, y?} place a copy of pattern `name`'s tile art, as dragging its swatch from the Swatches panel onto an empty part of the canvas does: one group with an unpainted rectangle of the tile at its back, centered on (x, y) (default: the center of the first artboard) in the layer new art goes into, and selected; object.pattern.replaceArt reads the rectangle back as the tile; the pattern does not change; one undo step; refused while a pattern is edited and for a pattern with no art → {id}
````

## `pattern.transform` — Transform Patterns

currently disabled

````text
{ids?|id?, matrix: [a,b,c,d,e,f]} transform only the pattern placement of the objects' pattern paints (Transform Patterns)
````
