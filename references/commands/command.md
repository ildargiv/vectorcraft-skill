# `command` — 1 commands

[← command index](../commands-index.md)

## `command.batch` — Batch

currently disabled

````text
{label?, commands: [{command, params, fileAccess?: bool, requireSavePath?: bool, standalonePaints?: bool (default false; recorded standalone steps update new-art paints as commands run on their own)}] (step restrictions add to the batch restrictions), requireSavePath?: bool (default false; true makes a document.save, file.saveAs, file.saveCopy or file.saveAsTemplate step fail when it returns bytes without writing a file), artboard?: index (the active artboard; the app passes it: each addon.arrange.artboardGuides, edit.pasteInPlace, edit.pasteInFront, edit.pasteInBack, object.align, object.distribute, object.distributeSpacing, select.allOnArtboard or symbol.edit step that names none gets it, and each artboard.fitToArt or artboard.fitToSelection step that names no index gets it as index, or the last artboard of a document with fewer; an artboard.fitToArt step that names neither index nor indices, while the Artboard tool is chosen with two or more artboards selected when the step runs, gets those as indices instead; the journal records the indices or index an artboard.fitToArt step got), fileAccess?: bool (default true; false runs the steps with no file access: a step that names a file is refused, and a data set's image path is skipped; the journal entry keeps it, so a replay does the same)} run several commands as ONE undo step (one in each document they edit: steps may open, switch, close or revert documents); stops at the first error and rolls back edits in every document; files already written stay on disk
````
