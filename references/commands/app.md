# `app` — 4 commands

[← command index](../commands-index.md)

## `app.home` — Home

**UI-only** (needs the open VectorCraft window)

````text
{} shows the Home screen (new file presets, Open) over the open documents; choosing a document tab returns to it
````

## `app.language` — Interface Language

**UI-only** (needs the open VectorCraft window)

````text
{lang: auto|<code>} the interface language, persisted as the `interfaceLanguage` preference (`auto` follows the system locale; codes: prefs.list › interfaceLanguage, e.g. en, ja, cs, es, zh-hant)
````

## `app.quit` — Quit VectorCraft

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Q`

````text
{}
````

## `app.toast` — Show Message

````text
{message: string (1 to 500 characters, not only whitespace), level?: "info" | "success" | "warning" | "error" (default "info"), seconds?: number 0.5 to 60 (default 4)} show `message` over the window without stopping work: it goes away after `seconds` or when clicked; messages stack at the window's bottom right, the newest lowest, at most 5 at once; edits no document; an action records it as a step → {message, level, seconds}
````
