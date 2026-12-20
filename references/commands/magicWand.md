# `magicWand` — 2 commands

[← command index](../commands-index.md)

## `magicWand.options` — Magic Wand Settings

````text
{} → the Magic Wand settings (color tolerances at most 100 in a CMYK document)
````

## `magicWand.set` — Magic Wand Options

menu: Window › Magic Wand

````text
{fillColor?, fillTolerance?: 0-255 in an RGB document or 0-100 in a CMYK one, strokeColor?, strokeTolerance?: as fillTolerance, strokeWeight?, weightTolerance?: 0-1000 pt, opacity?, opacityTolerance?: 0-100 %, blendingMode?, reset?: bool} → the settings; a value out of range is an error and changes nothing, and an omitted one keeps its setting
````
