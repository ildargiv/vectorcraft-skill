# `toolbar` — 7 commands

[← command index](../commands-index.md)

## `toolbar.addCommand` — Toolbar: Add Command

**UI-only** (needs the open VectorCraft window)

````text
{command: id, toolbar: name, at?: n, label?: text} put a button for `command` (a Command Palette result other than a tool: a command's id, or `plugin:<id>`, `effect:<id>` or `panel:<id>`; or a menu bar item: a command's id, a space and the item's params as JSON, such as `object.align {"horizontal":"left"}`, or `menu:` and the English menu path of an item that is not built yet) on the toolbar made with New Toolbar called `toolbar`, after its tools, moving it if it is there already: at place `at` among its command buttons (0 = the first; omitted: at the end), as Add Command in its Add Tool… menu and Move Up and Move Down in the button's context menu do; with `label`, the button shows that label, as toolbar.renameCommand gives it (an empty `label` gives it the command's own label again); a click on the button runs what the command's menu item runs; an unknown command, a tool, a command that needs params a click does not give (such as this one), an `at` past the end, or a `label` that is not text or is longer than 64 characters is an error and changes nothing; kept with the workspace; returns the toolbar's commands
````

## `toolbar.addTool` — Toolbar: Add Tool

**UI-only** (needs the open VectorCraft window)

````text
{tool: id, slot?: n, place?: "before"|"after"|"group", toolbar?: name} put `tool` in the current (Basic or Advanced) toolbar (with `toolbar`, in that toolbar made with New Toolbar), moving it if it is there already: before (default) or after slot `slot` (0 = the first; omitted: at the end) in its own slot, or into that slot's group (its flyout), as dropping a tool from the Edit Toolbar drawer does; saved with the preferences; a change closes each open strip torn off the toolbar whose group has gone; returns the toolbar's slots (lists of tool ids)
````

## `toolbar.removeCommand` — Toolbar: Remove Command

**UI-only** (needs the open VectorCraft window)

````text
{command: id, toolbar: name} take the button for `command` off the toolbar made with New Toolbar called `toolbar`, with its own label (one not on it stays off; a command that is no longer installed can be taken off too), as Remove Command in its Add Tool… menu and Remove from Toolbar in the button's context menu do; returns the toolbar's commands
````

## `toolbar.removeTool` — Toolbar: Remove Tool

**UI-only** (needs the open VectorCraft window)

````text
{tool: id, group?: bool, toolbar?: name} take `tool` (with `group`, its whole group) out of the current toolbar (with `toolbar`, out of that toolbar made with New Toolbar; one not in it stays out), as dragging it into the Edit Toolbar drawer does; a change closes each open strip torn off the toolbar whose group has gone; returns the toolbar's slots
````

## `toolbar.renameCommand` — Toolbar: Rename Button

**UI-only** (needs the open VectorCraft window)

````text
{command: id, toolbar: name, label?: text} give the button for `command` on the toolbar made with New Toolbar called `toolbar` the label `label` (spaces at its ends dropped, at most 64 characters; empty: the command's own label again), as Rename Button… in the button's context menu does; without `label` (or with null), opens the Rename Button dialog and returns null; the hover text still shows the command's name and shortcut, and a screen reader says the label and then the command's name, or only the label when it is the command's label or name; a button the toolbar does not have, or a label that is not text or is longer, is an error and changes nothing; kept with the workspace; returns {command, label} (`label` null for the command's own)
````

## `toolbar.reset` — Toolbar: Reset

**UI-only** (needs the open VectorCraft window)

````text
{toolbar?: name} put the current (Basic or Advanced) toolbar back as it ships, undoing Edit Toolbar's changes (with `toolbar`, make that toolbar made with New Toolbar blank again); a change closes each open strip torn off the toolbar whose group has gone; returns its slots
````

## `toolbar.show` — Toolbar: Show Controls

**UI-only** (needs the open VectorCraft window)

````text
{control?: "fillStroke"|"coloring"|"drawMode"|"screenMode", on?: bool} show (true), hide (false) or toggle (omitted) one of the controls under the toolbar's tools (Fill and Stroke, Coloring, Draw Mode, Screen Mode), as the All Tools drawer's Show section does; saved with the preferences; returns every control's state
````
