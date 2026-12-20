# `svgInteractivity` — 6 commands

[← command index](../commands-index.md)

## `svgInteractivity.addFile` — Add JavaScript File

currently disabled

````text
{file: path or URL (written as given, without surrounding spaces)} link a JavaScript file to the document, after the others: SVG export writes a <script xlink:href> for each linked file. A file already linked (the same text) stays where it is; a document links at most 64 files → {files} (as svgInteractivity.info gives them)
````

## `svgInteractivity.clearEvents` — Clear Events

currently disabled

````text
{ids?|id?} remove every event from ids or the selection, as one undo step → {changed: objects}
````

## `svgInteractivity.info` — SVG Interactivity

currently disabled

````text
{ids?|id?} → {ids, events: [{event, script}…] in the panel's order | null (the objects' events differ), files: [the linked JavaScript files…; with automation read roots in force, a file outside them by its file name alone, a URL as it is], eventNames: [the events the panel lists…]} the SVG Interactivity panel's values for ids or the selection
````

## `svgInteractivity.removeEvent` — Remove Selected Entry

currently disabled

````text
{event, ids?|id?} remove an event and its JavaScript from ids or the selection, as one undo step → {changed: objects}
````

## `svgInteractivity.removeFile` — Remove JavaScript File

currently disabled

````text
{file} unlink a JavaScript file from the document: the file linked as `file` or, with automation read roots in force, a file outside them whose file name is `file`; an error, unlinking nothing, when `file` fits more than one → {files} (as svgInteractivity.info gives them)
````

## `svgInteractivity.setEvent` — Add Event

currently disabled

````text
{event: "onclick"|"onmouseover"|… (svgInteractivity.info's eventNames), script: string (the JavaScript; "" removes the event), ids?|id?} set the JavaScript an event runs on ids or the selection, replacing the event's script where it has one, as one undo step; SVG export writes it as the event attribute → {changed: objects}
````
