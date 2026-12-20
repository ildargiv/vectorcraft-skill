# `ui` — 163 commands

[← command index](../commands-index.md)

## `ui.action.buttonMode` — Button Mode

**UI-only** (needs the open VectorCraft window)

````text
{enabled?: bool} with true, the Actions panel shows every action of every set, in set order and then action order, as a button with its name in its Action Options color (no color: an ordinary button), without set names, steps or checkmarks, and a click on a button plays its action (ui.action.playAt); with false, it shows its list again; left out or null, it switches to the other view. The panel menu's Button Mode runs this and shows a check mark while it is on. The view is kept with the UI preferences. Turning it on while an action records, or an enabled that is not true, false or null, is an error and the view stays → {enabled}
````

## `ui.action.continue` — Continue Action

**UI-only** (needs the open VectorCraft window)

````text
{} play on from the stop the Actions panel's playing action waits at, on the document active now, and close the stop's message box (dialog `actionStopMessage`): the next step runs at once, or at Accelerated the steps up to the next stop as one undo step. The panel's Play Current Selection runs this while an action waits. With no action waiting at a stop it is an error → {results, pending, atStop?}
````

## `ui.action.deleteStep` — Delete Action Step

**UI-only** (needs the open VectorCraft window)

````text
{set: index, action: index, step: index} delete one step, a stop or a command, of the Actions panel's action at action in set (0 is the top set, action or step). The steps after it keep whether they are excluded, and no step of that action stays selected. A Record Stop dialog open on that step closes, and one open on a later step of the action follows it up. A missing or invalid index is an error and changes nothing. Undo does not bring the step back. The panel's Delete Selection runs this for the selected step → {set, action, step}
````

## `ui.action.insertMenuItem` — Insert Menu Item

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, action?: index, step?: index, command, params?: object} insert the command of a menu item as a step, without running it; the step plays as choosing the item runs it. command and params (default {}) must be those of a menu item that can be a step: one that runs an engine command, whose label does not end with "…", outside the VectorCraft, File, Window and Help menus, and that is not Undo, Redo, a Paste, a batch (command.batch), a preference (prefs.*) or action (action.*) command, an Object › Align item, Image Trace's Make or Make and Expand, Pattern's Make or Edit Pattern, a saved selection, saved view or recent font item, or a plug-in's item. The place is as ui.action.insertStop takes it: with set and action, after step, else after the action's last step; without them, the recording in progress. The new step becomes the panel's selected step, and its action and set become the selected ones. A command and params that no such menu item has, a param of another type, params that are not an object, no action and no recording, or a step that would give the action more than 10,000 steps or its set's file more than 8 MiB, counting the steps that the recording in progress adds to the set, is an error and changes nothing. The panel menu's Insert Menu Item… (dialog `actionInsertMenuItem` with find, command, params, set, action and step) runs this on OK → {set, action, step}, or {recording: true}
````

## `ui.action.insertSelectObject` — Select Object

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, action?: index, step?: index, note, caseSensitive?: bool, wholeWord?: bool} insert a Select Object step, without running it: playback runs select.byNote {note, caseSensitive, wholeWord}, which selects the objects whose Attributes note matches note, and a playback that finds no such object stops there with an error. note loses its leading and trailing spaces and must then be 1 to 1,024 bytes; caseSensitive and wholeWord default to false. The place is as ui.action.insertStop takes it: with set and action, after step, else after the action's last step; without them, the recording in progress. The new step becomes the panel's selected step, and its action and set become the selected ones. A missing or empty note, a param of another type, params that are not an object, no action and no recording, or a step that would give the action more than 10,000 steps or its set's file more than 8 MiB, counting the steps that the recording in progress adds to the set, is an error and changes nothing. The panel menu's Select Object… (dialog `actionSelectObject`, Set Selection, with note, caseSensitive, wholeWord, set, action and step) runs this on OK → {set, action, step}, or {recording: true}
````

## `ui.action.insertSelectPath` — Insert Select Path

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, action?: index, step?: index} insert a Select Path step for the path selected in the active document, without changing the selection: the step `select.storedPath {id, fingerprint}` stores the path's id and a fingerprint of its kind, fill rule and anchors, and playback selects only that path while it is still there unchanged and can be selected, else the step is an error. The selection must be one whole path or compound path that can be selected: not anchors or segments alone, several objects, a group, type or another kind of object, a guide, a member of a compound path, or a hidden or locked object. The place is as ui.action.insertStop takes it: with set and action, after step, else after the action's last step; without them, the recording in progress. The new step becomes the panel's selected step, and its action and set become the selected ones. No document, a selection that is not such a path, a param of another type, params that are not an object, no action and no recording, or a step that would give the action more than 10,000 steps or its set's file more than 8 MiB, counting the steps that the recording in progress adds to the set, is an error and changes nothing. The panel menu's Insert Select Path runs this, for the selected step or action or the recording in progress → {set, action, step}, or {recording: true}
````

## `ui.action.insertStop` — Insert Stop

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, action?: index, step?: index, message?, allowContinue?: bool} insert a stop, at which a playing action waits and shows message. With set and action (0 is the top set or action), the stop goes into that action, after step, else after its last step; without them it goes into the recording in progress, after the steps recorded so far. message defaults to none, and allowContinue, which offers Continue in the message box, defaults to false. A stop in an action becomes the panel's selected step, and its action and set become the selected ones. An index past the last set, action or step, a param of another type, params that are not an object, no action and no recording, or a stop that would give the action more than 10,000 steps or its set's file more than 8 MiB, counting the steps that the recording in progress adds to the set, is an error and changes nothing. The panel menu's Insert Stop… (dialog `actionStopRecord` with message, allowContinue, set, action and step) runs this on OK → {set, action, step}, or {recording: true}
````

## `ui.action.moveStep` — Move Action Step

**UI-only** (needs the open VectorCraft window)

````text
{set: index, action: index, step: index, toSet?: index, toAction?: index, before: index} move one step, a stop or a command, of the Actions panel's action at action in set (0 is the top set, action or step) into the action at toAction in toSet (default: the same set and action), before the step at index before there, or after its last step when before is its number of steps; before counts the steps as they are before the move. The step keeps its params and whether it is excluded, and the other steps keep theirs. A selected step stays selected, and a moved selected step makes its new action the selected one and its set the current one. A Record Stop dialog open on a step follows the step, and the steps that the recording in progress adds to either action stay after the steps that were before them. A step put back just before or just after itself does not move. A missing or invalid index, or a move that would give the action more than 10,000 steps or its set's file more than 8 MiB, counting the steps that the recording in progress adds to the set, is an error and changes nothing. Undo does not move the step back. Dragging a step row in the panel runs this → {set, action, step, moved}
````

## `ui.action.new` — New Action

**UI-only** (needs the open VectorCraft window)

````text
{set: index, name, key?: 0-15, cmd?, shift?, color?: red|yellow|green|blue|violet, automaticAlignTo?: bool} add an action named name (spaces trimmed from both ends) after the last action of the Actions panel's set at set (0 is the top set) and start recording into it; Stop Playing/Recording (ui.action.stop) ends the recording. key 1 to 15 is the function key F1 to F15 that plays the action (0 or null: none), with cmd (Ctrl, Command on macOS) and shift; color is its Button Mode color (null or "": none), the color of its button in Button Mode (ui.action.buttonMode). Action function keys take priority over command shortcuts and preserve the command's binding. On Windows F1, Ctrl+F4 and Ctrl+F6 cannot be used. automaticAlignTo (false when omitted or null) makes each object.align choose its reference at playback: an active key object, key anchor or key guide, else the artboard for one whole selected object, else the selection; false uses the recorded target, and stored steps stay unchanged. The set becomes current and the new action is selected. The panel's Create New Action button and menu's New Action… (dialog `actionNew` with set, name, key, cmd, shift, color and automaticAlignTo) run this on Record. While an action is recording, and for an index past the last set, an empty name, a key or color that is not one of these, or an action that would give the set more than 1,000 actions or an action set file larger than 8 MiB, it is an error, nothing is added and no recording starts → {set, action}
````

## `ui.action.options` — Action Options

**UI-only** (needs the open VectorCraft window)

````text
{set: index, action: index, name?, key?: 0-15, cmd?, shift?, color?: red|yellow|green|blue|violet, automaticAlignTo?: bool} change the Actions panel's action at action in set (0 is the top set); its steps stay. name renames it (spaces trimmed from both ends), key 1 to 15 with cmd (Ctrl, Command on macOS) and shift sets the function key F1 to F15 that plays it (0 or null: none), and color sets its Button Mode color (null or "": none); a param left out keeps what the action has, and cmd or shift alone changes that modifier of its key. automaticAlignTo overrides each object.align reference at playback with the current key object, key anchor or key guide, else the artboard for one whole selected object, else the selection; false uses the unchanged recorded targets, and omission or null keeps the option. Action function keys take priority over command shortcuts and preserve the command's binding. The panel menu's Action Options… (dialog `actionSetOptions` with set, action, name, key, cmd, shift, color and automaticAlignTo) runs this for the selected action. An index past the last set or action, an empty name, a key or color that is not one of these, or a change that would give the set's action set file more than 8 MiB (counting the steps the recording in progress adds to it; a change that leaves the file as large or makes it smaller is never refused) is an error and changes nothing → {name, key, color, automaticAlignTo}
````

## `ui.action.play` — Play Action

**UI-only** (needs the open VectorCraft window)

````text
{action: name, set?: name} play the Actions panel's action named action at the speed ui.action.playbackOptions sets; set names the set to look in (default: every set). Accelerated plays it as one undoable batch → what command.batch returns. Step by Step and Pause For play its first step now and the others one at a time, each its own undo step, until the last, ui.action.stop, or a step that comes due while a different document is active than after the step before → {results: [the first step's result], pending: the steps left}. An action with a stop, at any speed, plays up to the stop and waits until ui.action.continue or ui.action.stop; at Accelerated the steps between stops are one undoable batch each → {results, pending, atStop?: true when it already waits}. A name no action has, or one that more than one action in the sets looked in has, or an action played while another is still playing step by step or with pauses, is an error and nothing plays
````

## `ui.action.playAt` — Play Action

**UI-only** (needs the open VectorCraft window)

````text
{set: index, action: index} play the Actions panel's action at action in set (0 is the top set) as ui.action.play plays it, and return what ui.action.play returns. A click on an action's button in Button Mode runs this. A missing index, or one that is not a whole number or is past the last set or action, is an error and nothing plays
````

## `ui.action.playbackOptions` — Playback Options

**UI-only** (needs the open VectorCraft window)

````text
{speed?: accelerated|step|pause, seconds?: 1-60} set how the Actions panel plays actions: accelerated (the default) plays every step at once, step plays one step at a time and draws the window after each, and pause waits seconds (a whole number, 1 to 60, VectorCraft's own range) between steps. A param left out keeps its value; the setting is kept with the UI preferences. Any other speed or seconds is an error and changes nothing. The panel menu's Playback Options… (dialog `actionPlayback` with speed and seconds) runs this on OK → {speed, seconds}
````

## `ui.action.record` — Begin Recording

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, action?: index, after?: index} add an automatically named Action N with no steps after the existing actions of the Actions panel's set at set (0 is the top set), by default the current set or the first set, and begin recording into it; with no sets, make Set 1. The set becomes current, and ui.action.stop puts the recorded steps in that action (with none recorded, it stays with no steps). With action, record into the action at action in set instead: ui.action.stop puts the recorded steps after step after of that action, else after its last step, and the steps after them keep whether they are excluded. The panel's Begin Recording button passes the selected action and its selected step; with no action selected, it opens New Action, as the panel's Create New Action button does. action without set, after without action, an index past the last set, action or step, an explicit invalid set, an existing recording, or a set where the new action would give it more than 1,000 actions or an action set file larger than 8 MiB is an error and changes nothing. While an action records, a recorded command whose step would give the action more than 10,000 steps or its set's action set file more than 8 MiB is an error and does not run, and the recording goes on. A recorded command whose step passes a limit only as it runs, from values it adds to its step, keeps its edit and result; the status bar names the limit, later recorded commands are an error and do not run, and ui.action.stop leaves its step out. A save or an export the app writes through its save panel or an options dialog (Save, Save As, Save a Copy, Save as Template, Export As, Save as PDF, Export Selection and the other exports to a file) is recorded once the file is written, as the engine command it stands for with the picked path and chosen options (a save that keeps its path records its resolved format when none was given); a web download or a canceled, refused or failed one is not, and one given a PDF password, an export whose bytes or artwork were prepared before its save panel opened when the journal changed while it was open, or a selection export with an image map or linked-image sidecars, is written and not recorded without checking the recording's limits (the status bar says why) → {set, name}, or with action {set, action, name}
````

