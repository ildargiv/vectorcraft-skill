# `retype` — 5 commands

[← command index](../commands-index.md)

## `retype.cancelSearch` — Cancel Font Search

**UI-only** (needs the open VectorCraft window)

````text
{} stop the image tracing or installed font search that Type › Retype or the Retype panel's Find Matching Fonts runs in the background (its progress window's Cancel): tracing stops at its next stage and font search before its next file; Retype changes nothing and the list stays as it was → {cancelled: n}
````

## `retype.find` — Find Matching Fonts

**UI-only** (needs the open VectorCraft window)

````text
{more?: bool, installed?: bool} show the Retype panel and list the fonts whose glyphs match the selected outlined text, compared and ranked as type.retypeFonts does (up to 96 loaded fonts, those of the document's live type first, then, unless installed is false, the installed fonts not loaded yet, which the app reads in the background, with retype.cancelSearch to stop it, when the panel's button, a menu or the command palette runs it): ten, as Find Matching Fonts does (more false, omitted or null: a new search), or with more: true the next five fonts the last search found (whatever is selected now; before any search, a first search), as Find more font matches does; the document does not change; a search with no path or compound path selected, or a more or installed other than true, false or null, is an error and leaves the list as it was; returns what retype.list returns
````

## `retype.list` — List Matching Fonts

**UI-only** (needs the open VectorCraft window)

````text
{} what the Retype panel shows: {searched (a search ran since the last reset), fonts: [{family, style, matched (shapes it matches)}], shapes (shapes the last search compared), more (more fonts match than the list holds), truncated (the last search left out shapes past type.retype's limits), size: small|medium|large, text (the samples' text; empty for a generic sample)}
````

## `retype.preview` — Retype Preview

**UI-only** (needs the open VectorCraft window)

````text
{size?: small|medium|large, text?: string} the size of the Retype panel's samples, as its panel menu sets it, and the text they show, as its sample field sets it (at most 100 characters; empty for a generic sample); any other value is an error and changes nothing; returns what retype.list returns
````

## `retype.reset` — Reset Retype Panel

**UI-only** (needs the open VectorCraft window)

````text
{} clear the Retype panel's list of matching fonts, as Reset Retype Panel in its panel menu does; the samples' size and text stay; returns what retype.list returns
````
