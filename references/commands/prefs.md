# `prefs` — 7 commands

[← command index](../commands-index.md)

## `prefs.agents` — AI Integrations

**UI-only** (needs the open VectorCraft window)

````text
{connectAgents?: bool, allowAgentControl?: bool, controlPort?: 0–65535, readRoot?: string, writeRoot?: string, whenAppClosed?: launch|headless|error} the agent settings of Preferences › AI Integrations (agents in the open window: Let AI agents use this window, or the ArtCraft Launcher's switch with the AI-MCP flag); given keys are saved where vectorcraft-cli mcp reads them, refused from an agent's or a control client's request → {settings, status: {port, launchFlags, error}, allowed, mcpFlag}; an error in the web build and in a run without preferences
````

## `prefs.export` — Export Preferences

````text
{path?} write the preferences as a JSON file {format: "vectorcraft-preferences", version: 1, prefs: {key: value, …}}: every preference prefs.list lists and the eyedropper, perspectiveWidget, pathfinder, glyphSnap and pixelSnap groups, without the folder preferences fontsFolder, pluginsFolder, scratchPrimary, scratchSecondary, recoveryFolder and templatesFolder and without saved presets; a file over 1 MB, which prefs.import would refuse, is an error and is not written → {path, count}; without path → {data: the file's text, count}
````

## `prefs.get` — Get Preferences

````text
{key?} → the value of one preference (or preference group: eyedropper), or {prefs: {…all…}}; under automation read roots a folder preference outside them is null, and an export preset's folder outside them is left out
````

## `prefs.import` — Import Preferences

````text
{path? | data?: the file's text} apply the preferences of a file prefs.export wrote (at most 1 MB). Every value is checked first, as prefs.set checks it: another format, a newer version, an unknown preference, a value of the wrong type or out of range, or a folder preference (for scratchPrimary and scratchSecondary, a folder; the choices Startup and None are read) is an error, and nothing changes. Preferences the file leaves out keep their values; the open document's units stay as they are; no undo step; not a command.batch step → {imported: count, warnings?: [string]}. The reply includes warnings when the file sets regularWidthTabTitles to true on a build without the condensed tab-title face.
````

## `prefs.list` — List Preferences

````text
{} → [{key, category, section, label, kind, value, …}] every preference; under automation read roots a folder preference's value outside them is null; on a build without the condensed tab-title font, the regularWidthTabTitles row also has warnings: [string]
````

## `prefs.reset` — Reset Preferences

````text
{category?: string} reset one category (or everything, with category left out) to defaults; an unknown category or one that is not a string is an error
````

## `prefs.set` — Set Preference

````text
{key, value} or {values: {key: value, …}, documentUnits?: bool=true} set preferences (validated; see prefs.list; lengths in pt or strings with a unit; unitsGeneral also sets the active document's units, one undo step, unless documentUnits is false; the eyedropper group takes a partial object, as eyedropper.setOptions, and a group given anything but an object is an error; a new recoveryFolder must be a folder that can be listed and written in, and a new pluginsFolder a folder that can be listed: otherwise an error, and nothing changes; an empty value is not checked) → {key: stored value, …, warnings?: [string]}; warnings is present when regularWidthTabTitles is set on a build without the condensed tab-title font, where the preference is stored but cannot change tab titles
````