## `ui.action.rename` — Rename Action

**UI-only** (needs the open VectorCraft window)

````text
{set: index, action: index, name} rename the Actions panel's action at action in set (0 is the top set) to name, with spaces trimmed from both ends; its steps, function key and color stay. An index past the last set or action, an empty name, or a name that would give the set's action set file more than 8 MiB (counting the steps the recording in progress adds to it; a name that leaves the file as large or makes it smaller is never refused) is an error and renames nothing → {name}
````

## `ui.action.stepsIncluded` — Include Action Steps

**UI-only** (needs the open VectorCraft window)

````text
{set: index, action?: index, step?: index, included: bool, others?: bool} include or exclude the playback of every step in a set, every step in one action, or one step. With a step and others: true, leave that step unchanged and apply included to every other step in its action (Alt/Option-click). Invalid indexes change nothing. An exclusion that would give the set's action set file more than 8 MiB, counting the steps the recording in progress adds to the set, is an error and changes nothing; a change that leaves the file as large or makes it smaller is never refused → {set, action?, step?, included}
````

## `ui.action.stop` — Stop Playing/Recording

**UI-only** (needs the open VectorCraft window)

````text
{} end the Actions panel's recording and keep its steps, in the action ui.action.new or ui.action.record made for it, or the action ui.action.record named, at the place it named, as the panel's Stop Playing/Recording button does. It also ends an action playing step by step or with pauses, or one waiting at a stop, whose message box closes: the steps played stay and the rest do not run. Recorded steps still past 10,000 in the action, or past 8 MiB in its set's action set file, are left out, and the status bar names the limit. With nothing recording or playing it changes nothing → {stopped}
````

## `ui.actionSet.clear` — Clear Actions

**UI-only** (needs the open VectorCraft window)

````text
{ids?: [id]} Clear Actions: delete every set in the Actions panel with its actions, the built-in Default Actions set included, so no set is current or selected; the panel's selected action and step and its expanded actions are cleared, and an open Set Options, New Action, Batch or step dialog that names a set closes. ids holds the panel's own set ids in panel order, which the menu's question passes: when the sets are no longer exactly those, nothing is deleted. With no sets, nothing changes and cleared is 0. Omitted params count as {}. Params of another type, another key, ids that is not a list of ids, or a clear while an action records or plays (also while it waits at a stop) is an error and changes nothing. No undo step is recorded. The panel menu's Clear Actions (disabled with no sets and while an action records or plays) asks first, and OK runs this → {cleared: the number of sets deleted}
````

## `ui.actionSet.delete` — Delete Action Sets

**UI-only** (needs the open VectorCraft window)

````text
{sets?: [index], ids?: [id]} delete the Actions panel's sets at these indexes (0 is the top set), with their actions (default: the current set). ids holds the panel's own set ids, which its question passes: the sets with these ids are deleted wherever they are now, sets is not read, and when one of them no longer exists nothing is deleted. The panel's Delete Selection on selected sets (Shift-click adds a range) asks first, and OK runs this. A recording into a deleted set stops and keeps nothing. An index past the last set is an error → {deleted: n}
````

## `ui.actionSet.duplicate` — Duplicate Action or Action Set

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, action?: index} copy the Actions panel's action at action in set (0 is the top set) to right after it in the same set; without action, copy set with all its actions to right after it (default: the current set). The copy is named after the original with " copy" added, a copied set gets an id of its own, and the copy is selected. The panel menu's Duplicate runs this for the selected action, else the current set. An index past the last set or action, or a copy that would give its set more than 1,000 actions or an action set file larger than 8 MiB, is an error and copies nothing → {set, action?}
````

## `ui.actionSet.load` — Load Actions…

**UI-only** (needs the open VectorCraft window)

