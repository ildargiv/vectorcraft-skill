# `window` — 112 commands

[← command index](../commands-index.md)

## `window.arrange.cascade` — Cascade

**UI-only** (needs the open VectorCraft window)

````text
{} put every open document in a floating window of its own and stack the windows from the upper left of the document area to its lower right (from the upper right to the lower left in a right-to-left interface), 30 pt apart, in tab order, each fitted to its window, the current document's in front; on the desktop each is an OS window, on the web and Wayland a window inside the app's window; returns {floating} (document indices)
````

## `window.arrange.consolidateAllWindows` — Consolidate All Windows

**UI-only** (needs the open VectorCraft window)

````text
{index?, view?} show one document at a time again, under its tab, after Tile, Float in Window, Float All in Windows or Cascade; returns {tiled: false, floating: []}; with `index`, only document `index` (its view `view`, else its current view) goes back under its tab and becomes the current one, the other windows and Tile staying as they are, as when a document window is dragged by its title bar (an OS window by the tab at its top) onto the tab strip; returns {tiled, floating} (document indices)
````

## `window.arrange.floatAllInWindows` — Float All in Windows

**UI-only** (needs the open VectorCraft window)

````text
{} move every document under the tab strip into a floating window of its own, at the next places of a cascade; returns {floating} (document indices)
````

## `window.arrange.floatInWindow` — Float in Window

**UI-only** (needs the open VectorCraft window)

````text
{index?, view?, at?: [x, y]} move the current window, or document `index`'s view `view` (its current view without one; it becomes the current window), out of the tab strip into a floating window of its own, fitted to it, with the window's top-left corner at `at` (main window points) or else at the next place of a cascade; dragging a document tab more than 24 pt above or below the tab strip does this at the pointer; the window holding the current document takes the tools, a click in another document's window makes its document the current one; a document already floating stays where it is; returns {floating} (document indices)
````

## `window.arrange.tile` — Tile

**UI-only** (needs the open VectorCraft window)

````text
{layout?: grid|vertical|horizontal|2up|3up|4up|6up} show the open documents and each further view of one (window.newWindow) at once, edge to edge in the document area, one pane each, each fitted to its pane: `grid` (the default) in a grid (columns: the square root of the number of panes, rounded up; filled column by column), `vertical` side by side in one row (Tile All Vertically), `horizontal` stacked in one column (Tile All Horizontally), `2up`, `3up`, `4up` and `6up` at most that many panes (2up and 3up side by side, 4up two by two, 6up three by two) with the other windows under their tabs: the first windows in tab order, the current window in the last pane when it is not among them; the current window's pane takes the tools, a click in another pane makes its window the current one; the tabs stay; windows floating come back under the tabs first; with fewer than two windows open the view and the layout stay as they are; any other `layout` is an error; returns {tiled, panes, layout}
````

## `window.brightness` — UI Brightness

**UI-only** (needs the open VectorCraft window)

````text
{brightness: dark|mediumDark|mediumLight|light}
````

## `window.brushLibrary` — Brush Library

**UI-only** (needs the open VectorCraft window)

````text
{library: id or name (see brush.libraries) | null (close)} open a brush library in a library panel of its own (UI state `library_panels`, kind brushes); clicking a brush there runs brush.addFromLibrary (with apply when paths are selected), dragging one onto a path runs it with apply on that path, dragging one onto the Brushes panel adds it → {open, panel, name, count}
````

## `window.brushLibrary.other` — Other Library…

**UI-only** (needs the open VectorCraft window)

````text
{path?} (default: pick a file) load the brushes of another document or a saved brush library (engine: brush.loadLibrary), and open them in a library panel
````

## `window.collapseDock` — Collapse Panels to Icons

**UI-only** (needs the open VectorCraft window)

````text
{collapsed?: bool} collapse every expanded dock column to icons (true), expand the outer dock column, Properties | Layers | Libraries (false), or toggle the outer column (omitted), as the double arrow at the top of the dock does; returns the new state
````

## `window.control` — Control

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `window.control.dock` — Dock Control Bar

**UI-only** (needs the open VectorCraft window)

````text
{edge: "top"|"bottom"|"float"} dock the Control bar to the top of the window, under the menu bar, or to its bottom, as the bar's panel menu (Dock to Top, Dock to Bottom) and a drag of its gripper do, or float it over the window at the position it last floated at (first: its top-left corner at 60, 80 in window points), as a gripper drag released away from both edges does; kept with the workspace; another edge is an error and changes nothing; returns {edge}
````

