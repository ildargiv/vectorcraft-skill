# `view` — 91 commands

[← command index](../commands-index.md)

## `view.actualSize` — Actual Size

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+1`

````text
{} 100%: with Display Print Size at 100% Zoom off, one document point per screen point; on, one document inch fills an inch of the display that shows the window, measured from the physical size the system reports for it, or 96 screen points where it reports none or a size no display has; the same at every UI Scaling
````

## `view.artboards` — Hide Artboards

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+H`

````text
{}
````

## `view.boundingBox` — Hide Bounding Box

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+B`

````text
{}
````

## `view.capsLock` — Caps Lock Cursor State

````text
{on?: bool} set or read the Caps Lock state the desktop app reports; while it is on, the drawing tools show the precise crosshair, and Use Precise Cursors keeps its saved value → {on}
````

## `view.cornerWidget` — Hide Corner Widget

**UI-only** (needs the open VectorCraft window)

````text
{} toggle the live corner widgets
````

## `view.curvatureComb` — Show Curvature Comb

**UI-only** (needs the open VectorCraft window)

````text
{} toggle drawing the curvature comb of the selected paths and compound paths while edges show: 16 teeth per segment along the normal, on the outer side of the bend, each as long as the curvature there (a radius of 100 screen points gives a 20-point tooth at any zoom), with a line through their tips in the layer color that starts again where the path turns back on itself at a cusp, a straight segment included; about 20,000 teeth at most, fewer per segment on a large selection; a view setting, not saved in the document and not an undo step → true when on
````

## `view.drawMode` — Drawing Mode

shortcut `Shift+D` · currently disabled

````text
{mode?: normal|behind|inside} (inside needs one selected path, compound path or type; no param cycles normal → behind → inside → normal, going from behind back to normal when Draw Inside can't draw into the selection; when the Draw Inside target is isolated, drawing or pasting into it moves isolation to its clip group)
````

## `view.edges` — Hide Edges

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+H`

````text
{}
````

## `view.firstArtboard` — First Artboard

**UI-only** (needs the open VectorCraft window)

````text
{} the status bar navigator's First Artboard button: view.goToArtboard {index: "first"} → {index}
````

## `view.fitAll` — Fit All in Window

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+0`

````text
{}
````

## `view.fitArtboard` — Fit Artboard in Window

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+0`

````text
{}
````

## `view.globalRulers` — Change to Global Rulers

shortcut `Cmd+Alt+R` · currently disabled · menu: View › Rulers