````text
{path? | data?: the file's text} read an action set file (.vcactions) at path, else a picked one, and add its set after the Actions panel's sets; a set named like one in the panel gets the next free number (Print 2), and the other sets stay. Files of another version, over 8 MiB, with more than 1,000 actions or with an action of more than 10,000 steps are refused, and so is any set, .aia ones too, that Save Actions… would write larger than 8 MiB (a file with less white space, or a name that gets a number); the panel menu's Load Actions… (disabled where there is no open dialog, the web) → {set: index, name, actions: n}. An action set another app saved as text (.aia, starting /version; read with actionSet.read) comes in with its actions. A step with a label and no recorded values comes in when exactly one menu command has that label (in English or the interface language, any case, no final …), and that command is directly in a top menu, can be recorded in actions, is what its menu bar item runs with no values and opens no dialog (never a submenu's item, a file or document command, Paste, Undo, Redo or an add-on's command), with no params and excluded from playback when it is off in the file. A Set Selection step (found by its internal name, whatever its label) comes in as select.byNote {note, caseSensitive, wholeWord} when it has exactly three recorded values: text (ustring, UTF-8; 1 to 1,024 bytes once trimmed), word and case (boolean, 0 or 1); with any other values it is left out. The other steps, every other step with no label and every other step recorded with values (a recorded menu item too) among them, are left out → {set, name, actions, skipped: [{action, step: its label, else its name}] (the first 1,000), leftOut: n}, and the status bar says how many were left out; a set with no name takes the file's name, else Actions; a file actionSet.read marks truncated is refused, and text that starts /version and isn't an action set gives "not an action set file"
````

## `ui.actionSet.replace` — Replace Actions…

**UI-only** (needs the open VectorCraft window)

````text
{path? | data?: the file's text} read an action set file at path, else a picked one, as ui.actionSet.load reads it (.vcactions and .aia, with the same limits, errors and reports of left-out steps and unknown commands), and replace every set in the Actions panel, the built-in Default Actions set included, with the file's set, which keeps its name. The set becomes current and selected, the panel's selected action and step and its expanded actions are cleared, and an open Set Options, New Action, Batch or step dialog that names a set closes; when the panel already holds only a set that saves alike, in that state, nothing changes, the set keeps its ids and changed is false. Omitted params count as {}. Params of another type, another key, a path or data that is not a string, a file that can't be read or is refused, a canceled pick, or a replace while an action records or plays (also while it waits at a stop) is an error and changes nothing. No undo step is recorded. The panel menu's Replace Actions… (disabled where there is no open dialog, the web, and while an action records or plays) → {changed, set: 0, name, actions: n, unknownCommands?, unknownCount?, skipped?, leftOut?}
````

## `ui.actionSet.reset` — Reset Actions

**UI-only** (needs the open VectorCraft window)

````text
{mode?: "replace" | "append"} Reset Actions. replace (the default) replaces every set in the Actions panel with a new copy of the built-in Default Actions set, makes it current and selected, clears the panel's selected action and step and its expanded actions, and closes an open Set Options, New Action, Batch or step dialog that names a set; when the panel already shows only the built-in set as it comes in that state, nothing changes, the sets keep their ids and changed is false. append adds a new copy of the built-in set after the sets there are, with the next free number when its name is in use (Default Actions 2), and keeps the current set and the selection. Omitted params count as {}. Params of another type, another key, another mode, or a reset while an action records or plays (also while it waits at a stop) is an error and changes nothing. No undo step is recorded. The panel menu's Reset Actions asks first (dialog `actionsQuestion`): OK runs this with replace, Append with append → {changed, mode, set: the first built-in set's index}
````

## `ui.actionSet.save` — Save Actions…

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, id?, path?} write the Actions panel's set at set (0 is the top set; default: the current set) with its actions to an action set file (.vcactions) at path, else a picked file named after the set (the web downloads it). id holds the panel's own set id, which its menu passes: the set with this id is saved wherever it is now, and set is not read. A set over 8 MiB as a file, with more than 1,000 actions or with an action of more than 10,000 steps is not written, nor is a set with a prefs.set step (also in a batch step) that sets a folder preference to a folder (an error names the action and the preference; an empty folder and the scratch disk choices Startup and None save); the panel menu's Save Actions… → {path}
````

## `ui.attributesPanelOptions` — Panel Options…

**UI-only** (needs the open VectorCraft window)

````text
{count?: 1–30 (10 by default)} set how many of the recent URLs (attributes.info › recentUrls, which keeps 30) the Attributes panel's URL menu lists, newest first (kept with the UI state) → {count}; without count, open its Panel Options (dialog `attributesPanelOptions`, field count; OK sets it); an error for a count that is not a whole number from 1 to 30, which changes nothing
````

## `ui.batchDialog` — Batch…

**UI-only** (needs the open VectorCraft window)

````text
{set?: index, action?: index} open Batch (dialog `actionBatch`) for the action at set/action (default: the first action of the first set); OK runs action.batch with the dialog's source, destination and overrides
````

## `ui.blendOptions` — Blend Options…

**UI-only** (needs the open VectorCraft window)

````text
{} open Blend Options (Object › Blend › Blend Options…, the Blend tool's double-click, Alt-click and toolbar button; dialog `blendOptions`: spacing smooth|steps|distance, steps, distance (pt), orientation page|path, preview) on the selected blend's options, previewed live: OK runs object.blend.options as one undo step; with no blend selected it sets what new blends start with
````

## `ui.brushObjectOptions` — Options of Selected Object…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Brushes panel menu's Options of Selected Object (dialog `brushOptions` with `__object`): the Brush Options of the brush that the first selected brushed path paints with, at that path's own settings, without the name field; Art shows width, widthMax/widthMode, flipAlong, flipAcross and overlap, and Pattern scale, scaleMax/scaleMode, spacing, flipAlong, flipAcross and fit, each with colorization; OK runs brush.objectOptions on the brushed paths selected when it opened, with the values changed since it opened (one end of a range or one colorization field changed leaves each path's other values as they are), and the brush stays as it is. An error with nothing painted with a brush selected, for paths painted with brushes of different types and for a bristle brush
````

## `ui.brushOptions` — Brush Options…

**UI-only** (needs the open VectorCraft window)

````text
{name?} (default: the selected path's brush, else the current brush) open its Brush Options, what double-clicking a brush in the Brushes panel opens (dialog `brushOptions`): Calligraphic (fields name, angle −180..180, roundness 0..100, size 0..1296 pt, angleMode/roundnessMode/sizeMode: fixed|random|pressure, angleVariation/roundnessVariation/sizeVariation), Bristle (fields name, shape, size, length, density, thickness, opacity, stiffness), Scatter (fields sizeMin/sizeMax/sizeMode, spacingMin/spacingMax/spacingMode, scatterMin/scatterMax/scatterMode, rotationMin/rotationMax/rotationMode with modes fixed|random|pressure, rotationRelativeTo: page|path, hueJitter 0..180°, saturationJitter 0..100%, brightnessJitter 0..100%), Art (fields width %, scaleMode: proportional|stretch|betweenGuides, guideStart/guideEnd % of the art length, direction: leftToRight|rightToLeft|topToBottom|bottomToTop, flipAlong, flipAcross) or Pattern (fields scale %, scaleMax %, scaleMode: fixed|pressure|tilt|bearing|rotation|stylusWheel, spacing %, fit: stretch|addSpace|approximate, flipAlong, flipAcross); Scatter, Art and Pattern also colorization: none|tints|tintsAndShades|hueShift, keyColor, an eyedropper that samples the preview artwork in Hue Shift mode, and tips: true opens Colorization Tips (what each method does, beside a sample of the brush painted with it), as the Tips button beside Method does; OK runs brush.options only when its name or options changed; unchanged approval preserves the brush and adds no Undo
````

## `ui.bulletsAndNumbering` — Bullets and Numbering…

**UI-only** (needs the open VectorCraft window)

````text
{tab?: "bullets"|"numbers"} open Bullets and Numbering (More Options in the Paragraph panel's Bullets and Numbered List presets) on the paragraphs the Paragraph panel acts on, filled in with the values it shows, on that tab (without it, Numbers when the paragraphs are a numbered list, else Bullets) (dialog `bulletsAndNumbering`: tab (bullets|numbers), list (none|bullet|number: the kind of the preset picked), bullet (dot|dash|circle|square), number (arabic|upperLetters|lowerLetters|upperRoman|lowerRoman|twoDigits|threeDigits), listAlign (left|right), listLevel (1..9; 1 for paragraphs in no list), leftIndent, firstLineIndent (pt), startAt (bool: the Numbers tab's Start at box, on when the paragraphs have the same number of their own, blank when those differ; on sends startNumber, off sends restartNumbering false), startNumber (1..999999999: its number, 1 until one is typed)): the type shows the dialog's values while it is open, OK runs text.setFormat with the values that changed (and the indents it shows when a preset puts the paragraphs in a list), as one undo step, and Cancel puts the type back; a preset picked for paragraphs in no list whose indents are 0 fills in 18 and -18 pt; an error with no type selected or an unknown tab
````

## `ui.charStyleOptions` — Character Style Options

**UI-only** (needs the open VectorCraft window)

````text
{name} open Character Style Options (dialog `charStyleOptions`), [Normal Character Style] included with Style Name disabled; OK runs charStyle.edit with name, to and sparse attrs in one undo step; Cancel restores a live preview
````

## `ui.charStyleOptions.resetPanel` — Reset Panel

**UI-only** (needs the open VectorCraft window)

````text
{} clear the settings of the section shown, Basic Character Formats, Advanced Character Formats, Character Color or OpenType Features, in the open Character Style Options or New Character Style dialog; available only on those sections
````

## `ui.checkScript` — Check Script…

**UI-only** (needs the open VectorCraft window)

````text
{path? | data? | dataBase64?, name?, includes?: true with a path} check a script written for the reference app without running it (script.check; with a path, the files its #include lines name are checked too) and show the report (listed last in ui.inspect's `dialogs`, with key null; fields `lines`, `notes` and `groups`); with a file the reply is script.check's result, and the report's Copy button copies the report as text; without a file pick one (the web opens the browser's file picker; File › Open of a .js, .mjs, .jsx, .jsxinc or .jsxbin file shows the report too)
````

## `ui.checkSpelling` — Check Spelling…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+I`

````text
{} open the Check Spelling dialog to walk through unrecognized words with suggestions, ignore, change and dictionary options
````

## `ui.collectForExport` — Collect for Export

**UI-only** (needs the open VectorCraft window)

````text
{ids?: [id…] (default: the selected objects; a layer id collects the art under it), multiple?: true|false (as assets.add takes it)} Object › Collect for Export and the Layers panel's Collect for Export: collect the art as assets (assets.add) and show the Asset Export panel with them selected, also when they were assets already (then no undo step) → assets.add's {assets: [asset id…], added: n}
````

## `ui.colorBalanceDialog` — Adjust Color Balance…

**UI-only** (needs the open VectorCraft window)

````text
{} open Adjust Colors for the selection (dialog `colorBalance`, fields `mode` gray|rgb|cmyk|global, channels r g b / c m y k / gray / tint (global) −100..100, `convert`, `fill`, `stroke`, `preview`): previews live, OK runs edit.colors.adjustBalance as one undo step
````

## `ui.colorGroupOptions` — Color Group Options…

**UI-only** (needs the open VectorCraft window)

````text
{group?} open Color Group Options for that color group, or without group for the color group selected alone in the Swatches panel (dialog `colorGroupOptions`, field `name`): OK renames the group (engine: swatch.renameGroup); a name that is empty or that another color group or a swatch has keeps the dialog open; when another document is active, or the color group at the group's place in the list no longer has the name and swatches it opened with, OK closes the dialog and renames nothing
````

## `ui.colorGuideLimit` — Limit Color Guide to Library

**UI-only** (needs the open VectorCraft window)

````text
{library: swatch library id or name (see swatch.library.list) | "document" (the document's swatches) | "" or null (no limit)} limit the Color Guide panel's colours to that library: every harmony colour and variation snaps to its nearest colour, as color.harmony {limitTo} answers (ui.inspect: ui.color_guide_limit) → {limitTo, name}
````

## `ui.colorGuideOptions` — Color Guide Options…

**UI-only** (needs the open VectorCraft window)

````text
{} open Color Guide Options (dialog `colorGuideOptions`, fields `steps` 1–20 and `amount` 0–100): OK sets the Color Guide panel's variation grid (read back with `ui.inspect`: ui.color_guide; engine: color.harmony)
````

## `ui.colorPanel` — Color Panel Options

**UI-only** (needs the open VectorCraft window)

````text
{mode?: grayscale|rgb|hsb|cmyk|websafe, options?: bool, recentColors?: bool, rgbPercent?: bool, popup?: bool} pick the Color panel's mode as its panel menu does (the active color converts to the mode's model as one undo step, and a rejected conversion leaves the previous mode selected), Show Options (true) or Hide Options (false), check (true) or uncheck (false) Show Recent Colors, which shows or hides the panel's Recent Colors row (applied colors still join the list while it is hidden; the Swatches panel keeps its row), and show the RGB mode's R, G and B in percent (true) or from 0 to 255 (false), as a double-click right of an RGB field switches them (the color does not change; Web Safe RGB and the hex field stay in 0 to 255); popup true sets and answers the options and recentColors of the pop-ups that show the panel (the Color Mixer of the Fill and Stroke chips and the gradient stop's, which has no Recent Colors row; both start shown) instead of the Color panel's, while mode and rgbPercent are the same for both; all the settings are kept with the preferences; RGB, HSB, Web Safe RGB and hex values use the working RGB space (ui.inspect: ui.color_panel {mode, hideOptions, recentColors, rgbPercent} and ui.color_popup {hideOptions, recentColors}) → {mode (null: none picked yet), options, recentColors, rgbPercent, shown: the mode the panel shows the color in, or tint for a tint of a global or spot swatch}
````

## `ui.colorPicker` — Color Picker…

**UI-only** (needs the open VectorCraft window)

````text
{stroke?: bool (default: the active proxy), artboard?: index (the picker is for that artboard's background color instead), color?: "#rrggbb"|[r,g,b]|{c,m,y,k}|{gray} (default: the proxy's color, or the artboard's color, white when it has none)} open the Color Picker (fields: hex or color, channel, webOnly, swatches); RGB, HSB and hex values use the working RGB space; OK runs paint.setFill / paint.setStroke, or artboard.setProps {index, color} for an artboard; with no `color` given and the color left as it opened, OK keeps the paint with its swatch link, tint and color model. When the proxy shows a gradient, OK changes the active stop (or freeform point), updating only the default when the proxy shows the default for new art. Artboard preview and OK require the opening document to be active
````

## `ui.colorRgbPercent` — Toggle RGB Percent

**UI-only** (needs the open VectorCraft window)

````text
{} switch the Color panel's R, G and B between percent and 0 to 255, as a double-click right of an RGB field does (ui.colorPanel {rgbPercent}); the color does not change, and the choice is kept with the preferences; a parameter is an error and changes nothing → true when they show in percent
````

## `ui.colorWheel` — Color Wheel Options

**UI-only** (needs the open VectorCraft window)

````text
{view?: wheel|box, channel?: hue|saturation|brightness|red|green|blue, sliders?: none|oklch|hsl, gamut?: bool, harmony?: bool, harmonyRule?: complementary|splitComplementary|leftComplement|rightComplement|analogous|analogous2|triad|tetrad|tetrad2|tetrad3|compound|compound2|highContrast|highContrast3|pentagram, opacity?: bool, hexField?: bool, contrast?: bool, contrastFor?: normalText|largeText|graphics, contrastBackground?: a color, or null, vision?: bool, documentColors?: bool} show the Color Wheel panel's wheel or its box, as the panel menu's Wheel View and Box View do, pick the box's channel, as Box Channel does, and show no slider rows under the wheel or the box (none), OKLCH Sliders (oklch) or HSL Sliders (hsl), as the menu items of those names do, and set Show Opacity, Show Contrast, Contrast For, Contrast Background, Show Color Vision Preview and Show Document Colors: the box is a color field with the channel's strip at its right, and the field shows the other two components (hue: saturation across and brightness up; saturation: hue across and brightness up; brightness: hue across and saturation up; red: blue across and green up; green: blue across and red up; blue: red across and green up); OKLCH Sliders edit lightness 0 to 100 %, chroma 0 to 100 % of 0.4 and hue 0 to 360°, CSS Color 4's OKLCH of the display sRGB, and a color outside sRGB keeps L and H and takes the largest chroma that fits at or below the one asked for; HSL Sliders edit hue 0 to 360°, saturation 0 to 100 % and lightness 0 to 100 %, CSS Color 4's HSL of the display sRGB; gamut true grays out the parts of the wheel's square and the box's field whose colors the CMYK space cannot print (the out-of-gamut warning's test, as color.gamutCheck answers it), as Show Out-of-Gamut Colors does, and false shows them again; the shading is approximate: each cell of a 16 by 16 grid over the square or the field is grayed out or not by the color at its center, so a grayed cell can hold printable colors and a clear cell can hold colors that cannot print; harmony shows a marker on the wheel's ring for each other color of harmonyRule (the Color Guide's rule of that id; a rule's label is taken too), as Show Harmony and Harmony Rule do, and a click on a marker applies its color; opacity checks (true) or unchecks (false) Show Opacity, as the panel menu does: a row under the wheel or the box with a slider and a percent field that set the opacity of what the panel edits (the fill item, as paint.setFill {opacity} sets it, the stroke item, as paint.setStroke {opacity} sets it, the selected gradient stop, or the selected freeform point, the first stop or point when none is selected; gray with nothing selected, for an object selected in a symbol instance, and when the fill or stroke item it would set is on type characters or missing); hexField checks (true) or unchecks (false) Show Hex Field, as the panel menu does: a field under the wheel or the box that shows the color's hex digits (two more when the opacity rounds to less than ff) and takes a hex color of 3, 4, 6 or 8 digits or a CSS rgb(), hsl() or oklch() color, read as color.parse reads it, whose alpha sets the opacity Show Opacity edits when there is one to set; contrast shows a row under the wheel or the box with the background's chip, the WCAG 2 contrast ratio cut off at two decimals and the AA and AAA results for contrastFor (AA only for graphics), as color.contrast answers them, and contrastBackground pins the background the row measures against (Contrast Background › Current Color; null: the color drawn behind the selection, Behind Selection); vision shows Show Color Vision Preview's row under the wheel or the box, four chips with the current color as simulated for protanopia, deuteranopia and tritanopia (the simulations of view.proofSetup's protanopia, deuteranopia and tritanopia targets) and for achromatopsia (the gray with the color's CIE L*), each named with its hex value in its tooltip and to screen readers, and taking the keyboard focus; a click or a key on a chip does not apply its color; documentColors shows or hides the row the panel menu's Show Document Colors adds under the wheel or the box: the colors color.used {} lists, headed Selection Colors when something is selected and Document Colors otherwise, most used first and as many as fit in one row (a chip's tooltip gives its hex value and how many times the art uses it; a click applies it to the active proxy or to the selected gradient stop, keeping its color model and its link to a global swatch, or to the selected freeform point, which takes the color alone, and Alt+click applies it to the other proxy; the row reads the colors again when the document or the selection changes, not during a drag, and in art with more than 5,000 color uses at most once every half second after an edit); keys left out keep their values ({} reads them), and so do keys given as null, except contrastBackground, which null sets to Behind Selection; params that are not an object, another key or a value off the list are an error and change nothing, oklch is an error while the active document's RGB space (its assigned profile, else the working RGB space) is not sRGB, the settings are kept with the preferences, and the command does not open the panel (window.panel {panel: "colorWheel"} does) (ui.inspect: ui.color_wheel) → {view, channel, sliders, gamut, harmony, harmonyRule, opacity, hexField, contrast, contrastFor, contrastBackground, vision, documentColors}
````

## `ui.conceptVector` — Concept to Vector…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Concept to Vector panel for the selected image or unexpanded Image Trace object; an error when the selection is not one such object, unlocked and shown (engine: conceptVector.generate / conceptVector.insert)
````

## `ui.conceptVector.cancel` — Cancel Concept to Vector

**UI-only** (needs the open VectorCraft window)

````text
{} stop the styles the Concept to Vector panel is making off the UI thread (the panel's Cancel; on the web, before the next part): nothing is kept or shown → {canceled: 0 or 1}
````

## `ui.conceptVector.generate` — Generate Concept to Vector Styles

**UI-only** (needs the open VectorCraft window)

````text
{} make the styles ticked in the Concept to Vector panel of the selected image or unexpanded Image Trace object, with the panel's Detail (the panel's Generate; engine: conceptVector.generate), and show them in the panel; off the UI thread in the app unless VECTORCRAFT_SYNC_OPEN is set, one part a frame on the web; a run going is canceled first, and the new one starts once its thread has ended → {running: true} while they are made, else {running: false, job}
````

## `ui.copyScriptConsole` — Copy Script Console

**UI-only** (needs the open VectorCraft window)

````text
{first?, last?: numbers of lines the Script Console holds, both or neither} copy those lines of the Script Console to the clipboard as the panel shows them, each with its run's number and script name; without them every line, after a line counting the lines it dropped and cut when it dropped or cut any, which n does not count (Script Console panel: Copy Selected, Copy All; script.console gives the lines) → {lines: n}
````

## `ui.corners` — Corners…

**UI-only** (needs the open VectorCraft window)

````text
{id?, corners?: [i…], recoverRoundedCorners?: bool (recover recognizable circular corners on expanded paths)} open Corners for path `id` (default: the selected one) and its corners (anchor indices of the path with its corners uncut, as object.setLiveShape takes them: a rectangle's 0 top-left, 1 top-right, 2 bottom-right, 3 bottom-left; default: the Direct-Selected corners, else every corner) (dialog `corners`: kind (round|invertedRound|chamfer), radii (relative|absolute), radius (pt, or with relative radii a percentage of each corner's own maximum); double-clicking a corner widget with Direct Selection opens it too): OK runs object.setLiveShape, as one command.batch undo step when relative radii give the corners different lengths
````

## `ui.cropImage` — Crop Image

**UI-only** (needs the open VectorCraft window)

````text
{} show a crop box on the selected image (tool `cropImage`): it starts on the part over the image's artboard; drag its handles or inside it, then Enter or the Control bar's Apply crops the image to it (object.cropImage {rect, ppi?}: ppi when a resolution that changes the image's pixels is set, and for a turned or skewed image its own when none is and it can be cropped to it), Escape or Cancel leaves it as it is, both back to the Selection tool. tool.setOption {key: "rect", value: [x, y, width, height]} sets the box; {key: "ppi", value: 1 to 2400 and at most the selected image's own resolution (300 for a linked image), or null for the image's own} the cropped image's resolution; {key: "reference", value: 0 to 8, left to right and top to bottom; 4, the center, by default} the point the Control bar's X and Y name and its W and H resize about; {key: "linked", value: true or false (default false)} whether W and H keep the box's proportions. → {tool}; a tool that cannot be chosen returns the error
````

## `ui.cutDialog` — Cut…

**UI-only** (needs the open VectorCraft window)

````text
{} open Cut for the selected paths (dialog `cut`), over the settings of its last Export Cut File, Dry Run or Send. Fields: machine (a cut.machines id), language, tool, toolCondition?, toolSpeed?, toolForce?, toolAcceleration?, bladeOffset?, toolDepth? (each shown only where the machine's language sets it, toolDepth only for a tool whose depth the machine sets; left out, the tool condition, speed, force and acceleration are set on the machine's panel, the machine keeps its own blade depth, and a Silhouette job with a blade, not a pen, writes a blade offset of 0.9 mm), passes, overcut, origin (corner|center), positionX and positionY (mm from the media's top-left corner), scale (%), rotation (degrees), mirrorHorizontal, mirrorVertical, copies, columns? (left out: one row), spacing (mm), mediaWidth? and mediaLength? (left out: the machine's); on the desktop, connection (usb|serial|network|file; usb, the default, on Linux, Windows, macOS and FreeBSD only, and serial the default elsewhere), usbDevice (first: the one connected USB cutter with the machine's USB ids. Send fails when no cutter is connected by USB. If cutters are connected, Send fails and asks for the cutter to be chosen when the machine list gives the machine no USB ids or when none or several of the connected cutters have the machine's ids; or a USB cutter listed when the dialog opened), serialPort and baud (9600), address (host or host:port; port 9100 when left out) and devicePath. Choosing a machine loads its tool settings from the last time it was used. The dialog draws the toolpaths on the media from cut.preview each time a field, the selection or the document changes, with the path count, lengths, time at 100 mm/s, warnings and the reason a setting is refused. OK (Export Cut File) asks where to save and runs cut.export; Dry Run (ui.cutDryRun) shows the program as text, its first 500 lines and then how many more lines it has; Send (desktop only, experimental, a button and not a command) sends the program cut.export would write to the connection in the background, with its progress and Cancel Send; only the person at the keyboard starts a send, and OK is refused while one runs. Each of OK, Dry Run and Send remembers the settings, and stores the tool settings under the machine's id
````

## `ui.cutDryRun` — Dry Run

**UI-only** (needs the open VectorCraft window)

````text
{} the open Cut dialog's Dry Run: runs cut.dryRun with its fields, shows the program's lines in the dialog and remembers the settings as OK does; nothing is written or sent → cut.dryRun's reply; an error when Cut is not open or a setting is refused
````

## `ui.dialogReset` — Reset

**UI-only** (needs the open VectorCraft window)

````text
{} the top dialog's Reset, which its Cancel button reads while Alt (Option on macOS) is held (Flare Tool Options, Save PDF): its fields go back to their defaults (Save PDF: the chosen preset's settings, with the path and artboards kept) and the dialog stays open, so OK applies them → the dialog; an error when no dialog is open, the top one has no Reset, or Save PDF's chosen preset was deleted (the fields stay as they are)
````

## `ui.dxfOptionsDialog` — DXF Options Dialog

**UI-only** (needs the open VectorCraft window)

````text
{path?, format?: dxf (default)|dwg, useArtboards?, range?, …document.exportDxf options} open DXF Options, or DWG Options for format: dwg (dialog `dxfOptions`: fields = these options over the ones used last, a dxfPreset's options under them; the dxfPreset field shows cnc while every field it sets matches, else custom; DWG offers the versions from 2000, and a version used last that DWG isn't written as starts on 2018); OK checks them, remembers them and writes path (else asks). Export As… → DXF or DWG opens it too
````

## `ui.editGeneratedArt` — Edit Generated Art…

**UI-only** (needs the open VectorCraft window)

````text
{id?: a generated art object (default: the one selected)} Object › Plug-ins › Edit Generated Art…: open dialog `pluginGenerate` with the parameters the object was drawn with; OK runs plugin.editGenerated, which draws its art again as one undo step (none when nothing changed). An object whose generator isn't installed, or whose saved plug-in id, parameters, transforms or scales are damaged, is an error naming it, and its art stays as it is
````

## `ui.effectGalleryDialog` — Effect Gallery Dialog

**UI-only** (needs the open VectorCraft window)

````text
{} open Effect Gallery (dialog `effectGallery`: browse raster filters, build a stack, OK applies it as separate effects in one undo step). Effect → Effect Gallery… opens it too
````

## `ui.epsOptionsDialog` — EPS Options Dialog

**UI-only** (needs the open VectorCraft window)

````text
{path?, useArtboards?, range?, …document.exportEps options} open EPS Options (dialog `epsOptions`: fields = these options over the ones used last; Custom… sets `flattener`, which a flattenerPreset given without it drops); OK checks them, remembers them and writes path (else asks). Export As… → EPS opens it too
````

## `ui.expandDialog` — Expand…

**UI-only** (needs the open VectorCraft window)

````text
{immediate?: bool (false)} open Expand for the selection (dialog `expand`, fields object, fill, stroke (all on; one the selection has nothing for is disabled, see object.expand.info), gradient: objects|mesh, steps 1..1000 (255), or the choices OK last expanded with since the app started): OK runs object.expand with them as one undo step and keeps them until the app quits; immediate: true (the menu item chosen with Alt/Option) runs object.expand at once with those choices (the defaults before any OK), and opens the dialog instead when none of them has something to expand in the selection; dimmed, and an error, while the selection has an appearance effect.expandAppearance expands (object.expand.info's appearance)
````

## `ui.failedPlugins` — Plug-ins That Didn't Load…

**UI-only** (needs the open VectorCraft window)

````text
{} Object › Plug-ins › Plug-ins That Didn't Load…: list the plug-in files that didn't load in this session, each by its file name with why (plugin.list's failed), at most 50 and a count of the others (dialog `pluginsFailed`); Retry All loads them again (plugin.retry) and the status bar says how many loaded, Close changes nothing → {pending: "pluginsFailed", failed: n}. Disabled, and an error, while no plug-in failed to load
````

## `ui.fileInfoDialog` — File Info Dialog

**UI-only** (needs the open VectorCraft window)

````text
{} open File Info (dialog `fileInfo`: the file.info fields, plus __keyword, keywords typed but not added yet); OK runs file.info. The File Info… menu item opens it too
````

## `ui.findAndReplace` — Find and Replace…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Find and Replace dialog (Edit › Find and Replace…; listed last in ui.inspect's `dialogs`, with key null; fields and buttons as ui.paramDialog with edit.findReplace)
````

## `ui.findFontsInFolder` — Find Fonts in Folder…

**UI-only** (needs the open VectorCraft window)

````text
{folder?} Type › Find Font's Find in Folder…: asks for a folder (or takes folder), then opens Missing Fonts looking there for the files of the fonts the active document misses (text.findFontFiles). Disabled where there is no folder picker (the web)
````

## `ui.findLinksInFolder` — Find Linked Files in Folder…

**UI-only** (needs the open VectorCraft window)

````text
{folder?, ids?: [image or placed document ids]} the Links panel's Find in Folder…: asks for a folder (or takes folder), then opens Find Linked Files (dialog `findLinks`) looking in it and its subfolders for the files of linked objects `ids` (default: the selected linked images and placed documents, else every missing file; links.findFiles). An error when there is nothing to look for. Disabled where there is no folder picker (the web)
````

## `ui.flattenTransparencyDialog` — Flatten Transparency…

**UI-only** (needs the open VectorCraft window)

````text
{} open Flatten Transparency for the selection (dialog `flattenTransparency`, fields `preset` (a preset name: setting it loads its options), balance 0..100, lineArtPpi, gradientPpi 1..2400, textToOutlines, strokesToOutlines, clipComplexRegions, antiAlias, preserveAlpha, preserveOverprints, `preview` (off at first)): OK runs object.flattenTransparency with those options as one undo step
````

## `ui.flattenerPresetsDialog` — Transparency Flattener Presets…

**UI-only** (needs the open VectorCraft window)

````text
{selected?: preset name} open the presets manager (dialog `flattenerPresets`, fields `selected`, then the selected preset's `name` and option keys: setting them on a saved preset saves it, a new `name` renames it; built-in presets don't change). New, Delete, Import… and Export… run flattener.presets.save / delete / import / export
````

## `ui.flattenerPreview` — Flattener Preview

**UI-only** (needs the open VectorCraft window)

````text
{highlight?: none|rasterizedRegions|transparentObjects|allAffected|expandedPatterns|outlinedStrokes|outlinedText|allRasterized, overprints?: preserve|simulate|discard, preset?: name (loads its options), options?: {option keys, over the preset's}, showOptions?} set the Flattener Preview panel (ui.inspect: ui.flattener_preview), show it and refresh its snapshot → what flattener.preview answers for it
````

## `ui.foldPreview` — Fold Preview

**UI-only** (needs the open VectorCraft window)

````text
{amount?: 0..1 (how far the blank is folded), view?: front|back|left|right|top|bottom|threeQuarter, rotateX?: deg -180..180 (the top toward the viewer), rotateY?: deg -180..180 (the right side toward the viewer), zoom?: 0.1..8 (1 fits the folded blank), perspective?: deg 0..160 (field of view; 0 for none), inside?: #rrggbb, the name of a swatch with a plain color, or empty for white (the board's inside), showFoldLines?: bool, base?: [x, y] (the panel under this point stays in place; an error when it is in no panel) or null (the largest panel)} set the Fold Preview window (ui.inspect: ui.fold_preview), which folds the blank that the document's shown fold lines make (addon.packaging.fold) with the document's art printed on the outside, show it and draw it again; view and zoom also center the view. A value of the wrong kind or out of range is an error and sets nothing → the window's settings and frame: the last frame's {width, height (pixels), foldMs, drawMs} or null
````

## `ui.graphicStyleOptions` — Graphic Style Options…

**UI-only** (needs the open VectorCraft window)

````text
{name?} open Graphic Style Options (dialog `graphicStyleOptions`, field `name`): for style `name` OK renames it (graphicStyle.rename); without, OK makes a new style of that name from the selection (graphicStyle.new)
````

## `ui.hpglOptionsDialog` — HP-GL Options Dialog

**UI-only** (needs the open VectorCraft window)

````text
{path?, useArtboards?, range?, hpglVersion?, curveTolerance?, origin?, pens?, sortPaths?, insideFirst?} open HP-GL Options (dialog `hpglOptions`: fields = these document.export options over the ones used last; pens null is One Pen per Color); OK checks them, remembers them and writes path (else asks); OK after another document has become active closes the dialog and writes nothing. Export As… → HP-GL opens it too
````

## `ui.hyphenation` — Hyphenation…

**UI-only** (needs the open VectorCraft window)

````text
{} open Hyphenation (the Paragraph panel menu's Hyphenation…) on the paragraphs the Paragraph panel acts on, filled in with the values it shows (dialog `hyphenation`: hyphenate, wordsLongerThan 1..25, afterFirst 1..15, beforeLast 1..15, hyphenLimit 0..25 (0: no limit), hyphenationZone (pt), hyphenateCapitalized; the fields after hyphenate take input only while it is true, and hyphenationZone, which only a single-line composer uses, never while every paragraph uses another composer): OK runs text.setFormat with the values that changed, as one undo step; an error with no type selected
````

## `ui.importSvgFilter` — Import SVG Filter…

**UI-only** (needs the open VectorCraft window)

````text
{} pick an SVG file and add its filters to the active document's SVG filters (svgFilter.import) → svgFilter.import's result
````

## `ui.indexedColorDialog` — Convert to Indexed Color…

**UI-only** (needs the open VectorCraft window)

````text
{} open Convert to Indexed Color for the selection (dialog `indexedColor`, fields `reduction`, `colors` 2..256, `dither`, `ditherAmount` 0..100, `preview`): previews live, OK runs edit.colors.toIndexed as one undo step
````

## `ui.installPlugin` — Install Plug-in…

**UI-only** (needs the open VectorCraft window)

````text
{path?: a .wasm file | dataBase64?: the module, name?: the file name shown as its source (with dataBase64), replace?: bool (true: the user agreed it takes the place of the plug-in with its id, as plugin.install), hash?: the module's SHA-256 (as plugin.install)} install a WebAssembly plug-in (plugin.install); without a path pick one (the web opens the browser's file picker; File › Open of a .wasm installs it too). A plug-in that lists permissions the user hasn't granted it asks the user first, showing its name, id, version, file SHA-256 and what each permission lets it do, so does a filter that asks for a heavy budget, showing its id and file SHA-256, and so does one without replace that would take the place of another module with its id and get its settings and cache (needsReplace in plugin.inspect), showing its id and file SHA-256: OK installs it if the file still has the SHA-256 shown, Cancel installs nothing. Only a person can press OK: ui.dialog.confirm, answer_dialog and synthetic input are refused. When automation asked (a control or MCP request, synthetic input, or a file dialog one of them opened, even when the person picked the file), replace: true doesn't skip the question about replacing, and nothing in the dialog installs it, the person's OK included: the person chooses Object › Plug-ins › Install Plug-in… to install it → plugin.install's result | {pending: "pluginInstall"} while it asks | {pending: "pluginInstall", approval: "personMustStartInstall"} while it asks what automation asked | null on the web without path or dataBase64, once the browser's file picker opens (the picked file is handled as above) | {pending: true} on the web while a Web Worker checks module bytes no worker has checked yet, after which the install goes on as above in the app
````

## `ui.javascriptFilesDialog` — Link JavaScript Files…

**UI-only** (needs the open VectorCraft window)

````text
{} open JavaScript Files for the active document (dialog `javascriptFiles`, fields `file`: a path or URL and `selected`: a linked file; the SVG Interactivity panel's Link JavaScript Files button): its list shows svgInteractivity.info's files, Add runs svgInteractivity.addFile with file and Remove runs svgInteractivity.removeFile with selected
````

## `ui.justification` — Justification…

**UI-only** (needs the open VectorCraft window)

````text
{} open Justification (the Paragraph panel menu's Justification…) on the paragraphs the Paragraph panel acts on, filled in with the values it shows, with Preview (dialog `justification`: wordMin, wordDesired, wordMax 0..1000, letterMin, letterDesired, letterMax -100..500, glyphMin, glyphDesired, glyphMax 50..200 (percent), autoLeading 0..500 (percent), singleWord (fullJustify|alignLeft|alignCenter|alignRight), preview): OK runs text.setFormat with the values that changed, as one undo step, and is disabled while a row's Minimum exceeds its Desired or Desired its Maximum; an error with no type selected
````

## `ui.layerDelete` — Delete Selection

**UI-only** (needs the open VectorCraft window)

````text
{ids?|id?, doc?, confirmed?: bool} Delete Selection as the Layers panel runs it (its trash button, rows dropped on the trash, its menu, Delete and Backspace), on the rows layer.delete takes (default: the highlighted rows, else the current layer; in isolation mode, with no row highlighted, a current layer outside the isolated art is an error and nothing is deleted). When a layer or sublayer among them holds art (an object other than a guide; hidden, locked and nested objects count) it asks first: dialog `confirm` with `message`; OK deletes those rows by id with layer.delete (one undo step), Cancel keeps them. OK runs ui.layerDelete again with the rows, `doc` (the document's uid) and `confirmed: true`: with another document active then, nothing is deleted. In isolation mode a row outside the isolated art is an error and nothing is deleted. Other rows (an empty layer, groups and objects alone) and rows layer.delete refuses go to layer.delete at once → layer.delete's {deleted}, or null while the question is open
````

## `ui.layerOptions` — Options for Selection…

**UI-only** (needs the open VectorCraft window)

````text
{ids?|id?} open Layer Options for Layers panel rows (default: the highlighted rows, else the current layer), filled in from the first: dialog `ui.layerOptions`, fields name, color (a preset name such as "Light Blue" or #rrggbb), template, locked, visible, printable, preview, dimImages (bool), dimPercent (0–100); an object's row has name, visible and locked. Unchanged OK adds no undo step; edits run layer.setProps in one undo step. Existing names are preserved unless Name is edited or explicitly set; for several rows it sends only the fields set in the dialog
````

## `ui.layersExpand` — Expand Layers Panel Rows

**UI-only** (needs the open VectorCraft window)

````text
{ids?: [id…] (default: every row that holds others), open?: bool (default true)} open or close rows of the Layers panel, as clicking their triangles does → {count}
````

## `ui.layersFilter` — Filter Layers Panel Rows

**UI-only** (needs the open VectorCraft window)

````text
{objects?: [paths|shapes|text|images|effects|groups|linkedFiles|guides], layers?: [locked|hidden]} set the Layers panel's Filter (By Object, By Layer): a row stays when it is of a kind in `objects` and in a state in `layers` (its own lock or eye; an empty list takes every row), or when a row inside it stays; Search All narrows the rows further. A key left out keeps its list. The filter lasts the session and does not change the document, its open rows or the selection → {objects, layers}
````

## `ui.layersPanelOptions` — Panel Options…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Layers panel's Panel Options: dialog `ui.layersPanelOptions`, fields layersOnly, locateSelected (Locate Selected Objects, off by default: when the last selected object changes outside the panel, on the canvas or by a command, the panel opens the layers and groups around it and scrolls to its row, as after layer.locate, without highlighting the row; when Show Layers Only, a search or the filter leaves the object without a row, the panel opens no rows for it and scrolls as with the option off; a change made during a drag is located when the drag ends), rowSize (small|medium|large|other), otherSize (12 to 100 pt, at least the theme's label height), thumbLayers, thumbGroups, thumbObjects; OK applies them (kept with the UI state)
````

## `ui.libraryPanel` — Library Panel Options

**UI-only** (needs the open VectorCraft window)

````text
{panel: a library panel's id (`library:swatches:pastels`, as window.swatchLibrary answers), library?: id or name of another library of its kind to show in the panel (Previous / Next Library; one open in a panel of its own is brought forward instead), view?: smallThumb|mediumThumb|largeThumb|smallList|largeList, showFind?: bool, persistent?: bool (reopen the panel when the app starts)} set an open library panel, or a closed persistent one's view, Show Find Field and Persistent; kept with the preferences (ui.inspect: ui.library_panels) → {panel, kind, library, view, showFind, persistent, open}
````

## `ui.libraryPanel.locate` — Locate Library…

**UI-only** (needs the open VectorCraft window)

````text
{panel: an open library panel's id, path?} (default: pick a file) Locate Library… of a persistent library panel whose library's file is missing: load the library from the file, as Other Library… does, and show it in the panel, which keeps its view, Show Find Field and Persistent. When the file's library has a panel open already, the panel closes and that one is brought forward, made persistent when the closed one was → what ui.libraryPanel answers
````

## `ui.livePaintGapOptions` — Gap Options…

**UI-only** (needs the open VectorCraft window)

````text
{} open Gap Options (Object › Live Paint › Gap Options…; dialog `livePaintGapOptions`: detect, size small|medium|large|custom, custom (pt), color (#rrggbb or a layer color's name), closeGaps, preview) on the selected Live Paint groups, filled in from the first; with preview on, the options apply live and the gaps found draw on the canvas in the preview color: OK runs livePaint.gapOptions as one undo step; a color with an alpha part (#rrggbbaa or #rgba) is an error and OK changes nothing, and with preview on a #rrggbbaa color is not previewed: the groups keep their own color and the gaps draw in black; a preview that fails shows its error in the status bar, puts the groups back as they were and stops drawing the dialog's preview of the gaps (View › Show Live Paint Gaps still draws the restored groups' own gaps)
````

## `ui.loadAllStyles` — Load All Styles…

**UI-only** (needs the open VectorCraft window)

````text
{path?} (default: pick a document in an open dialog; cancelling it loads nothing) add that document's character and paragraph styles to the active one (engine: textStyle.loadAll), Load All Styles… in either panel's menu
````

## `ui.loadCharStyles` — Load Character Styles…

**UI-only** (needs the open VectorCraft window)

````text
{path?} (default: pick a document in an open dialog; cancelling it loads nothing) add that document's character styles to the active one (engine: charStyle.load), the Character Styles panel menu's Load Character Styles…
````

## `ui.loadParaStyles` — Load Paragraph Styles…

**UI-only** (needs the open VectorCraft window)

````text
{path?} (default: pick a document in an open dialog; cancelling it loads nothing) add that document's paragraph styles to the active one (engine: paraStyle.load), the Paragraph Styles panel menu's Load Paragraph Styles…
````

## `ui.menuDialog` — Menu Dialog

**UI-only** (needs the open VectorCraft window)

````text
{command: object.move|object.rotate|object.scale|object.reflect|object.shear|object.transformEach|path.average|path.averageJoin|object.path.offsetPath|object.path.simplify|object.path.smooth|object.path.splitIntoGrid|object.vectorHalftone|object.stepAndRepeat|artboard.rearrange|artboard.rename|object.envelope.makeWithWarp|object.envelope.resetWithWarp|object.envelope.makeWithMesh|object.envelope.resetWithMesh|object.envelope.options|addon.arrange.grid|addon.arrange.offset|addon.arrange.replace|addon.arrange.size|addon.arrange.match|addon.arrange.groupRows|addon.packaging.setFoldAngle|addon.pathtools.cornerSet|addon.pathtools.divideDashes|addon.pathtools.bridge|addon.pathtools.commonTangents|addon.pathtools.tangentCircle|addon.type.textTweaker|addon.type.fontSheet|addon.type.numbers|addon.color.swatchLegend|addon.color.screenMarks|addon.arrange.randomizeOpacity|addon.arrange.sort|addon.arrange.artboardGuides|addon.arrange.markBounds|addon.color.applyNearestSwatch|addon.color.randomFill|addon.select.byArtboards|addon.select.editPointsOnly|addon.cleanup.releaseAll|addon.document.floodFillArtboards|type.smartPunctuation|variable.define|variable.rename|variable.bind|dataset.new|dataset.set|dataset.rename|dataset.select} open the dialog that command's menu item opens (its `key` in ui.inspect is the command id, except `transformEach` for object.transformEach, `envelopeWarp` for object.envelope.makeWithWarp and object.envelope.resetWithWarp, `envelopeMesh` for object.envelope.makeWithMesh and object.envelope.resetWithMesh, `variables` for variable.define and variable.rename and variable.bind and dataset.new and dataset.set and dataset.rename and dataset.select, `envelopeOptions` for object.envelope.options, `addon.pathtools.commonTangents` for addon.pathtools.bridge, `smoothSlider` for object.path.smooth, and `simplifySlider` for object.path.simplify; the dialogs of addon.color.applyNearestSwatch and addon.select.byArtboards have no `key`; smoothSlider and simplifySlider are the sliders over the canvas, with field `level`, and object.path.simplify opens its dialog `object.path.simplify` instead once OK in that dialog keeps the settings (`retain`); addon.arrange.artboardGuides fails when the document has no artboards; Set Fold Angle's `angle` is the selected fold lines' angle, and it is refused while the selection has no fold line it can change; addon.document.floodFillArtboards is refused, with the command's reason, while that command is disabled (for example with no document open); Scale and Transform Each have `corners` and `strokes`, from the preferences, which OK updates; Transform Each opens on the values it was last confirmed with (not `copy`), and its Copy button confirms with `copy: true`; the envelope dialogs start from the selected envelope, Make opens as Reset (`reset: true`) while one is selected; variable.rename opens only while the document has a variable, and dataset.set and dataset.rename only while it has a data set, and otherwise the status bar says why; ui.dialog.set, ui.dialog.confirm and ui.dialog.cancel take the dialog's `id` from ui.inspect, or `top`, not its `key`)
````

## `ui.mergeGraphicStyles` — Merge Graphic Styles…

**UI-only** (needs the open VectorCraft window)

````text
{names: [two or more styles]} open Graphic Style Options (dialog `graphicStyleOptions`, field `name`) to name the style OK merges from them (graphicStyle.merge)
````

## `ui.missingFontsDialog` — Missing Fonts Dialog

**UI-only** (needs the open VectorCraft window)

````text
{folder?} open Missing Fonts (dialog `missingFonts`) for the fonts the active document uses that aren't available (text.missingFonts); with folder, it looks for their files there at once (text.findFontFiles). An error when no font is missing. Opening a document whose fonts are missing shows it after the missing linked file questions (dialog `missingLinks`). Disabled on the web
````

## `ui.navigatorPanelOptions` — Panel Options…

**UI-only** (needs the open VectorCraft window)

````text
{color?: #rrggbb or a preset name (Light Red, the default, then the layer colors such as "Light Blue"), solidDashes?: bool (Draw Dashed Lines as Solid Lines, off by default: the Navigator's thumbnail draws dashed strokes without their dashes; the canvas, printing and exports keep them), viewArtboardContentsOnly?: bool (View Artboard Contents Only in the panel menu, on by default and for UI state saved without it: the thumbnail fits the artboards and draws only the art inside them, cut at each artboard's edges; off, it also shows the art on the pasteboard)} set the Navigator panel's options, the color its view box is drawn in, solid dashes and artboard contents only (kept with the UI state) → {color, solidDashes, viewArtboardContentsOnly}; with none, open its Panel Options (dialog `ui.navigatorPanelOptions`, fields color, solidDashes; OK sets them); an error for a value that is not a color or not true or false, which changes nothing
````

## `ui.newArtboard` — New Artboard Options…

**UI-only** (needs the open VectorCraft window)

````text
{} open Artboard Options for a new artboard, filled in as artboard.new {} would make it (Artboard N, the last artboard's size, 20 pt to its right): dialog `artboardOptions` with new: true, fields name, x, y, width, height, showCenterMark, showCrossHairs; OK runs artboard.new with the fields and makes the new artboard the active one; Cancel adds nothing
````

## `ui.newBrush` — New Brush…

**UI-only** (needs the open VectorCraft window)

````text
{ids?} (default: the selected art) open New Brush, what the Brushes panel's New Brush button and art dropped on the panel open (dialog `newBrush`, field `type`: calligraphic|scatter|art|bristle|pattern, Art when there is art, else Calligraphic; scatter, art and pattern need art, else OK gives the error `nothing selected`); OK opens that type's Brush Options for the new brush (dialog `brushOptions` with the fields of ui.brushOptions and `__create`; name: New <Type> Brush, numbered when taken; the `ids` given in `__ids`), whose OK runs brush.new {type, name, params, ids?} (a name another brush has gets a number) and whose Cancel adds no brush
````

## `ui.newCharStyle` — New Character Style…

**UI-only** (needs the open VectorCraft window)

````text
{} open New Character Style (dialog `newTextStyle`, field `name`, filled in with the name charStyle.new {} would give the style), what Alt-clicking the Character Styles panel's New button opens; OK runs charStyle.new with the name and the Type tool's selected characters (else the selected type) as they were when the dialog opened; Cancel adds no style
````

## `ui.newColorGroup` — New Color Group…

**UI-only** (needs the open VectorCraft window)

````text
{swatches?: [names]} open New Color Group, from those swatches or the selected artwork (dialog `newColorGroup`, engine: swatch.newGroup)
````

## `ui.newLayer` — New Layer Options…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+L`

````text
{sublayer?: bool} open Layer Options for a new layer (or a sublayer of the current layer), named and coloured as it would be: dialog `ui.layerOptions` with mode new|newSublayer; OK runs layer.new or layer.newSublayer with the fields. In isolation mode, a layer that would be outside the isolated art is an error and nothing opens; OK checks again, and with isolation mode started since, it returns the same error and makes no layer
````

## `ui.newParaStyle` — New Paragraph Style…

**UI-only** (needs the open VectorCraft window)

````text
{} open New Paragraph Style (dialog `newTextStyle`, field `name`, filled in with the name paraStyle.new {} would give the style), what Alt-clicking the Paragraph Styles panel's New button opens; the dialog also has the sections of Paragraph Style Options, filled in from the paragraph of the Type tool's selection (else the selected type) as it was when the dialog opened; OK runs paraStyle.new with the name and those attrs; Cancel adds no style
````

## `ui.newSwatch` — New Swatch…

**UI-only** (needs the open VectorCraft window)

````text
{spot?, global?, group?: colour group name} open New Swatch for the active fill or stroke (dialog `newSwatch`, engine: swatch.new); a color opens as a spot color with `spot`, and as a global process color with `global` alone
````

## `ui.packageDialog` — Package…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+Shift+P`

````text
{} open Package for the saved document (dialog `package`: folder, name, copyLinks, linksFolder, relink, copyFonts, report; a document never saved asks to Save As first); OK saves unsaved changes, runs file.package (the web downloads the zip) and offers file.showPackage
````

## `ui.panelView` — Set Panel View

**UI-only** (needs the open VectorCraft window)

````text
{panel: swatches|graphicStyles|symbols, view?, popup?: bool (default false)} set a panel's view, as the view items of its panel menu do: for swatches smallThumb|mediumThumb (the default)|largeThumb|smallList|largeList, for graphicStyles and symbols thumbnail (the default)|smallList|largeList; without `view`, answer the current one. With `popup` true, it is the view of the Swatches pop-up of the Fill and Stroke chips or of the Graphic Styles pop-up of the Control bar's Style link, which they keep apart from the panel's; symbols has no pop-up. The view lasts the session and does not change the document; an unknown panel or view, or `popup` with symbols, is an error and changes nothing → {panel, view}
````

## `ui.paraStyleOptions` — Paragraph Style Options

**UI-only** (needs the open VectorCraft window)

````text
{name} open Paragraph Style Options (dialog `paraStyleOptions`, sections General, Basic Paragraph Formats, Composition, Hyphenation and Justification), [Normal Paragraph Style] included with Style Name disabled; OK runs paraStyle.edit with name, to and sparse attrs in one undo step; Cancel restores a live preview
````

## `ui.paraStyleOptions.resetPanel` — Reset Panel

**UI-only** (needs the open VectorCraft window)

````text
{} clear the settings of the section shown, Basic Paragraph Formats, Composition, Hyphenation or Justification, in the open Paragraph Style Options or New Paragraph Style dialog; available only on those sections
````

## `ui.paramDialog` — Command Dialog

**UI-only** (needs the open VectorCraft window)

````text
{command, label?, params?} open a parameter dialog for any command. A missing, empty, non-string or unknown command, a label that is neither a string nor null, or params that are neither an object nor null is an error, and no dialog opens. A null label or params is treated as omitted. A plug-in command that is not installed yet waits for the plug-ins still loading. With an active document, a plug-in command with parameters opens its own dialog (key plugin) when given no params or only ids. The dialog shows the manifest's fields at their defaults and the command's label. Without an active document, the request opens the generic parameter dialog for that plug-in command. Preview is available only for light commands that do not run in workers. Control confirmation waits for the plug-in command to finish and leaves the dialog open on an execution error. For commands other than edit.findReplace, params.__doc may be an unsigned document uid: the dialog previews and confirms only while that document is active, and OK after a document switch closes it without running the command. An invalid __doc is an error; omitting it keeps the existing behavior. For edit.findReplace it opens Find and Replace (listed last in ui.inspect's `dialogs`, with key null), which stays open: fields find, replace, matchCase, wholeWord, backwards, hiddenLayers, lockedLayers, and action (it also lists tab, more, goToKind, goToTarget and the read-only message), which ui.dialog.confirm runs: find (the next match, edit.findNext, shown in the dialog with its place among the matches), replace (the match found, edit.replaceMatch), replaceFind (both), replaceAll (edit.findReplace) or done (close). An action whose button the open tab does not show is refused: find runs on the Find and Replace tabs, replace, replaceFind and replaceAll on the Replace tab, done on every tab. After each one action is find again. Replace and Replace & Find change a match that find reached with the find text and options as they are now, and find one otherwise. The dialog opens on the last search, with the fields params gives in its place (a null field gives none; a field of the wrong type is an error, and ui.dialog.confirm then runs no action), and Edit › Find Next goes on from it in the same document while the dialog is closed
````

## `ui.pdfPresetDialog` — PDF Preset

**UI-only** (needs the open VectorCraft window)

````text
{name?: a saved preset to edit | preset?: the preset a new one starts from (default VectorCraft Default)} open the preset editor (dialog `pdf-export`: the Save PDF dialog's option fields plus `name` and `description`); OK runs pdf.preset.save and returns to PDF Presets
````

## `ui.pdfPresetsDialog` — PDF Presets…

**UI-only** (needs the open VectorCraft window)

````text
{selected?: preset name} open Edit → PDF Presets (dialog `pdfPresets`, field `selected`): the built-in presets (read-only) and the saved ones, with the selected one's description and settings. New… and Edit… open the preset editor (ui.pdfPresetDialog); Delete, Import… and Export… run pdf.preset.delete / import / export
````

## `ui.pdfSummary.save` — Save Summary…

**UI-only** (needs the open VectorCraft window)

````text
{path} write the Summary of the open Save PDF dialog (or PDF preset editor) to path as UTF-8 text without a byte order mark, with LF line endings, line for line as the Summary section shows it: Options and each option that differs from the preset (or the line saying none does), a blank line, then Warnings and each warning (or None.). The command reuses the last finished check when the fields, document, saved PDF and flattener presets, loaded color profiles, available fonts and file access (automation read roots) have not changed since. The command waits for a matching check still running in the background and runs its own check if there is no match. It checks again when fonts or color profiles arrive during the check, up to four checks in all, and then fails. Activating another drawing cancels the check. The dialog waits for the canceled check to end before starting another. A check canceled while it is writing pages, by this command, a changed option or a closed dialog, ends before the next one starts, so two checks never run at once. The web downloads the file under path's file name. The Summary section checks the artboards that OK would write: all of them, the range, or one page of the visible art's bounds with useArtboards: false (all the visible art when Export Selection opened the dialog). On the desktop the check runs in a background job, and Warnings lists "Checking the document…" until it ends. The web checks the document in line without a background job and shows the result on the next frame. Its Save Summary… button writes the same text, once the check ends, to a file picked in a save panel that suggests `<document> PDF Summary.txt` in the document's folder; the button writes nothing when a frame or an automation request leaves an option changed before the check ends (even when a later one restores it), when a command changes a saved PDF or flattener preset or activates another drawing before then, when the document then has other content than at the press, or when the check fails. The dialog stays open and the document does not change. No such dialog open, a path that is missing, empty or not a string, a path outside the automation write roots and a failed document.pdfSettings are errors that write nothing; a failed write is an error → {path, bytes}
````

## `ui.perspectiveGridDialog` — Define Perspective Grid…

**UI-only** (needs the open VectorCraft window)

````text
{} open View › Perspective Grid › Define Grid (dialog `perspectiveGrid`, prefilled from the grid: the fields of perspective.grid.define); OK runs perspective.grid.define
````

## `ui.perspectivePlane` — Perspective Plane Options…

**UI-only** (needs the open VectorCraft window)

````text
{plane?: left|right|ground (default: the active plane)} open the plane's options, as double-clicking its plane widget does (dialog `perspectivePlane`: location (pt along the plane's normal), objects: none|move|copy): OK runs perspective.plane.move
````

## `ui.perspectivePresetsDialog` — Perspective Grid Presets…

**UI-only** (needs the open VectorCraft window)

````text
{selected?} open Edit › Perspective Grid Presets (dialog `perspectiveGridPresets`, field `selected`): New… and Edit… open the preset editor (dialog `perspectiveGrid`, `name` the preset's name), whose OK runs perspective.presets.save and comes back; Delete, Import… and Export… run perspective.presets.*
````

## `ui.perspectiveUserPreset1.1` — One Point Perspective Preset 1

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 1. saved 1-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset1.2` — One Point Perspective Preset 2

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 2. saved 1-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset1.3` — One Point Perspective Preset 3

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 3. saved 1-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset1.4` — One Point Perspective Preset 4

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 4. saved 1-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset1.5` — One Point Perspective Preset 5

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 5. saved 1-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset2.1` — Two Point Perspective Preset 1

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 1. saved 2-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset2.2` — Two Point Perspective Preset 2

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 2. saved 2-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset2.3` — Two Point Perspective Preset 3

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 3. saved 2-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset2.4` — Two Point Perspective Preset 4

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 4. saved 2-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset2.5` — Two Point Perspective Preset 5

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 5. saved 2-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset3.1` — Three Point Perspective Preset 1

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 1. saved 3-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset3.2` — Three Point Perspective Preset 2

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 2. saved 3-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset3.3` — Three Point Perspective Preset 3

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 3. saved 3-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset3.4` — Three Point Perspective Preset 4

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 4. saved 3-point perspective grid preset (perspective.grid.preset)
````

## `ui.perspectiveUserPreset3.5` — Three Point Perspective Preset 5

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 5. saved 3-point perspective grid preset (perspective.grid.preset)
````

## `ui.placementOptionsDialog` — Placement Options…

**UI-only** (needs the open VectorCraft window)

````text
{ids?} open Placement Options for images `ids` (default: the selected ones; dialog `placementOptions`: preserve as in links.placementOptions, align as an index 0-8 row by row from the top left, clip; align and clip take input only while preserve is not bounds); OK runs links.placementOptions in the document it opened in, and refuses after that document is reverted or after an Undo, a Redo or a canceled edit that put back an earlier state there (reopen the dialog). OK refuses an `align` value that is not an integer from 0 to 8 and leaves the dialog open unless `preserve` is `bounds`. With `bounds`, OK omits an invalid `align` and keeps the saved alignment.
````

## `ui.printPresetDialog` — Print Preset

**UI-only** (needs the open VectorCraft window)

````text
{name?: a saved preset to edit | preset?: the preset a new one starts from (default [Default])} open the preset editor (listed last in ui.inspect's `dialogs`, with key null; fields: the Print dialog's settings fields plus `name`); OK runs print.presets.save and returns to Print Presets
````

## `ui.printPresetsDialog` — Print Presets…

**UI-only** (needs the open VectorCraft window)

````text
{selected?: preset name} open Edit → Print Presets (dialog `printPresets`, field `selected`): [Default] (protected) and the saved presets, with how the selected one differs from [Default]. New… and Edit… open the preset editor (ui.printPresetDialog); Delete, Import… and Export… run print.presets.delete / import / export
````

## `ui.proofSetupDialog` — Customize…

**UI-only** (needs the open VectorCraft window)

````text
{} open View › Proof Setup › Customize (dialog `proofSetup`, fields `device` ("workingCmyk", "cmyk:<profile>" or "rgb:<profile>": any CMYK or RGB profile), `preserveNumbers`, `intent` (used while preserveNumbers is off), `simulatePaper` and `simulateBlack` (CMYK devices only), `preview` (on): Preview shows the proof on the canvas, OK runs view.proofSetup with these and proof: true, Cancel puts the earlier proof view back; on the desktop only, Save… writes these to a picked proof setup file with view.proofSetup.save and Load… fills them from one with view.proofSetup.read, both starting in the Proof Setups folder (Load… once a save has made it), whose setups View › Proof Setup lists below Customize…)
````

## `ui.quickActions.add` — Add to Quick Actions

**UI-only** (needs the open VectorCraft window)

````text
{command: id} add a button for `command` at the end of the Properties panel's Quick Actions for the kind of the selection (multiple, path, group, type, image, blend, symbol or other), as Add to Quick Actions in the panel's More Quick Actions menu does: a default Quick Action the user removed, or any built menu bar item a toolbar made with New Toolbar can hold, also one More Quick Actions leaves out, by the id toolbar.addCommand takes for it; the button of an item in a submenu shows the submenu's name before the item's (Slice: Make); kept in the preferences; a menu path or a command with params finds its menu bar item, as for toolbar.addCommand; nothing selected, an unknown command, one the Quick Actions or the Image Trace button show already, `select.globalEdit` (even when the Global Edit control is hidden), a default Quick Action this selection does not offer, or more than 64 commands for the kind is an error and leaves the Quick Actions arrangement unchanged → {kind, changed, actions: [{command, label}]}
````

## `ui.quickActions.list` — List Quick Actions

**UI-only** (needs the open VectorCraft window)

````text
{} the Properties panel's Quick Actions for the selection and what its More Quick Actions menu lists: the default Quick Actions the selection offers that were removed, then every Object menu item, and Type menu item for a selection that holds type, that acts on the selection and is on in the menu bar, each command once (the Type menu's font lists and installed plug-ins' commands are left out); the Image Trace button of one image and the Embed and Unembed… buttons of several images stand before the Quick Actions, and the Global Edit controls stand after them. These fixed controls are left out of actions; nothing selected is an error → {kind, changed, actions: [{command, label}], more: [{command, label, shown, addable}]} (`addable` false for a command shown already or run by the Image Trace button a selected image shows, a default Quick Action this selection does not offer, or any command while the kind holds 64)
````

## `ui.quickActions.move` — Move Quick Action

**UI-only** (needs the open VectorCraft window)

````text
{command: id, by: -1|1} swap the button for `command` with the previous (-1) or next (1) Quick Action shown for the selection, skipping hidden entries in the saved order. The order is saved in preferences. An empty selection, hidden or unknown button, invalid `by`, or move past either end is an error → {kind, changed, actions}
````

## `ui.quickActions.remove` — Remove from Quick Actions

**UI-only** (needs the open VectorCraft window)

````text
{command: id} take the button for `command` out of the Properties panel's Quick Actions for the kind of the selection, as Remove from Quick Actions in the button's context menu does; a default Quick Action stays out until ui.quickActions.add adds it again or ui.quickActions.reset; kept in the preferences; nothing selected, or a command the Quick Actions do not show, is an error and leaves the Quick Actions arrangement unchanged → {kind, changed, actions}
````

## `ui.quickActions.reset` — Reset Quick Actions

**UI-only** (needs the open VectorCraft window)

````text
{kind?: multiple|path|group|type|image|blend|symbol|other} show the default Quick Actions again for `kind` (omitted or null: the kind of the selection), as Reset Quick Actions in the Properties panel menu does; an unknown kind, or no kind with nothing selected, is an error → {kind, reset} (`reset` is true if a saved arrangement for that kind was removed)
````

## `ui.rasterEffectsSettingsDialog` — Document Raster Effects Settings Dialog

**UI-only** (needs the open VectorCraft window)

````text
{} open Document Raster Effects Settings (dialog `document.rasterEffectsSettings`: the document.rasterEffectsSettings fields); OK runs it. The menu item opens it too
````

## `ui.recolorDialog` — Recolor Artwork…

**UI-only** (needs the open VectorCraft window)

````text
{colors?: n (an n-colour job: n rows, Scale Tints) | [colour] (new colours to assign, in order; with no art selected and no group they are the rows, and OK saves them as a new colour group, field `groupName`: the Color Guide's Edit or Apply Colors), library?: id or name; or "document" (Limit to Library; "" the first library), group?: colour group (Edit or Apply Color Group: OK rewrites the group with the new colours and recolours the selected art, if any), preset?: bool (Recolor with Preset: first open the `recolorPreset` dialog, whose Limit to Library field `limitTo` starts on `library`; its OK opens Recolor Artwork with `colors` and that library; an error with `group`)} open Recolor Artwork (dialog `recolor`; engine: recolor.reduce / recolor.apply)
````

## `ui.recolorRedo` — Redo Changes

**UI-only** (needs the open VectorCraft window)

````text
{} the open Recolor Artwork dialog restores the color edit ui.recolorUndo went back from last; a new edit after ui.recolorUndo leaves nothing to redo → {changed, canUndo, canRedo}; an error when the dialog isn't open
````

## `ui.recolorUndo` — Undo Changes

**UI-only** (needs the open VectorCraft window)

````text
{} the open Recolor Artwork dialog goes back one of its own color edits (rows, Colors, Method, the Preserve options, Limit to Library, the harmony rule, Global Adjust, the Color Theme Picker's picks, the Prominent Colors weights): its fields and the preview return to their values before that edit; the document's undo history is unchanged, and OK still records one undo step → {changed, canUndo, canRedo}; an error when the dialog isn't open. Each opening starts with nothing to undo, and selecting another color group or Save Changes leaves nothing to undo or redo
````

## `ui.relinkDialog` — Relink…

**UI-only** (needs the open VectorCraft window)

````text
{ids?: [image or placed document ids]} open Relink for `ids` (default: the selected ones; dialog `relink`: ids, links ([{name, ids}], one row per linked file), scope (Replace: each|selected (default)|all|missingInFolder, see links.relink), path (picked when empty), paths (with each: the files chosen so far, one per row of links)); OK runs links.relink with them, one undo step, except with each: OK takes path, or picks a file, for the next row of links, and the last row's OK relinks them all. An error when nothing is given or selected, and in the web build, which cannot pick a file to link to
````

## `ui.rename` — Rename

**UI-only** (needs the open VectorCraft window)

````text
{id?} open the Layers panel's name field on the row of layer, group or object id, as double-clicking the row's name does (the panel is shown and the layers around the row open): Enter renames it with layer.setProps (one undo step), Escape keeps the name. Without id: the highlighted row when a Layers panel row was clicked last, else the one selected object or group, else the one highlighted row, else the current layer. Several rows or objects, a row the panel's search, filter or Show Layers Only hides, or in isolation mode an object outside the isolated art, is an error and nothing opens → {id, name}
````

## `ui.retype` — Retype

**UI-only** (needs the open VectorCraft window)

````text
{} open the Retype panel (Window › Retype) or start Retype
````

## `ui.runInstalledScript` — Run Script

**UI-only** (needs the open VectorCraft window)

````text
{path: a script's path as script.listInstalled gives it} run a script of the Scripts folder, as its File › Scripts item does (script.run with installed reads the file once, checks it again and runs that text, so its #include lines and $.evalFile read in the folder that read found), without the warning Other Script… shows; a file that is no longer a .js, .mjs or .jsx file in the folder or a subfolder at most 4 levels below it, or that is or lies behind a link or is hidden, is not run, and the menu's listing is read again; with Preferences › General › Run Startup Scripts on, the startup scripts run first (script.startup.run) and script.run's reply also holds `startup`, script.startup.run's reply; while a startup script runs before it the reply is {running: true, queued: true}, and a later failure to start shows in the status bar
````

## `ui.runScript` — Other Script…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+F12`

````text
{path? | source?, name?} run a .js, .mjs or .jsx file (script.run), after the warning unless Preferences › General › Show External Script Warning is off (dialog `scriptRun`: `choice`, `skip`, and `reaches`, which ui.dialog.set cannot set: the `kind`, `needs`, `outside`, `includes` and `truncated` of script.check's report on the script, which the warning lists, or null when the check failed); without a file pick one (the web opens the browser's file picker); with Preferences › General › Run Startup Scripts on, the startup scripts run first (script.startup.run) and script.run's reply also holds `startup`, script.startup.run's reply; while a startup script runs before it the reply is {running: true, queued: true}, and a later failure to start shows in the status bar
````

## `ui.sampleScreenColor` — Sample Color from Screen

**UI-only** (needs the open VectorCraft window)

````text
{} or {stroke?: bool (default: the active proxy), picker?: bool (the open Color Picker instead)} show the system's color sampler (macOS; Linux through the XDG desktop portal's PickColor; Windows, a still copy of every monitor under a crosshair; browsers with an EyeDropper) and answer at once; the color the person picks anywhere on the screen then runs paint.setFill / paint.setStroke (one undo step) or becomes the Color Picker's color (field `color`), converted from display sRGB into the working RGB space; a cancel (Escape on macOS, Windows and in browsers; also a click of another mouse button or switching to another window on Windows) leaves the colors as they were. Closing the Color Picker a `picker` sample is for, or stopping the script that opened it, ends the sample. ui.inspect reports `screenSampler: true` until it answers; on Windows, a screen that can't be copied ends the wait with a status message; on Linux, a session without a portal that has PickColor, a portal that does not return from the call within 25 seconds (VectorCraft's own limit) or leaves the bus before it answers, and a portal that ends the request another way end the wait with a status message. An error without a sampler, while one is open, or with `picker` and no Color Picker open
````

## `ui.saturateDialog` — Saturate…

**UI-only** (needs the open VectorCraft window)

````text
{} open Saturate for the selection (dialog `saturate`, fields `intensity` −100..100, `preview`): previews live, OK runs edit.colors.saturate as one undo step
````

## `ui.saveBrushLibrary` — Save Brushes…

**UI-only** (needs the open VectorCraft window)

````text
{names?: [the brushes selected in the Brushes panel]} open Save Brush Library (dialog `saveBrushLibrary`: name, user: save to the user library folder, selectedOnly); OK runs brush.saveLibrary
````

## `ui.saveGraphicStyleLibrary` — Save Graphic Style Library…

**UI-only** (needs the open VectorCraft window)

````text
{names?: [the styles selected in the Graphic Styles panel]} open Save Graphic Style Library (dialog `saveGraphicStyleLibrary`: name, user: save to the user library folder, selectedOnly); OK runs graphicStyle.saveLibrary
````

## `ui.savePdfDialog` — Save PDF Dialog

**UI-only** (needs the open VectorCraft window)

````text
{path?, preset?, range?, useArtboards?, …document.exportPdf options} open the Save PDF dialog with these options (fields = the options, sections are objects; Custom… sets `flattener`, which setting flattenerPreset drops; OK writes path, else asks); useArtboards: false: one page of the visible art's bounds, with no Artboards section
````

## `ui.savePerspectivePreset` — Save Grid as Preset…

**UI-only** (needs the open VectorCraft window)

````text
{} open View › Perspective Grid › Save Grid as Preset (dialog `perspectiveGrid`, `name` a new preset name): OK runs perspective.presets.save with the fields
````

## `ui.saveSwatchLibrary` — Save Swatch Library…

**UI-only** (needs the open VectorCraft window)

````text
{names?: [the swatches selected in the Swatches panel]} open Save Swatch Library (dialog `saveSwatchLibrary`: name, format: vcswatches|gpl|ase|css, user: save to the user library folder, selectedOnly); OK runs swatch.library.save
````

## `ui.saveSymbolLibrary` — Save Symbols…

**UI-only** (needs the open VectorCraft window)

````text
{names?: [the symbol selected in the Symbols panel]} open Save Symbol Library (dialog `saveSymbolLibrary`: name, user: save to the user library folder, selectedOnly); OK runs symbol.saveLibrary
````

## `ui.shortcutImportDialog` — Import Shortcut Set…

**UI-only** (needs the open VectorCraft window)

````text
{path? | dataBase64?, name?} open Import Shortcut Set for a shortcut set another app saved as text (.kys; without a file, pick one): each entry matched to a tool, command or panel, and its key and modifier codes decoded. The review opens inside Edit › Keyboard Shortcuts, which ui.inspect does not list in `dialogs` and ui.dialog.set does not reach; with a file the reply is {entries, unread}. Without the window, shortcutSet.read reads a file and matches its entries, and importMatches.set stores matches. Apply assigns the ready rows over Edit › Keyboard Shortcuts' working set, remembers the matches (importMatches.set) and shows Keyboard Shortcuts, whose OK keeps them. File › Open of a .kys opens it too
````

## `ui.simplifyAuto` — Auto-Simplify

**UI-only** (needs the open VectorCraft window)

````text
{} the open Simplify slider (Object › Path › Simplify opens it: a canvas popover with slider `level` 0..100, object.path.simplify's level, opening at the level object.path.simplify {auto: true} picks for the selection, previewed on the canvas until Enter or a click outside the popover keeps the result, recording one undo step if the paths changed and none otherwise; Escape restores the paths; ui.inspect lists the popover as dialog `simplifySlider` with field `level`, ui.dialog.set moves the slider (refusing a level outside 0..100), ui.dialog.confirm keeps the result as Enter does, and ui.dialog.cancel restores the paths as Escape does; after OK in the Simplify dialog with `retain` ticked, the menu item opens the dialog `object.path.simplify` with the fields of that OK instead) moves to the level object.path.simplify {auto: true} picks for the selection and previews it → {level}; an error when the slider isn't open
````

## `ui.simplifyMoreOptions` — More Options

**UI-only** (needs the open VectorCraft window)

````text
{} the Simplify dialog (dialog `object.path.simplify`: tolerance (pt), angleThreshold, straightLines, showOriginal, retain: ticked, OK makes Object › Path › Simplify open this dialog with these fields next time) takes the open Simplify slider's place, at the slider's tolerance → {tolerance}; an error when the slider isn't open
````

## `ui.smoothAuto` — Auto-Smooth

**UI-only** (needs the open VectorCraft window)

````text
{} the open Smooth slider (Object › Path › Smooth, the canvas context menu's Smooth… and the Contextual Task Bar's Smooth open it: a canvas popover with slider `level` 0..100, object.path.smooth's level, opening at the level object.path.smooth {auto: true} picks, previewed on the canvas until Enter or a click outside the popover keeps the result, recording one undo step if the paths changed and none otherwise; Escape restores the paths; ui.inspect lists the popover as dialog `smoothSlider` with field `level`, ui.dialog.set moves the slider (refusing a level outside 0..100), ui.dialog.confirm keeps the result as Enter does, and ui.dialog.cancel restores the paths as Escape does) moves to the level object.path.smooth {auto: true} picks and previews it → {level}; an error when the slider isn't open
````

## `ui.spotColors` — Spot Colors…

**UI-only** (needs the open VectorCraft window)

````text
{} open Spot Colors (dialog `spotColors`, field `useLab`: true shows and separates Lab spot colours from their Lab values, false from their CMYK equivalents); OK runs swatch.spotOptions as one undo step
````

## `ui.svgFilterDialog` — Apply SVG Filter…

**UI-only** (needs the open VectorCraft window)

````text
{index?, item?} open Apply SVG Filter for the active document (dialog `svgFilter`, fields `selected`: a filter's name, `code`: the code being edited, `editing`: "", "new" or the name of the filter being edited; with index, for the applied svg.filter effect at index of item, as effect.dialog opens it): its list shows svgFilter.list's defaults (the document's filter of a default's name in its place) and then the document's other filters; OK runs svgFilter.apply with selected, and with index and item for the applied effect; New and Edit open the code, Save runs svgFilter.define (replace: the filter edited, a default included), Delete runs svgFilter.delete (off for a default the document holds no copy of) and Import… svgFilter.import with a picked SVG file
````

## `ui.swatchOptions` — Swatch Options…

**UI-only** (needs the open VectorCraft window)

````text
{name} edit a swatch: Swatch Options for a colour (dialog `swatchOptions`, engine: swatch.edit) or a gradient (the same dialog with `name` only; it shows the gradient), pattern editing for a pattern
````

## `ui.symbolOptions` — Symbol Options…

**UI-only** (needs the open VectorCraft window) · shortcut `F8`

````text
{name?, edit?, keepArt?: false} open Symbol Options (dialog `symbolOptions`, fields `name`, `exportType`: movieClip|graphic, `registration` 0..8). Without `name` and with a selection: New Symbol (default name the first free "New Symbol"/"New Symbol N", Export Type Movie Clip, Registration centre); OK runs symbol.new {name, exportType, registration}, with keepArt: true when it was opened with keepArt: true (the selection stays ordinary art). With `edit: true` or `name`: edit that symbol; OK runs symbol.options {name, newName?, exportType, registration}; keepArt: true is then an error
````

## `ui.tateChuYokoSettings` — Tate-chu-yoko Settings…

**UI-only** (needs the open VectorCraft window)

````text
{} open Tate-chu-yoko Settings (the Character panel menu's Tate-chu-yoko Settings…, with Show East Asian Options) on the characters the Character panel acts on, filled in with the values they share (dialog `tateChuYokoSettings`: tcyUpDown, tcyLeftRight (pt, -1296..1296)): OK runs text.setFormat (text.setRangeStyle while the Type tool edits text) with the values that changed, as one undo step; an error with no type selected
````

## `ui.threeDMaterials` — Materials…

**UI-only** (needs the open VectorCraft window)

````text
{} open or focus the 3D and Materials panel on its Materials page
````

## `ui.tileEdgeColor` — Tile Edge Color…

**UI-only** (needs the open VectorCraft window)

````text
{} open Tile Edge Color (dialog `tileEdgeColor`, field `color`: #rrggbb or a preset name such as "Light Blue"); OK sets the preference patternTileEdgeColor (prefs.set), the colour of the tile edge and swatch bounds in pattern editing mode; a color with an alpha part (#rrggbbaa or #rgba) is an error and OK changes nothing
````

## `ui.tracingPresetsDialog` — Tracing Presets…

**UI-only** (needs the open VectorCraft window)

````text
{selected?: preset name (default Default)} open Edit → Tracing Presets (dialog `tracingPresets`, field `selected`): the built-in presets (in brackets, read-only) and the saved ones, with the selected one's settings. New… (from the selected preset) and Edit… (a saved one) open the preset editor (dialog `tracingPreset`, fields `name` and `params`, the tracing settings): OK runs imageTrace.presets.save and returns to Tracing Presets, and a name of a built-in preset, Custom or another saved preset keeps the editor open; Cancel returns with nothing saved. Delete runs imageTrace.presets.delete; Import… runs imageTrace.presets.import, and when saved presets have names in the file, asks (dialog `tracingPresetsReplace`) whether to replace them (OK) or keep them (Cancel); Export… runs imageTrace.presets.export on every saved preset
````

## `ui.transform.scalePercentage` — Scale by Percentage…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Scale dialog from the Transform panel using its current reference point → {dialog: object.scale}. Enter percentages; turn off Uniform to scale width and height separately. Requires a selection
````

## `ui.warichuSettings` — Warichu Settings…

**UI-only** (needs the open VectorCraft window)

````text
{} open Warichu Settings (the Character panel menu's Warichu Settings…, with Show East Asian Options) on the characters the Character panel acts on, filled in with the values they share (dialog `warichuSettings`: warichuLines 1..6, warichuGap (pt, 0..100), warichuScale (%, 10..100), warichuAlign): OK runs text.setFormat (text.setRangeStyle while the Type tool edits text) with the values that changed, as one undo step, and leaves Warichu itself as it is; an error with no type selected
````

## `ui.widthPointEdit` — Width Point Edit…

**UI-only** (needs the open VectorCraft window)

````text
{id, index?: existing width point, indices?: [i…] several existing width points, t?: 0..1 for a new point (give only one of index, indices and t), adjustAdjoining?: bool (false)} open Width Point Edit on path `id` (dialog `widthPoint`: side1, side2 (pt), linked, adjustAdjoining; for several points also totalWidth, and side1, side2 and totalWidth are null where the points differ; double-clicking the stroke opens it too, on one of several Shift-selected width points for all of them, Shift on a width point enabling adjoining adjustment): OK runs stroke.widthPoint.set, for several points one stroke.widthProfile.set (none when nothing changed); choice: delete then OK (Delete) removes the existing points or discards a prospective point
````
