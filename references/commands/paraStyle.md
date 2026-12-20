# `paraStyle` — 11 commands

[← command index](../commands-index.md)

## `paraStyle.apply` — Apply Paragraph Style

currently disabled

````text
{name, clearOverrides?, ids?|id?, start?, end? (id with start and end: a Type tool range; character styles style it, paragraph styles apply to the paragraphs it touches)} → {count}
````

## `paraStyle.delete` — Delete Paragraph Style

currently disabled · menu: Window › Type › Paragraph Styles

````text
{name} | {names: [name…]} delete styles in one undo step (text keeps its look; never the Normal style)
````

## `paraStyle.duplicate` — Duplicate Paragraph Style

currently disabled · menu: Window › Type › Paragraph Styles

````text
{name} → {name}
````

## `paraStyle.edit` — Edit Paragraph Style

currently disabled

````text
{name, to, attrs: {…}} replace name and sparse attributes in one undo step; [Normal Paragraph Style] takes only `to` equal to `name`; users keep local overrides; changed numeric attrs: indents, space_before and space_after -1296..=1296 pt; hyphenation words_longer_than 1..=25, after_first and before_last 1..=15, hyphen_limit 0..=25, zone 0..=1296 pt; justification word_spacing 0..=1000%, letter_spacing -100..=500%, glyph_scaling 50..=200% (each [min, desired, max] in order), auto_leading 0..=500%; changed tabs: at most 256 stops, each changed stop's position 0..=100000 pt and leader at most 8 characters, sorted by position keeping the first of stops at one position
````

## `paraStyle.list` — Paragraph Styles

currently disabled

````text
{} → {styles: [{name, attrs, uses}]}
````

## `paraStyle.load` — Load Paragraph Styles…

currently disabled · menu: Window › Type › Paragraph Styles

````text
{path? | data?: file text | dataBase64?, name?: file name (default: the path's)} copy the styles of this kind (textStyle.loadAll: character and paragraph styles) from a document VectorCraft opens (see document.formats; at most 64 MB) into this one, after its own, in one undo step, with the swatches and patterns they paint with, the symbols and brushes those patterns use, and the styles of either kind that type in those patterns and symbols is set in, as Paste brings those of pasted type (a global or spot color whose name this document gives another color is this document's). A style that is the same as the style here of its name, or of its name with a number (`Body 2`), isn't added again; any other is added under a free name (`Body 2`). The file's Normal styles aren't loaded, and a style whose attributes don't read or are out of the range charStyle.new or paraStyle.new takes, or whose name is empty, is skipped → {added: [names here], existing: [names already here], skipped: [names in the file]} (textStyle.loadAll: {charStyles: {…}, paraStyles: {…}}); charStyle.load and paraStyle.load list only the styles of their own kind
````

## `paraStyle.new` — New Paragraph Style

currently disabled · menu: Window › Type › Paragraph Styles

````text
{name? (trimmed, as rename trims `to`), attrs?: {…} (default: selected text), id?, start?: byte, end?: byte} → {name}; a nonempty character range samples its first selected character; start alone keeps insertion affinity; paragraph styles sample start; changed numeric attrs: indents, space_before and space_after -1296..=1296 pt; hyphenation words_longer_than 1..=25, after_first and before_last 1..=15, hyphen_limit 0..=25, zone 0..=1296 pt; justification word_spacing 0..=1000%, letter_spacing -100..=500%, glyph_scaling 50..=200% (each [min, desired, max] in order), auto_leading 0..=500%; changed tabs: at most 256 stops, each changed stop's position 0..=100000 pt and leader at most 8 characters, sorted by position keeping the first of stops at one position
````

## `paraStyle.redefine` — Redefine Paragraph Style

currently disabled · menu: Window › Type › Paragraph Styles

````text
{name, id?, start?: byte, end?: byte} from selected text; nonempty character ranges sample their first selected character, start alone keeps insertion affinity, paragraph styles sample start; users keep their overrides
````

## `paraStyle.rename` — Rename Paragraph Style

currently disabled

````text
{name, to}
````

## `paraStyle.setAttrs` — Paragraph Style Options

currently disabled

````text
{name, attrs: {…}} replace the style's attributes; users keep their overrides; changed numeric attrs: indents, space_before and space_after -1296..=1296 pt; hyphenation words_longer_than 1..=25, after_first and before_last 1..=15, hyphen_limit 0..=25, zone 0..=1296 pt; justification word_spacing 0..=1000%, letter_spacing -100..=500%, glyph_scaling 50..=200% (each [min, desired, max] in order), auto_leading 0..=500%; changed tabs: at most 256 stops, each changed stop's position 0..=100000 pt and leader at most 8 characters, sorted by position keeping the first of stops at one position
````

## `paraStyle.unused` — Select All Unused

currently disabled · menu: Window › Type › Paragraph Styles

````text
{} → {names: [the styles no text uses, in panel order; never the Normal style]} (the panel highlights them)
````