````text
{global?: bool (default: toggle)} global rulers measure the whole document from one zero point; artboard rulers (a new document's) from the active artboard's top-left corner, or the zero point set for it. Saved with the document → {global}
````

## `view.goToArtboard` — Go to Artboard

**UI-only** (needs the open VectorCraft window)

````text
{index: 0-based number | "first" | "previous" | "next" | "last"} make that artboard the status bar navigator's (the one Fit Artboard in Window and Actual Size show) and fit it in the window → {index}
````

## `view.goto1` — Saved View 1

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 1. saved view
````

## `view.goto10` — Saved View 10

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 10. saved view
````

## `view.goto11` — Saved View 11

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 11. saved view
````

## `view.goto12` — Saved View 12

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 12. saved view
````

## `view.goto13` — Saved View 13

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 13. saved view
````

## `view.goto14` — Saved View 14

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 14. saved view
````

## `view.goto15` — Saved View 15

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 15. saved view
````

## `view.goto16` — Saved View 16

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 16. saved view
````

## `view.goto17` — Saved View 17

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 17. saved view
````

## `view.goto18` — Saved View 18

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 18. saved view
````

## `view.goto19` — Saved View 19

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 19. saved view
````

## `view.goto2` — Saved View 2

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 2. saved view
````

## `view.goto20` — Saved View 20

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 20. saved view
````

## `view.goto21` — Saved View 21

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 21. saved view
````

## `view.goto22` — Saved View 22

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 22. saved view
````

## `view.goto23` — Saved View 23

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 23. saved view
````

## `view.goto24` — Saved View 24

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 24. saved view
````

## `view.goto25` — Saved View 25

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 25. saved view
````

## `view.goto3` — Saved View 3

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 3. saved view
````

## `view.goto4` — Saved View 4

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 4. saved view
````

## `view.goto5` — Saved View 5

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 5. saved view
````

## `view.goto6` — Saved View 6

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 6. saved view
````

## `view.goto7` — Saved View 7

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 7. saved view
````

## `view.goto8` — Saved View 8

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 8. saved view
````

## `view.goto9` — Saved View 9

**UI-only** (needs the open VectorCraft window)

````text
{} go to the 9. saved view
````

## `view.gradientAnnotator` — Hide Gradient Annotator

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+G`

````text
{} toggle the Gradient tool's annotator
````

## `view.grid` — Show Grid

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+'`

````text
{}
````

## `view.guides` — Hide Guides

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+;`

````text
{}
````

## `view.guides.clear` — Clear Guides

currently disabled · menu: View › Guides

````text
{} delete all ruler guides and guide paths → {count}
````

## `view.guides.lock` — Lock Guides

shortcut `Cmd+Alt+;` · currently disabled · menu: View › Guides

````text
{locked?: bool} toggle (or set) the session's guide lock, leaving the lockGuidesByDefault preference as it is; locking deselects the ruler guides and guide paths in every open document; guide.add and a guide dragged out of a ruler still make new guides while locked → {locked}
````

## `view.guides.make` — Make Guides

shortcut `Cmd+5` · currently disabled · menu: View › Guides

````text
{} turn the selected paths into guides → {count}
````

## `view.guides.release` — Release Guides

shortcut `Cmd+Alt+5` · currently disabled · menu: View › Guides

````text
{index?: a ruler guide's index, ids?: [guide path id…]} turn guides into paths: index releases that ruler guide and ids release those guide paths (and the guide paths inside them); otherwise the selected guide paths and ruler guides are released, and with no guide selected every guide path is released; a ruler guide becomes a straight path with no fill or stroke, across its artboard or, for a canvas guide, across the bounds of all the artboards; an angled artboard guide that misses its artboard or touches only one of its corners stays a ruler guide, counted in skipped, and an error says so when nothing else is released; index and ids need guides unlocked; one undo step, the released paths selected → {count, skipped}
````

## `view.lastArtboard` — Last Artboard

**UI-only** (needs the open VectorCraft window)

````text
{} the navigator's Last Artboard button: view.goToArtboard {index: "last"} → {index}
````

## `view.livePaintGaps` — Show Live Paint Gaps

**UI-only** (needs the open VectorCraft window)

````text
{} toggle drawing the gaps of the selected Live Paint groups (those livePaint.info lists) in each group's Gap Preview Color while edges show → true when on
````

## `view.nextArtboard` — Next Artboard

**UI-only** (needs the open VectorCraft window)

````text
{} the navigator's Next Artboard button: view.goToArtboard {index: "next"} → {index}
````

## `view.outline` — Outline

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Y`

````text
{} toggle Outline/Preview
````

## `view.overprintPreview` — Overprint Preview

shortcut `Cmd+Alt+Shift+Y` · menu: View

````text
{on?: bool (default: toggle)} → proof state
````

## `view.pixelPreview` — Pixel Preview

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+Y`

````text
{}
````

## `view.preciseCursors` — Use Precise Cursors

**UI-only** (needs the open VectorCraft window)

````text
{} toggle General › Use Precise Cursors: the drawing tools' pointers become a crosshair → true when on
````

## `view.presentation` — Presentation Mode

**UI-only** (needs the open VectorCraft window) · shortcut `Shift+F`

````text
{}
````

## `view.previousArtboard` — Previous Artboard

**UI-only** (needs the open VectorCraft window)

````text
{} the navigator's Previous Artboard button: view.goToArtboard {index: "previous"} → {index}
````

## `view.printTiling` — Show Print Tiling

currently disabled · menu: View

````text
{on?: bool (default: toggle)} show the pages of the document's print settings on the canvas (each document has its own setting; the Print Tiling tool shows them too) → {on}
````

## `view.proofColors` — Proof Colors

menu: View

````text
{on?: bool (default: toggle)} → proof state
````

## `view.proofSetup` — Proof Setup

menu: View › Proof Setup

````text
{target?: "workingCmyk"|"cmyk:<profile>"|"rgb:<profile>"|"legacyMacRgb"|"srgb"|"monitorRgb"|"protanopia"|"deuteranopia"|"tritanopia" (cmyk: and rgb: name a CMYK or RGB profile of color.loadProfile or the built-in ones: the device to simulate), intent? (used while preserveNumbers is off), simulatePaper?: bool, preserveNumbers?: bool (Preserve CMYK or RGB Numbers: the colors' numbers in the document's space go to the device unchanged), simulateBlack?: bool (Simulate Black Ink: the device's black shows as the dark gray it prints; simulatePaper does this too; CMYK devices only, as simulatePaper), proof?: bool (also turn Proof Colors on)} → proof state
````

## `view.proofSetup.list` — Saved Proof Setups

````text
{} the proof setup files in the Proof Setups folder next to the preferences, by name, at most 100 → {folder (null without the folder), setups: [{name, path}], truncated}
````

## `view.proofSetup.load` — Load Proof Setup…

````text
{path?: file | name?: a setup in the Proof Setups folder (exactly one of the two)} read a proof setup file of at most 64 KiB that view.proofSetup.save wrote, make it the proof setup and turn Proof Colors on → {path} and the proof state. A file whose device names a profile that is not loaded is refused and nothing changes
````

## `view.proofSetup.read` — Read Proof Setup

````text
{path?: file | name?: a setup in the Proof Setups folder (exactly one of the two)} the settings of a proof setup file, read as view.proofSetup.load reads it, without changing the proof view → {path, target, intent, simulatePaper, preserveNumbers, simulateBlack}
````

## `view.proofSetup.save` — Save Proof Setup…

````text
{path?: file | name?: a setup in the Proof Setups folder next to the preferences (at most 100 characters and no path characters; exactly one of the two), target?, intent?, simulatePaper?, preserveNumbers?, simulateBlack? (as view.proofSetup; default: the current proof setup's)} write a custom proof setup to a VectorCraft proof setup file (.vcproof, JSON) without changing the proof view. The target must be a device: workingCmyk, cmyk:<profile> or rgb:<profile> → {path, target, intent, simulatePaper, preserveNumbers, simulateBlack}
````

## `view.refreshMonitorProfile` — Refresh Monitor Profile

**UI-only** (needs the open VectorCraft window)

````text
{} read the display's profile for Use Monitor Profile for Canvas (monitorProfileDisplay) again on the next frame, without waiting for the 10-second reading or the 1-second display check; while a reading runs, the request waits for it to end → {requested: true}, before the profile is read (ui.inspect › displayProfile reports the reading, and readRequested while it waits); an error while the preference is off, and where nothing reads the display's profile (the web build)
````

## `view.rotate` — Rotate View

**UI-only** (needs the open VectorCraft window)

````text
{angle: degrees, clockwise on screen as the status bar shows it} turn the view to that angle about the center of the canvas; returns {angle}, normalized to (-180, 180]
````

## `view.rotateReset` — Reset Rotate View

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+1`

````text
{}
````

## `view.rotateToSelection` — Rotate View to Selection

**UI-only** (needs the open VectorCraft window)

````text
{} turn the view about the center of the canvas to the angle the selected objects share (selectionRotation in document.inspect, 0 when they differ), so their bounding box is square to the window; returns {angle}
````

## `view.rulers` — Show Rulers

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+R`

````text
{}
````

## `view.saved.edit` — Edit Views…

currently disabled · menu: View

````text
{name?: string, newName?: string (rename), delete?: bool, edits?: [{name: string, newName?: string, delete?: bool}…] (instead of name)} rename or delete saved views, all in one undo step; names are those before the edit and must stay unique; no params → {views}
````

## `view.saved.list` — Saved Views

currently disabled

````text
{} → {views: [{name, center, zoom, rotation (degrees clockwise)}]}
````

## `view.saved.new` — New View…

currently disabled · menu: View

````text
{name?: string (default: the first free "View N"), center: [x, y], zoom: number > 0 (1 = 100%), rotation?: number deg (default: 0) (clockwise on screen, as view.rotate turns the view)} save a view in the document (the app fills in the current one; at most 25, names up to 255 characters, each name once) → {name, index}
````

## `view.screenMode` — Screen Mode

**UI-only** (needs the open VectorCraft window) · shortcut `F`

````text
{mode?: 0..2} (no param cycles)
````

## `view.separationsPreview` — Separations Preview

````text
{on?: bool, plates?: [names], toggle?: plate, only?: plate, soloToggle?: plate (only that plate, or every plate when it is the only one shown), colorSinglePlate?: bool (one visible plate uses its ink color instead of grayscale)} Separations Preview: show the chosen plates → {on, colorSinglePlate, plates: [{name, spot, visible, rgb}]}
````

## `view.setZoom` — Set Zoom

**UI-only** (needs the open VectorCraft window)

````text
{zoom: percent, center?: [x,y]}
````

## `view.shapeWidgets` — Hide Shape Widgets

**UI-only** (needs the open VectorCraft window)

````text
{on?: bool} hide or show selected live shapes' corner, pie and side widgets for the Selection tool and the shape tools (the shape tools' Control bar button); without `on` it toggles; returns the new state. Direct Selection's corner widgets follow view.cornerWidget alone
````

## `view.showMissingLinks` — Show Missing Links

currently disabled · menu: View

````text
{on?: bool (default: toggle)} show non-printing red outlines and badges on missing linked images and placed documents in the active document; transient view state, no undo step; reads no files (the desktop app scans in the background, links.marked inspects now) → {on}
````

## `view.slices.hide` — Hide Slices

currently disabled · menu: View

````text
{hidden?: bool} toggle (or set) whether the canvas hides the slices (session view state); hiding deselects the slices in every open document, and showing them again leaves them deselected and does not restore the selection that was cleared; while they are hidden no command selects one (an object that is an object slice can still be selected as art) → {hidden}
````

## `view.slices.lock` — Lock Slices

currently disabled · menu: View

````text
{locked?: bool} toggle (or set) the slice lock: locked slices can't be selected or edited with the Slice Selection tool; locking deselects the slices in every open document, and unlocking leaves them deselected and does not restore the selection that was cleared; while it is on no command selects one (an object that is an object slice can still be selected as art) → {locked}
````

## `view.smartGuides` — Smart Guides

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+U`

````text
{}
````

## `view.snapToGlyph` — Snap to Glyph

**UI-only** (needs the open VectorCraft window)

````text
{} toggle: drawing snaps to live-text glyph bounds, and on a single line of type to its baseline, x-height, character widths and glyph anchor points
````

## `view.snapToGlyph.options` — Snap to Glyph Options

````text
{baseline?: bool, xHeight?: bool, bounds?: bool, proximity?: bool, angular?: bool, anchors?: bool} the Character panel's Snap to Glyph options, kept in the preferences (the glyphSnap group, all on by default): which guides View › Snap to Glyph gives: the baseline and x-height of a single line of type, Glyph Bounds (each glyph's edges), Proximity Guides (both edges of each character's width), Angular Guides (a glyph's slanted strokes, and every guide of rotated type) and the glyphs' anchor points; {} reads them → the options
````

