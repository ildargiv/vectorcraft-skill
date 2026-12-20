# `importMatches` — 3 commands

[← command index](../commands-index.md)

## `importMatches.list` — Import Matches

````text
{kind?: name|key|modifiers, query?: text (in the name, target or label; any case)} the matches the user confirmed when importing other apps' files (shortcut sets), kept with the preferences → [{kind, name, target, label?}] (target "": no equivalent)
````

## `importMatches.reset` — Forget Import Matches

````text
{kind?: name|key|modifiers} forget the import matches, all of them or those of one kind → {removed}
````

## `importMatches.set` — Remember Import Matches

````text
{matches: [{kind: name|key|modifiers, name: as the file writes it (codes in decimal), target: a command id, tool:<id> or panel:<id> (name), a key as Edit › Keyboard Shortcuts writes it (key), modifiers as it writes them, such as Cmd+Shift (modifiers), "" for no equivalent (no modifiers for kind modifiers), or null to forget the match, label?}]} remember what names and codes in another app's file stand for in VectorCraft, for later imports (at most 20,000 matches; names, targets and labels up to 1,024 bytes) → {count}
````