## `window.control.options` — Control Bar Options

**UI-only** (needs the open VectorCraft window)

````text
{group: "snapping"|"anchors"|"toolOptions"|"objectOptions"|"imageOptions"|"fillStroke"|"opacity"|"graphicStyle"|"character"|"paragraph"|"verticalAlignment"|"alignDistribute"|"transform"|"artboardOptions"|"documentOptions", visible?: bool} turn a group of the Control bar's options on (true), off (false) or toggle it (omitted), as the bar's panel menu does; a group that is off stays out of the bar even while its tool or object is selected, and one that is on shows only while the selection or the tool calls for it; every group starts on; kept with the workspace; another group or a `visible` that is not true or false is an error and changes nothing; returns {group, visible}
````

## `window.dock` — Panels

**UI-only** (needs the open VectorCraft window) · shortcut `Tab`

````text
{} hide the panels, the toolbar and the Control bar, or show again the ones the last Tab hid (all three when none of them shows and Tab hid none); returns whether it showed them
````

## `window.editToolbar` — Edit Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{open?: bool, toolbar?: name} open (true), close (false) or toggle (omitted) the All Tools drawer beside the toolbar (with `toolbar`, beside that toolbar made with New Toolbar, which shows), as the toolbar's ••• button does; while it is open, tools drag from it onto the toolbar and from the toolbar into it (Escape or a click outside closes it); returns the new state
````

## `window.floatTools` — Float Tool Group

**UI-only** (needs the open VectorCraft window)

````text
{tool: id, floating?: bool, toolbar?: name} float the toolbar group holding `tool` (in the current Basic or Advanced layout; with `toolbar`, in that toolbar made with New Toolbar) as its own strip of tool buttons (true), put it back in the toolbar (false) or toggle (omitted), as dragging or clicking a flyout's tear-off bar and the strip's × do; a new strip needs a group of several tools, and a strip that Edit Toolbar left open with one tool can still be put back; returns the new state
````

## `window.focusSelectionProperties` — Focus Selection Properties

**UI-only** (needs the open VectorCraft window) · shortcut `Alt+Shift+F9`

````text
{} show the Properties panel and give the selected artwork's Rotate field keyboard focus → {field: "rotate"}; requires selected artwork with editable transform properties; unavailable in Presentation Mode
````

## `window.graphicStyleLibrary` — Graphic Style Library

**UI-only** (needs the open VectorCraft window)

