# `shortcuts` — 8 commands

[← command index](../commands-index.md)

## `shortcuts.conflicts` — Keyboard Shortcut Conflicts

**UI-only** (needs the open VectorCraft window)

````text
{} → [{shortcut, ids}]
````

## `shortcuts.export` — Export Keyboard Shortcuts…

**UI-only** (needs the open VectorCraft window)

````text
{path?}
````

## `shortcuts.exportText` — Export Keyboard Shortcuts as Text…

**UI-only** (needs the open VectorCraft window)

````text
{path?, format?: "text"|"sheet"|"csv" (default text), pageSize?: "letter"|"a4" (sheet only; default A4 when the current document prints on A4, else letter)} save the current set's tools and menu commands with their shortcuts (Keyboard Shortcuts › Export Text…). text: a UTF-8 text file: the set's name, then a Tools and a Menu Commands section in the dialog's order, one `name<TAB>shortcut` line per row, empty after the tab when it has none, and while the holdShortcuts preference is on a third `Hold <key>` column on a row with a hold shortcut. sheet: a printable PDF on landscape pages that lists the rows with a shortcut, Tools and then a group per top-level menu, under a colored band per group, shortcut then name, in four columns. csv: a UTF-8 CSV file (RFC 4180 quoting, CRLF) with a `Group,Command,Shortcut` header and one record per row in the sheet's groups, in the UI language; a field that starts with = + - @ and has more after it starts with '. A `path` is written as given. Without it, pick a file: the desktop save dialog offers the three formats (text first) unless `format` names one, and the file type picked decides and gives the name its extension; with no dialog, writer or download, returns {text} (text, csv) or {pdf: base64} (sheet); a bad `format` or `pageSize` is an error
````

## `shortcuts.import` — Import Keyboard Shortcuts…

**UI-only** (needs the open VectorCraft window)

````text
{path? | data?}
````

## `shortcuts.list` — List Keyboard Shortcuts

**UI-only** (needs the open VectorCraft window)

````text
{query?} → [{id, label, group, shortcut, hold, default, overridden}]
````

## `shortcuts.preset` — Keyboard Shortcut Set

**UI-only** (needs the open VectorCraft window)

````text
{name: "VectorCraft Defaults" | "Classic Defaults"} (names of earlier versions are accepted)
````

## `shortcuts.reset` — Reset Keyboard Shortcuts

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `shortcuts.set` — Set Keyboard Shortcut

**UI-only** (needs the open VectorCraft window)

````text
{id: command id or tool:<id>, shortcut?: "Cmd+Shift+K" | "" (none) | null (default), hold?: a character key alone or with Alt, Shift or both ("X", "Shift+X", "Alt+X", ".") | "" | null (none), force?} → {id, shortcut, hold, removedFrom}; `hold` alone leaves the shortcut as it is; a command listed only with a shortcut takes a hold only with one and loses it with the shortcut; a hold shortcut acts while the holdShortcuts preference is on
````
