# `variable` — 17 commands

[← command index](../commands-index.md)

## `variable.bind` — Bind Variable

currently disabled · menu: Window › Variables

````text
{variable, ids?} bind objects (default: the selection) to a variable; text needs type, image needs an image object, graph needs a graph root, art on a locked artboard is refused, and so are locked art and art in a locked layer or group except by a visibility variable. A type object holds one text variable: binding it to another text variable is refused, and the error names the one it has. Variables of other kinds can share an object, and binding an object to a variable it already has changes nothing → {bound, already}
````

## `variable.define` — New Variable…

currently disabled · menu: Window › Variables

````text
{name, kind: text|visibility|image|graph} define a variable (graph: CSV data on a graph root); refused while the variables are locked
````

## `variable.delete` — Delete Variable

currently disabled · menu: Window › Variables

````text
{names?} delete variables with their bindings and values (default: the highlighted one); refused while the variables are locked
````

## `variable.highlight` — Highlight Variable

currently disabled

````text
{variable?} highlight one Variables panel row (a click); what the panel's Delete, Options… and Select Bound Object act on. An empty or missing `variable` clears it. Not an undo step → {variable}
````

## `variable.import` — Import…

currently disabled · menu: Window › Variables

````text
{path | name | dataBase64 (a file's path, or its name with its bytes)} import a data source chosen by its extension (any case): a .csv, .tsv or .txt file is read as dataset.import reads it, and an .xml file as variable.loadLibrary reads it, with their refusals and undo steps; any other extension, or none, is refused before the file is read → the result of that command with `format`: `csv` or `xml`
````

## `variable.list` — List Variables

currently disabled

````text
{} → variables with kinds and binding counts in the Variables panel's order, whether they are locked, and the panel's sort (as variable.sort sets it) → {variables, locked, sort: {by, descending}}
````

## `variable.loadLibrary` — Load Variable Library…

currently disabled · menu: Window › Variables

````text
{path? | xml? | dataBase64?} replace the document's variables and data sets with a variable library's (XML: `variableSets` › `variableSet` › `variables` of `variable` elements with `varName` and `trait`, and `sampleDataSets` of `sampleDataSet` elements with `dataSetName`) in one undo step (none when the document already holds what the library gives). Every data set is deleted, and every variable of the document is deleted with its bindings and values except a variable the library also declares with the same kind, which keeps its bindings; then the library's other variables are defined, unbound, with the kind of their `trait`: `textcontent` text, `visibility` visibility, `fileref` image, `graphdata` graph, and any other or none unknown (no values). Each data set takes a variable's value from the element named after it: a text value from its `p` elements, one paragraph each; a visibility value from `true` or `false`; an image value from a file's absolute path or a `file:` URL (the file isn't read); a graph value from a `data` element (`propertyRow` series names, `values` › `row` with a first `value` key="name" category), read as the CSV graph.setData takes. A value that doesn't fit its kind is refused. Refused while the variables are locked when it would delete or define a variable → {variables, deleted, deletedDataSets, names}
````

## `variable.lock` — Lock Variables

currently disabled · menu: Window › Variables

````text
{locked?: bool} lock or unlock the variables (default: toggle); saved with the document; a change is one undo step. While locked, variable.define, variable.delete, variable.rename, variable.make…Dynamic and a variable.loadLibrary that would delete or define a variable are refused; binding, unbinding and the dataset commands still run, except a dataset.import whose header would define a variable → {locked}
````

## `variable.makeGraphDynamic` — Make Graph Dynamic

currently disabled · menu: Window › Variables

````text
{} define a graph variable over the selected graph root(s), named after it and bound to it; each dataset row supplies CSV as graph.setData; refused while the variables are locked
````

## `variable.makeImageDynamic` — Make Image Dynamic

currently disabled · menu: Window › Variables

````text
{} define an image variable over the selection, named after it and bound to it; refused while the variables are locked
````

## `variable.makeTextDynamic` — Make Text Dynamic

currently disabled · menu: Window › Variables

````text
{} define a text variable over the selection, named after it and bound to it; refused while the variables are locked
````

## `variable.makeVisibilityDynamic` — Make Visibility Dynamic

currently disabled · menu: Window › Variables

````text
{} define a visibility variable over the selection, named after it and bound to it; refused while the variables are locked
````

## `variable.rename` — Rename Variable

currently disabled · menu: Window › Variables

````text
{name, newName?, kind?: text|visibility|image|graph} Variable Options: rename a variable, with its bindings and its values in every dataset, change its kind, or both, in one undo step (none when the name and the kind are the ones it has). A kind change unbinds every object that can't hold the new kind (a text variable keeps type that has no other text variable, an image variable keeps image objects, a graph variable keeps graph roots, a visibility variable keeps every object) and drops the variable's values in every dataset; locked and hidden objects keep their binding when they can hold it. Needs `newName` or `kind`, and a null or empty one is refused; refused while the variables are locked → {from, name, kind, unbound: [id…], droppedValues}
````

## `variable.saveLibrary` — Save Variable Library…

currently disabled · menu: Window › Variables

````text
{path?} write the document's variables and every data set as a variable library, the XML that variable.loadLibrary reads: a `variable` element with `varName` per variable, with the `trait` of its kind (`textcontent`, `visibility`, `fileref` for image, `graphdata` for graph; none for an unknown kind), and a `sampleDataSet` element with `dataSetName` per data set, holding an element named after each variable it has a value for: one `p` element per line of a text value, `true` or `false`, an image's path (a `file:///` URL for a path from a Unix root), or graph data as a `data` element. Refused without a variable, for a variable whose name isn't an XML name (letters, digits, `-`, `_` and `.`, starting with a letter or `_`; not asked of an unknown kind), for a name or value that holds a control character, for a name with white space at either end, for a name longer than 255 characters or used twice, for an image value that isn't a file's absolute path, and past variable.loadLibrary's caps (256 variables, 1,000 data sets, 8 MiB). Without path → {xml, variables, datasets}; with it → {path, variables, datasets}
````

## `variable.setBinding` — Bind Variable

currently disabled

````text
{id, slot: visibility|content, variable?} bind the object `id`'s visibility or content to one variable, or with `variable` left out or null to none, in one undo step (none when the bindings stay as they were): the object's other variables of that slot's kind are unbound. The content of type takes a text variable, of a linked image an image variable and of a graph root a graph variable; other objects have no content slot, and an embedded image can't be bound to an image variable. A variable of another kind is refused, and so is art variable.bind refuses → {id, slot, variable, unbound: [name…]}
````

## `variable.sort` — Sort Variables

currently disabled

````text
{by: name|object|type|none, descending?: bool} sort the Variables panel's list (a click on a column header) by variable name, by the name of the bound object, or by type (text, image, graph, visibility, then unknown); `none` is the order the variables were defined in, and `descending` reverses the order. Names compare without regard to case; by object, unbound variables come first and variables bound to several objects last, and ties go by name. Panel state: not saved and not an undo step; variable.list reports it → {by, descending}
````

## `variable.unbind` — Unbind Variable

currently disabled · menu: Window › Variables

````text
{ids?, variable?} drop bindings (default: the selection): `variable` drops that one, else every variable the object has
````