````text
{library: id or name (see graphicStyle.libraries), or the id of a persistent panel's missing library | null (close every graphic style library panel)} open the graphic style library in a read-only panel of its own, floating (panel id `library:graphicStyles:<id>`), or bring its panel forward when it is open; clicking a style there runs graphicStyle.addFromLibrary with apply (Alt: add). ui.libraryPanel sets its view, find field and Persistent → {open: id, panel, name, count}
````

## `window.graphicStyleLibrary.other` — Other Library…

**UI-only** (needs the open VectorCraft window)

````text
{path?} (default: pick a file) load a .vcstyles library, or another document's graphic styles (engine: graphicStyle.loadLibrary), and open it in its library panel
````

## `window.helpBar` — Help Bar

**UI-only** (needs the open VectorCraft window)

````text
{} toggle the tool-help strip independently of the status bar; returns the new visibility
````

## `window.learn` — Learn

**UI-only** (needs the open VectorCraft window)

````text
{show?: bool} show (true), hide (false) or toggle (omitted or null) the Learn panel, as Window › Learn does; any other value is an error and changes nothing; returns whether the panel shows
````

## `window.newWindow` — New Window

**UI-only** (needs the open VectorCraft window)

````text
{} open another view of the current document, with its own zoom, center, rotation, artboard and Outline or Preview, as a tab of its own (titled with the view's number, "Name:2") or, when the current view floats, in a floating window; it becomes the current window; the Arrange commands treat each view as a window; file.close closes the current view and the last view closes the document; returns {index, view}
````

## `window.nextDocument` — Next Document

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+F6`

````text
{} make the open document after the current one in tab order the current one, as a click on its tab does (after the last document it goes to the first, and from the Home screen to the first); each view window.newWindow opened is a step of its own; returns {index}, with `view` for a document with more than one view
````

## `window.panel` — Show Panel

**UI-only** (needs the open VectorCraft window)

````text
{panel: id, toggle?: bool} e.g. layers, swatches, stroke (case-insensitive; display labels like "Layers" work too); toggle (the Window menu) hides a panel that can be seen, and shows it again where it was; with the dock hidden by Tab or Shift+Tab, the dock shows again with the panel in front, leaving the toolbar and Control bar as they are; fails and changes nothing in Presentation Mode, which hides every panel
````

## `window.panel.activate` — Activate Panel

**UI-only** (needs the open VectorCraft window)

````text
{panel} show and select a panel in its current group
````

## `window.panel.close` — Close Panel

**UI-only** (needs the open VectorCraft window)

````text
{panel} hide a panel
````

## `window.panel.collapse` — Collapse Panel Group

**UI-only** (needs the open VectorCraft window)

````text
{panel, collapsed?: bool} minimize the group holding a panel to its tabs (in a floating window, the window to its title bar), or restore it, as a double-click on a tab or the drag bar does; the same as window.panel.minimize {panel, minimized}. Without `collapsed` it toggles. Returns {panel, collapsed, layout}
````

## `window.panel.cycleOptions` — Cycle Display Sizes

**UI-only** (needs the open VectorCraft window)

````text
{panel} show a panel at its next display size, as the double triangle at the right end of its tab strip does: the sizes are the states of its panel menu's Show/Hide Options (Transparency: options and thumbnails, thumbnails alone, neither), largest first, and the smallest goes back to the largest; Align, Attributes, Character, Color, Flattener Preview, Gradient, Info, Paragraph, Stroke, Transform and Transparency have them. An unknown panel or one whose display size cannot change in the current context is an error and changes nothing. Returns {panel, size: 0 for the largest, sizes: how many it has}
````

## `window.panel.dock` — Dock Panel

**UI-only** (needs the open VectorCraft window)

````text
{panel: id or "tools", anchor?: id, zone?: tab|center|left|right|top|bottom|above|below, before?: id, group?: bool, column?: bool or n, side?: Start|End, onto?: id, above?: id, below?: id, icon?: bool, collapsed?: bool} dock a panel (with `group`, its whole group): with no destination a floating panel goes back where it floated from (else joins the first dock group) and a hidden one shows where it was; with `anchor` (or `onto`) in the group holding that panel, `zone` as for window.panel.move; with `side`, as a new innermost column of that dock (`column: true` then moves its whole dock column or floating window); `column: n` with no other destination docks its group, or the whole floating window it floats in, as a new dock column at that place (1: next to the icon column, counting inwards; `true`: innermost); `icon: true` puts it in a row of its own at the end of the icon column; `above` / `below` as a group of its own above or below the group holding that panel. `collapsed` then minimizes or restores its group. "tools" docks the Tools panel at the left edge of the window; with side: right (or End) on the right, between the canvas and the panels, as dropping it there or on the window's right edge does (default: the side it docked at last; left or Start docks it on the left), returning {panel, floating, pos, side}. Returns {layout, closed, floating}
````

## `window.panel.float` — Float Panel

**UI-only** (needs the open VectorCraft window)

````text
{panel: id or "tools", x?, y?, width?, height?, group?: bool, column?: bool or n, onto?: id, above?: id, below?: id, collapsed?: bool} float a panel (with `group`, its whole group; with `column`, its whole dock column or floating window) as a floating window with its top-left corner at x, y in window points (default: inside the dock area, cascaded), as dragging its tab out does; a whole floating window keeps its rect unless given one. Supplied geometry also moves or resizes an existing native window when the float takes the whole window (a panel alone in it, `column`, or `group` on a tab group that fills it); omitted components keep their current values. A panel that shares its native window floats into a new window instead, and the shared window keeps its other panels. `onto` makes it a tab of the floating group holding that panel instead; `above` / `below` a group of its own above or below the group holding that panel, in its floating window or dock column. `collapsed` then minimizes (true) or restores (false) its window or group. A hidden panel shows first. "tools" floats the Tools panel at x, y. On Windows, native floating palettes use the tool-window style and stay outside Alt-Tab and FancyZones. Their position, size, and resizing controls remain available. Returns {layout, closed, floating}
````

## `window.panel.layout` — Change Panel Layout

**UI-only** (needs the open VectorCraft window)

````text
{action} serialized docking action, including floating geometry, divider sizes and accordion state
````

## `window.panel.move` — Move Panel

**UI-only** (needs the open VectorCraft window)

````text
{panel, anchor, zone?: tab|center|left|right|top|bottom|above|below, before?: panel, group?: bool, placement?} move a panel (with `group`, its whole group) into the group holding `anchor`: as a tab (before the `before` panel; null appends), a split beside it, or (`above` / `below`) a group of its own above or below it in its dock column or floating window; `placement` (a serialized Placement) replaces zone and before
````

## `window.panels` — Panels Except Tools and Control

**UI-only** (needs the open VectorCraft window) · shortcut `Shift+Tab`

````text
{} show/hide the dock and the floating panels (hiding them closes a panel popped out of the icon column), leaving the toolbar and the Control bar as they are; returns whether the panels show
````

## `window.panels.peek` — Show Hidden Panels at Edge

**UI-only** (needs the open VectorCraft window)

````text
{side: left|right|null} while Tab or Shift+Tab hides the panels, show the docked panels on that side of the canvas over its edge, as resting the pointer on that edge of the window for 0.3 s does; they hide again 0.3 s after the pointer moves away from them, and null hides them now. Floating panels, the toolbar and the Control bar stay hidden, and Tab or Shift+Tab shows the panels for good. Fails and changes nothing while the panels show, in Presentation Mode, for any other side, or when no panel is docked on that side; returns the side shown or null
````

## `window.pathfinder.compoundShapes` — Shape Mode Buttons Make Compound Shapes

**UI-only** (needs the open VectorCraft window)

````text
{} toggles the Compound Shapes add-on's setting: on, the Pathfinder panel's Shape Mode buttons make a compound shape and Alt-click gives the permanent Pathfinder result; off (the default), the other way round. Members of a compound shape selected always take the mode
````

## `window.pluginPanel` — Plug-in Panel

**UI-only** (needs the open VectorCraft window)

````text
{id: a panel plug-in (plugin.list kind panel)} show the plug-in's panel as window.panel does (panel id `plugin:<id>`, which window.panel.* moves, docks and closes): floating the first time, else where it was, with its group when they were hidden together; one that shows is left be; refused in Presentation Mode. Window › Plug-ins lists them as window.panel {panel, toggle: true} items, which also hide them. Drawn for the first time since it opened (closed or hidden, it forgets what it showed), it sends the plug-in an open event (plugin.panelEvent) and shows its answer; its buttons, checkboxes, dropdowns and committed fields send events of their own → {open: id, panel}
````

## `window.previousDocument` — Previous Document

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+F6`

````text
{} make the open document before the current one in tab order the current one, as a click on its tab does (before the first document it goes to the last, and from the Home screen to the last); each view window.newWindow opened is a step of its own; returns {index}, with `view` for a document with more than one view
````

## `window.quickPenToolbar` — Quick Pen Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{} show or hide the toolbar the Quick Pen tool shows on the canvas (toggles; returns whether it shows), as Window › Quick Pen Toolbar and the toolbar's More Options › Hide Toolbar do; selecting the Quick Pen tool shows it again
````

## `window.quickPenToolbar.pin` — Pin Toolbar Position

**UI-only** (needs the open VectorCraft window)

````text
{pinned?: bool} keep the Quick Pen toolbar where it is in the canvas window instead of following the drawing (true), let it follow the drawing again from where it is (false) or toggle (omitted), as the toolbar's More Options menu does; returns the new state
````

## `window.quickPenToolbar.reset` — Reset Toolbar Position

**UI-only** (needs the open VectorCraft window)

````text
{} unpin the Quick Pen toolbar and put it back beside the drawing
````

## `window.swatchLibrary` — Swatch Library

**UI-only** (needs the open VectorCraft window)

````text
{library: id or name (see swatch.library.list), or the id of a persistent panel's missing library | null (close every swatch library panel)} open the swatch library in a read-only panel of its own, floating (panel id `library:swatches:<id>`, which window.panel.* moves, docks and closes), or bring its panel forward when it is open; clicking a swatch there runs swatch.library.add with apply. ui.libraryPanel sets its view, find field and Persistent (ui.inspect: ui.library_panels) → {open: id, panel, name, count}
````

## `window.swatchLibrary.other` — Other Library…

**UI-only** (needs the open VectorCraft window)

````text
{path?} (default: pick a file) load a .vcswatches, .gpl, .ase or .acb (color book) library, or another document's swatches (engine: swatch.library.load), and open it in its library panel
````

## `window.symbolLibrary` — Symbol Library

**UI-only** (needs the open VectorCraft window)

````text
{library: id or name (see symbol.libraries) | null (close)} open a symbol library in a library panel of its own (UI state `library_panels`, kind symbols); clicking a symbol there runs symbol.addFromLibrary, dragging one onto the canvas runs it with place → {open, panel, name, count}
````

## `window.symbolLibrary.other` — Other Library…

**UI-only** (needs the open VectorCraft window)

````text
{path?} (default: pick a file) load the symbols of another document or a saved symbol library (engine: symbol.loadLibrary), and open them in a library panel
````

## `window.taskBar` — Contextual Task Bar

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `window.taskBar.actions` — Bar Actions

**UI-only** (needs the open VectorCraft window)

````text
{action: "imageTrace"|"cropImage"|"removeBackground"|"conceptToVector"|"embed"|"relink"|"editOriginal"|"removeAnchorPoints"|"join"|"cutPath"|"convertToCorner"|"convertToSmooth"|"group"|"makeClippingMask"|"unite"|"expand"|"editClippingPath"|"releaseClippingMask"|"ungroup"|"isolate"|"editPath"|"releaseCompoundPath"|"createOutlines"|"convertToPointType"|"convertToAreaType"|"typeOnPathOptions"|"centerOnTop"|"centerOnBottom"|"dynamicText"|"offsetPath"|"simplify"|"smooth"|"duplicate"|"drawPencil"|"placeImage"|"fidelity"|"smoothToolOptions"|"resizeArtboard"|"duplicateArtboards"|"rearrangeArtboards"|"exportArtboards"|"fill"|"stroke"|"recolor"|"lock"|"shapeProperties", visible?: bool} show (true), hide (false) or toggle (omitted or null) one of the Contextual Task Bar's actions or chips, as the bar's More Options › Bar Actions does; an action that is off stays out of the bar and out of More Options, and turning one off changes only the bar; `join` is both Connect and Join; every action starts on; kept with the preferences and with the workspace; another action, or a `visible` that is not true, false or null, is an error and changes nothing; returns {action, visible}
````

## `window.taskBar.pin` — Pin Bar Position

**UI-only** (needs the open VectorCraft window)

````text
{pinned?: bool} keep the Contextual Task Bar where it is instead of following the selection (true), let it follow the selection again from where it is (false) or toggle (omitted), as the bar's More Options menu does; returns the new state
````

## `window.taskBar.reset` — Reset Bar Position

**UI-only** (needs the open VectorCraft window)

````text
{} unpin the Contextual Task Bar and put it back under the selection
````

## `window.taskBar.resetActions` — Reset Bar Actions

**UI-only** (needs the open VectorCraft window)

````text
{} show every Contextual Task Bar action and chip that Bar Actions turned off, as the bar's More Options › Reset Bar Actions does; returns the ids shown again
````

## `window.toolbar` — Tools

**UI-only** (needs the open VectorCraft window)

````text
{} toggle the Tools panel; a strip hidden with it reopens if a current group starts with the strip's first tool
````

## `window.toolbar.custom` — Show Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{name: string, show?: bool} show (true), hide (false) or toggle (omitted) the toolbar made with New Toolbar called `name`, as its item under Window › Toolbars does (its title bar's × hides it); a strip hidden with it reopens if a current group of several tools starts with the strip's first tool; shown after Tab hid the toolbars, it shows alone and the others are turned off; returns the new state
````

## `window.toolbar.delete` — Delete Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{name: string} delete the toolbar made with New Toolbar called `name`, and the groups torn off it, from the current workspace, as Manage Toolbars' trash can does
````

## `window.toolbar.dock` — Dock Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{name: string, side?: left|right, order?: int} dock the toolbar made with New Toolbar called `name` as a column of the dock along the window's left or right edge (omitted: the edge it docks at, else the edge it docked at last, the left at first), as dragging its title bar to that edge does; a hidden toolbar shows; `order` is its column's place in that edge's dock, 0 at the window's edge (omitted: the innermost, or where it is when it docks at that edge already); a bad `side` or `order` is an error and changes nothing; returns {toolbar, floating, side, order, pos}, `pos` its top-left corner while it floats (else null)
````

## `window.toolbar.duplicate` — Duplicate Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{name?: string} copy the toolbar made with New Toolbar called `name`, with its tools, as "`name` Copy" (omitted: make a blank toolbar called "Toolbar N"), as Manage Toolbars' + does; the copy shows and is kept with the current workspace; returns {toolbar: name}
````

## `window.toolbar.float` — Float Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{name: string, x?: number, y?: number} float the toolbar made with New Toolbar called `name` with its top-left corner at x, y in window points (both or neither, each from -1000000 to 1000000; omitted: where the dock floats a panel, and a floating toolbar stays where it is), as dragging its title bar out of the dock does; a hidden toolbar shows; returns {toolbar, floating, side, order, pos}
````

## `window.toolbar.list` — List Toolbars

**UI-only** (needs the open VectorCraft window)

````text
{} the toolbars made with New Toolbar in the current workspace: [{name, shown, double, slots, commands, labels, floating, side, order}], `commands` the Command Palette results of its command buttons, `labels` the labels given to them with Rename Button… ({command: label}), `side` the edge it docks at (while floating, the edge it docked at last) and `order` its column's place in that edge's dock, 0 at the window's edge, while docked (else null)
````

## `window.toolbar.manage` — Manage Toolbars…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Manage Toolbars dialog, which lists the toolbars made with New Toolbar: a name typed for the selected one renames it, + copies it (none selected: makes a blank toolbar) and the trash can deletes it
````

## `window.toolbar.new` — New Toolbar…

**UI-only** (needs the open VectorCraft window)

````text
{name?: string} make a blank toolbar called `name`, of at most 200 characters (omitted: a dialog asks for the name), floating beside the Tools panel and listed under Window › Toolbars; its ••• button opens the All Tools drawer to fill it (window.editToolbar with `toolbar`); it is kept with the current workspace; returns {toolbar: name}
````

## `window.toolbar.rename` — Rename Toolbar

**UI-only** (needs the open VectorCraft window)

````text
{name: string, to: string} give the toolbar made with New Toolbar called `name` the name `to` (not empty, at most 200 characters, not another toolbar's whatever the case), as typing a name in Manage Toolbars does; returns {toolbar: name}
````

## `window.toolbarAdvanced` — Toolbar: Advanced / Basic

**UI-only** (needs the open VectorCraft window)

````text
{advanced?: bool} give the Tools panel the Advanced toolbar (true) or the Basic one (false), as the All Tools drawer's menu does, which then edits the Tools panel's toolbar also when it was editing one made with New Toolbar; omitted, toggle between them; an open strip torn off the Tools panel whose group the new toolbar lacks closes; returns the new state
````

## `window.toolbarColumns` — Toolbar: Single/Double Column

**UI-only** (needs the open VectorCraft window)

````text
{double?: bool, toolbar?: name} show the toolbar's tools (with `toolbar`, that toolbar made with New Toolbar's) in two columns (true), one (false) or toggle (omitted), as the double arrow at the top of the toolbar does; returns the new state
````

## `window.toolbarCompact` — Compact Tools

**UI-only** (needs the open VectorCraft window)

````text
{on?: bool} use smaller tool cells and a narrower main Tools panel (true), restore its regular spacing (false), or toggle (omitted or null); the choice starts off and is kept with the workspace, independently of one/two columns and Basic/Advanced or edited tools. Tool icons and footer controls keep their size; tool flyouts, torn-off groups and named custom toolbars keep their spacing. A value other than true, false or null is an error and changes nothing; returns the new state
````

## `window.userBrushLibrary1` — User Brush Library 1

**UI-only** (needs the open VectorCraft window)

````text
{} open the 1. User Defined brush library (brush.libraries, category user)
````

## `window.userBrushLibrary10` — User Brush Library 10

**UI-only** (needs the open VectorCraft window)

````text
{} open the 10. User Defined brush library
````

## `window.userBrushLibrary2` — User Brush Library 2

**UI-only** (needs the open VectorCraft window)

````text
{} open the 2. User Defined brush library
````

## `window.userBrushLibrary3` — User Brush Library 3

**UI-only** (needs the open VectorCraft window)

````text
{} open the 3. User Defined brush library
````

## `window.userBrushLibrary4` — User Brush Library 4

**UI-only** (needs the open VectorCraft window)

````text
{} open the 4. User Defined brush library
````

## `window.userBrushLibrary5` — User Brush Library 5

**UI-only** (needs the open VectorCraft window)

````text
{} open the 5. User Defined brush library
````

## `window.userBrushLibrary6` — User Brush Library 6

**UI-only** (needs the open VectorCraft window)

````text
{} open the 6. User Defined brush library
````

## `window.userBrushLibrary7` — User Brush Library 7

**UI-only** (needs the open VectorCraft window)

````text
{} open the 7. User Defined brush library
````

## `window.userBrushLibrary8` — User Brush Library 8

**UI-only** (needs the open VectorCraft window)

````text
{} open the 8. User Defined brush library
````

## `window.userBrushLibrary9` — User Brush Library 9

**UI-only** (needs the open VectorCraft window)

````text
{} open the 9. User Defined brush library
````

## `window.userGraphicStyleLibrary1` — User Graphic Style Library 1

**UI-only** (needs the open VectorCraft window)

````text
{} open the 1. User Defined graphic style library (graphicStyle.libraries, category user)
````

## `window.userGraphicStyleLibrary10` — User Graphic Style Library 10

**UI-only** (needs the open VectorCraft window)

````text
{} open the 10. User Defined graphic style library
````

## `window.userGraphicStyleLibrary2` — User Graphic Style Library 2

**UI-only** (needs the open VectorCraft window)

````text
{} open the 2. User Defined graphic style library
````

## `window.userGraphicStyleLibrary3` — User Graphic Style Library 3

**UI-only** (needs the open VectorCraft window)

````text
{} open the 3. User Defined graphic style library
````

## `window.userGraphicStyleLibrary4` — User Graphic Style Library 4

**UI-only** (needs the open VectorCraft window)

````text
{} open the 4. User Defined graphic style library
````

## `window.userGraphicStyleLibrary5` — User Graphic Style Library 5

**UI-only** (needs the open VectorCraft window)

````text
{} open the 5. User Defined graphic style library
````

## `window.userGraphicStyleLibrary6` — User Graphic Style Library 6

**UI-only** (needs the open VectorCraft window)

````text
{} open the 6. User Defined graphic style library
````

## `window.userGraphicStyleLibrary7` — User Graphic Style Library 7

**UI-only** (needs the open VectorCraft window)

````text
{} open the 7. User Defined graphic style library
````

## `window.userGraphicStyleLibrary8` — User Graphic Style Library 8

**UI-only** (needs the open VectorCraft window)

````text
{} open the 8. User Defined graphic style library
````

## `window.userGraphicStyleLibrary9` — User Graphic Style Library 9

**UI-only** (needs the open VectorCraft window)

````text
{} open the 9. User Defined graphic style library
````

## `window.userSwatchLibrary1` — User Swatch Library 1

**UI-only** (needs the open VectorCraft window)

````text
{} open the 1. User Defined swatch library (swatch.library.list, category user)
````

## `window.userSwatchLibrary10` — User Swatch Library 10

**UI-only** (needs the open VectorCraft window)

````text
{} open the 10. User Defined swatch library
````

## `window.userSwatchLibrary2` — User Swatch Library 2

**UI-only** (needs the open VectorCraft window)

````text
{} open the 2. User Defined swatch library
````

## `window.userSwatchLibrary3` — User Swatch Library 3

**UI-only** (needs the open VectorCraft window)

````text
{} open the 3. User Defined swatch library
````

## `window.userSwatchLibrary4` — User Swatch Library 4

**UI-only** (needs the open VectorCraft window)

````text
{} open the 4. User Defined swatch library
````

## `window.userSwatchLibrary5` — User Swatch Library 5

**UI-only** (needs the open VectorCraft window)

````text
{} open the 5. User Defined swatch library
````

## `window.userSwatchLibrary6` — User Swatch Library 6

**UI-only** (needs the open VectorCraft window)

````text
{} open the 6. User Defined swatch library
````

## `window.userSwatchLibrary7` — User Swatch Library 7

**UI-only** (needs the open VectorCraft window)

````text
{} open the 7. User Defined swatch library
````

## `window.userSwatchLibrary8` — User Swatch Library 8

**UI-only** (needs the open VectorCraft window)

````text
{} open the 8. User Defined swatch library
````

## `window.userSwatchLibrary9` — User Swatch Library 9

**UI-only** (needs the open VectorCraft window)

````text
{} open the 9. User Defined swatch library
````

## `window.userSymbolLibrary1` — User Symbol Library 1

**UI-only** (needs the open VectorCraft window)

````text
{} open the 1. User Defined symbol library (symbol.libraries, category user)
````

## `window.userSymbolLibrary10` — User Symbol Library 10

**UI-only** (needs the open VectorCraft window)

````text
{} open the 10. User Defined symbol library
````

## `window.userSymbolLibrary2` — User Symbol Library 2

**UI-only** (needs the open VectorCraft window)

````text
{} open the 2. User Defined symbol library
````

## `window.userSymbolLibrary3` — User Symbol Library 3

**UI-only** (needs the open VectorCraft window)

````text
{} open the 3. User Defined symbol library
````

## `window.userSymbolLibrary4` — User Symbol Library 4

**UI-only** (needs the open VectorCraft window)

````text
{} open the 4. User Defined symbol library
````

## `window.userSymbolLibrary5` — User Symbol Library 5

**UI-only** (needs the open VectorCraft window)

````text
{} open the 5. User Defined symbol library
````

## `window.userSymbolLibrary6` — User Symbol Library 6

**UI-only** (needs the open VectorCraft window)

````text
{} open the 6. User Defined symbol library
````

## `window.userSymbolLibrary7` — User Symbol Library 7

**UI-only** (needs the open VectorCraft window)

````text
{} open the 7. User Defined symbol library
````

## `window.userSymbolLibrary8` — User Symbol Library 8

**UI-only** (needs the open VectorCraft window)

````text
{} open the 8. User Defined symbol library
````

## `window.userSymbolLibrary9` — User Symbol Library 9

**UI-only** (needs the open VectorCraft window)

````text
{} open the 9. User Defined symbol library
````

## `window.workspace` — Workspace

**UI-only** (needs the open VectorCraft window)

````text
{name} switch workspace (Essentials, Essentials Classic, Painting, …): the one left keeps its layout changes, and the one switched to comes back as it was left (as saved if never changed)
````

## `window.workspace.delete` — Delete Workspace

**UI-only** (needs the open VectorCraft window)

````text
{name}
````

## `window.workspace.export` — Export Workspace…

**UI-only** (needs the open VectorCraft window)

````text
{name, path?} writes a saved workspace file
````

## `window.workspace.import` — Import Workspace…

**UI-only** (needs the open VectorCraft window)

````text
{path?} adds a saved workspace, keeping the current layout
````

## `window.workspace.list` — List Workspaces

**UI-only** (needs the open VectorCraft window)

````text
{} → {current, units: the current workspace's units {stroke?, type?}, workspaces: every name, custom: the saved workspaces' records with their names}
````

## `window.workspace.manage` — Manage Workspaces…

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `window.workspace.new` — New Workspace…

**UI-only** (needs the open VectorCraft window)

````text
{name?} save the current layout
````

## `window.workspace.options` — Workspace Options…

**UI-only** (needs the open VectorCraft window)

````text
{} open Workspace Options: the Stroke and Type units the current workspace uses in place of Preferences › Units; OK runs window.workspace.setUnits with the rows that changed, on the workspace it opened in (an error after switching workspaces, even if switched back); returns {dialog}; an error without a window
````

## `window.workspace.rename` — Rename Workspace

**UI-only** (needs the open VectorCraft window)

````text
{name, to}
````

## `window.workspace.reset` — Reset Essentials

**UI-only** (needs the open VectorCraft window)

````text
{} reset the current workspace to the way it was saved, dropping the layout changes made in it
````

## `window.workspace.setUnits` — Set Workspace Units

**UI-only** (needs the open VectorCraft window)

````text
{stroke?, type?} set the units the current workspace uses in place of Preferences › Units › Stroke and Type: each a unit those preferences offer, or null to follow the preference; a key left out keeps its unit. A user workspace saves them, so Reset keeps them; in a built-in workspace Reset drops them. The document's units and the preferences are unchanged. An unknown key, another value or a unit the preference does not offer is an error and changes nothing → {workspace, units: {stroke?, type?}}
````
