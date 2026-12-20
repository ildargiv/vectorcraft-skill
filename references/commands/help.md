# `help` — 15 commands

[← command index](../commands-index.md)

## `help.about` — About VectorCraft

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `help.appPage` — VectorCraft on getartcraft.com

menu: Help

````text
{} → {url} this app's page
````

## `help.checkForUpdates` — Check for Updates…

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `help.clearRecentCommands` — Clear Recent Commands

**UI-only** (needs the open VectorCraft window)

````text
{} empty the recent picks of Help › Search Commands (the list an empty search shows and the Recent Commands list), the saved list and the pick counts that rank the results; a pick of it is not kept as a recent pick or counted. Not enabled while no picks or counts are saved
````

## `help.commandPalette` — Search Commands…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+/`

````text
{}
````

## `help.copyTroubleshootingInfo` — Copy Troubleshooting Info

**UI-only** (needs the open VectorCraft window)

````text
{} put text for a bug report on the clipboard: the version, and in the desktop app the platform, the window system, the graphics processor, the commands and frame times of the last few frames, and the hang reports of this session and the session before (no document contents or file paths) → {chars}
````

## `help.discord` — Join Our Discord

menu: Help

````text
{} → {url} the ArtCraft community Discord
````

## `help.discover` — VectorCraft Help…

**UI-only** (needs the open VectorCraft window) · shortcut `F1`

````text
{query?: string (at most 1024 characters, VectorCraft's limit)} show the Help panel without toggling it closed; a supplied query searches tools, menu commands, and built-in tutorials; omission keeps the current search. Returns {query, results: [{kind: tool|command|tutorial, id, label, path, shortcut}], selected: index|null}
````

## `help.discover.back` — Back

**UI-only** (needs the open VectorCraft window)

````text
{} return from a Help result to its search results without changing the query
````

## `help.discover.choose` — Select

**UI-only** (needs the open VectorCraft window)

````text
{index: zero-based result index} show a tool's location, a tutorial's steps in Help, or a command's menu path and shortcut without running it; an invalid index is an error. Returns {result: chosen result, location: tool location, tutorial id, or command path}
````

## `help.discover.search` — Search

**UI-only** (needs the open VectorCraft window)

````text
{query: string (at most 1024 characters, VectorCraft's limit)} search tools, menu commands, and built-in tutorials and show the Help panel; empty or whitespace-only text clears the results. Returns the help.discover result
````

## `help.github` — VectorCraft on GitHub

menu: Help

````text
{} → {url} source code, issues and releases
````

## `help.links` — Links

````text
{} → {discord, website, appPage, github}
````

## `help.safeMode` — Safe Mode…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Safe Mode dialog (dialog `safeMode`): whether VectorCraft is in Safe Mode, and the disabled plug-ins, each with Enable on Re-launch (engine: plugin.setEnabled). Closing it leaves Safe Mode as it is; Safe Mode is chosen at launch (--safe-mode, or the choice after a launch that stopped while a plug-in was loading, dialog `pluginStopped`)
````

## `help.website` — ArtCraft Website

menu: Help

````text
{} → {url}
````
