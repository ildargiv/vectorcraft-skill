# `attributes` — 3 commands

[← command index](../commands-index.md)

## `attributes.info` — Attributes

currently disabled

````text
{ids?|id?, item?, target?: "object"|"contents"} → {ids, overprintFill, overprintStroke, showCenter, imageMap: "none"|"rectangle"|"polygon", url, note, fillRule: "nonZero"|"evenOdd" (of the paths and compound paths in them), reversed (their subpaths run counter-clockwise on screen: Reverse Path Direction On), recentUrls: [newest first, at most 30], symbolPart: bool} the Attributes panel's values for `ids` or the selection, overprint aimed as object.setOverprint aims; a value is null where they differ (or nothing has a fill, stroke or path). While an object of a dynamic symbol instance's art is selected, without ids or id, symbolPart is true, ids is the instance, imageMap, url and note are the instance's (attributes.set changes them), and overprintFill, overprintStroke, showCenter, fillRule and reversed are null
````

## `attributes.openUrl` — Browser

**UI-only** (needs the open VectorCraft window)

````text
{url?} open url, else the selection's URL (attributes.info), in the web browser (the Attributes panel's Browser button; http, https and mailto URLs only; not over the control channel or MCP) → {url}
````

## `attributes.set` — Attributes

currently disabled

````text
{overprintFill?: bool, overprintStroke?: bool (aimed as object.setOverprint's fill and stroke, item? too), showCenter?: bool (the canvas shows the selected object's centre point), imageMap?: "none"|"rectangle"|"polygon", url?: string ("" removes it; SVG, PDF and .ai export link the object), note?: string, ids?|id?, item?: appearance item index|null, target?: "object"|"contents"} set the Attributes panel's values on ids or the selection, as one undo step (while an object of a dynamic symbol instance's art is selected, without ids or id: imageMap, url and note change the instance's, and overprintFill, overprintStroke and showCenter are refused); a URL given joins the recent URLs (attributes.info, newest first, at most 30) → {changed: objects}
````