## `view.snapToGrid` — Snap to Grid

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+'`

````text
{}
````

## `view.snapToPixel` — Snap to Pixel

**UI-only** (needs the open VectorCraft window)

````text
{} toggle: drawing, moving and scaling land on whole pixels, each while its option in view.snapToPixel.options is on
````

## `view.snapToPixel.options` — Pixel Snapping Options

````text
{drawing?: bool, moving?: bool, scaling?: bool} the Pixel Snapping Options, kept in the preferences (the pixelSnap group, all on by default): which edits View › Snap to Pixel lands on whole pixels: drawing (the points the drawing tools place, the rulers' origin and measured points), moving (the selection, its anchors and segments, artboards and ruler guides moved, and the Rotate, Reflect and Shear tools' drags) and scaling (the edges a bounding-box, Free Transform, artboard or slice handle drags, and the Scale tool's drag); an edit whose option is off snaps as it does with Snap to Pixel off; {} reads them → the options
````

## `view.snapToPoint` — Snap to Point

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+'`

````text
{}
````

## `view.statusBarShow` — Status Bar Show

**UI-only** (needs the open VectorCraft window)

````text
{show: "artboardName" | "currentTool" | "dateTime" | "undos" | "colorProfile"} the status bar's Show menu (a click on its info field): the field shows the name of the artboard the navigator shows, the tool in use (the default), the date and time (local on the desktop, UTC on the web), the active document's undo and redo step counts, or the profile its colors use (the one assigned for its color mode, else, or when that one is not available, that mode's working space); kept with the UI state; any other value is an error → show
````

## `view.template` — Hide Template

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+W`

````text
{} template layers left off the canvas (Show Template draws them again, dimmed as before) → shown
````

## `view.textThreads` — Hide Text Threads

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+Y`

````text
{} toggle the thread lines between threaded text frames
````

## `view.transparencyGrid` — Show Transparency Grid

shortcut `Cmd+Shift+D` · currently disabled · menu: View

````text
{on?: bool (default: toggle)} show the transparency grid behind the active document's artboards (each document has its own setting) → {on}
````

## `view.trimView` — Trim View

**UI-only** (needs the open VectorCraft window)

````text
{} toggle: hide everything outside the artboards
````

## `view.videoRulers` — Show Video Rulers

**UI-only** (needs the open VectorCraft window)

````text
{} the rulers show (as Show Rulers shows them) and count the active artboard in video pixels from its top-left corner, a pixel as wide as its Video Ruler Pixel Aspect Ratio says (artboard.setProps videoRulerPixelAspectRatio) and one point tall; again (Hide Video Rulers), they count in the General unit from the ruler origin as before → whether video rulers show
````

## `view.zoomIn` — Zoom In

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+=`

````text
{}
````

## `view.zoomOut` — Zoom Out

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+-`

````text
{}
````
