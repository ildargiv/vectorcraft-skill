# `charStyle` — 11 commands

[← command index](../commands-index.md)

## `charStyle.apply` — Apply Character Style

currently disabled

````text
{name, clearOverrides?, ids?|id?, start?, end? (id with start and end: a Type tool range; character styles style it, paragraph styles apply to the paragraphs it touches)} → {count}
````

## `charStyle.delete` — Delete Character Style

currently disabled · menu: Window › Type › Character Styles

````text
{name} | {names: [name…]} delete styles in one undo step (text keeps its look; never the Normal style)
````

## `charStyle.duplicate` — Duplicate Character Style

currently disabled · menu: Window › Type › Character Styles

````text
{name} → {name}
````

## `charStyle.edit` — Edit Character Style

currently disabled

````text
{name, to, attrs: {…}} replace name and sparse attributes in one undo step; [Normal Character Style] takes only `to` equal to `name`; users keep local overrides; changed numeric attrs: size 0.1..=1296 pt, explicit leading 0.1..=5000 pt, h/v scale 1..=10000%, baseline shift and Tate-chu-yoko offsets -1296..=1296 pt, tracking and kerning -1000..=10000, rotation -360..=360°, stroke miter limit 1..=500, Small Caps 1..=200%, finite stroke dashes and variable font axis settings
````

## `charStyle.list` — Character Styles

currently disabled

````text
{} → {styles: [{name, attrs, uses}]}
````

## `charStyle.load` — Load Character Styles…

currently disabled · menu: Window › Type › Character Styles

````text
{path? | data?: file text | dataBase64?, name?: file name (default: the path's)} copy the styles of this kind (textStyle.loadAll: character and paragraph styles) from a document VectorCraft opens (see document.formats; at most 64 MB) into this one, after its own, in one undo step, with the swatches and patterns they paint with, the symbols and brushes those patterns use, and the styles of either kind that type in those patterns and symbols is set in, as Paste brings those of pasted type (a global or spot color whose name this document gives another color is this document's). A style that is the same as the style here of its name, or of its name with a number (`Body 2`), isn't added again; any other is added under a free name (`Body 2`). The file's Normal styles aren't loaded, and a style whose attributes don't read or are out of the range charStyle.new or paraStyle.new takes, or whose name is empty, is skipped → {added: [names here], existing: [names already here], skipped: [names in the file]} (textStyle.loadAll: {charStyles: {…}, paraStyles: {…}}); charStyle.load and paraStyle.load list only the styles of their own kind
````

## `charStyle.new` — New Character Style

currently disabled · menu: Window › Type › Character Styles

````text
{name? (trimmed, as rename trims `to`), attrs?: {…} (default: selected text), id?, start?: byte, end?: byte} → {name}; a nonempty character range samples its first selected character; start alone keeps insertion affinity; paragraph styles sample start; changed numeric attrs: size 0.1..=1296 pt, explicit leading 0.1..=5000 pt, h/v scale 1..=10000%, baseline shift and Tate-chu-yoko offsets -1296..=1296 pt, tracking and kerning -1000..=10000, rotation -360..=360°, stroke miter limit 1..=500, Small Caps 1..=200%, finite stroke dashes and variable font axis settings
````

## `charStyle.redefine` — Redefine Character Style

currently disabled · menu: Window › Type › Character Styles

````text
{name, id?, start?: byte, end?: byte} from selected text; nonempty character ranges sample their first selected character, start alone keeps insertion affinity, paragraph styles sample start; users keep their overrides
````

## `charStyle.rename` — Rename Character Style

currently disabled

````text
{name, to}
````

## `charStyle.setAttrs` — Character Style Options

currently disabled

````text
{name, attrs: {…}} replace the style's attributes; users keep their overrides; changed numeric attrs: size 0.1..=1296 pt, explicit leading 0.1..=5000 pt, h/v scale 1..=10000%, baseline shift and Tate-chu-yoko offsets -1296..=1296 pt, tracking and kerning -1000..=10000, rotation -360..=360°, stroke miter limit 1..=500, Small Caps 1..=200%, finite stroke dashes and variable font axis settings
````

## `charStyle.unused` — Select All Unused

currently disabled · menu: Window › Type › Character Styles

````text
{} → {names: [the styles no text uses, in panel order; never the Normal style]} (the panel highlights them)
````
