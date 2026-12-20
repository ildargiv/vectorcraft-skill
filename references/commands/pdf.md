# `pdf` — 5 commands

[← command index](../commands-index.md)

## `pdf.preset.delete` — Delete PDF Preset

````text
{name} delete a saved preset (built-in ones stay) → {deleted: name}
````

## `pdf.preset.export` — Export PDF Presets

````text
{names?: [preset names, built-in ones too] (default: every saved preset), path?} write the presets as a .vcpdfpresets file (JSON) → {path, count}; without path → {data: the file's text, count}
````

## `pdf.preset.import` — Import PDF Presets

````text
{path? | data?: file text | dataBase64?, replace?: false (replace saved presets of the same names; else imported ones whose name is taken get a number)} add the presets of a .vcpdfpresets file (as pdf.preset.export writes) to the saved ones → {imported: [names]}
````

## `pdf.preset.list` — PDF Presets

````text
{} → {presets: [{name, builtIn, supported (the writer produces its standard), description, settings (as document.pdfSettings)}]} the built-in presets (VectorCraft Default first), then the saved ones; any of these names works as `preset` wherever PDF options are taken
````

## `pdf.preset.save` — Save PDF Preset

````text
{name?: (default: a new "PDF Preset N"), newName?: rename it, description?, preset?: the preset to start from (default: the saved preset `name`, else VectorCraft Default), …options of document.exportPdf} create or change a saved preset (built-in presets are read-only; passwords are never stored) → {name, created, settings}. A key PDF doesn't take, and an unknown key inside one of the option objects, are refused
````
