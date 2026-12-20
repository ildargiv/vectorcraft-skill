# `colorTheme` — 4 commands

[← command index](../commands-index.md)

## `colorTheme.addToSwatches` — Add to Swatches

currently disabled · menu: Window › Color Themes

````text
{name} add a saved theme's colours to the Swatches panel as a colour group named after it (as swatch.newGroup), as one undo step → {name: the group's, swatches: [names]}
````

## `colorTheme.delete` — Delete Theme

currently disabled · menu: Window › Color Themes

````text
{name} delete a saved colour theme → {deleted}
````

## `colorTheme.list` — Color Themes

````text
{} the saved colour themes, in order → {themes: [{name, colors: ["#rrggbb"], keys: [colour keys, exact in each colour's model], rule?}]}
````

## `colorTheme.save` — Save Theme

menu: Window › Color Themes

````text
{colors: [1–5 colours] (#rrggbbaa and #rgba are refused) | color + rule (a harmony rule id or label, see color.harmony: its 5-colour theme from that base colour, base first), rule?: the rule it was made with, name?: (default "Theme N"), replace?: a saved theme's name (overwrite that theme in place, e.g. after editing it; it may be renamed), color?: one colour (as colors: [colour])} save a colour theme to the local theme library (the preferences) → {name, count: themes saved}
````
