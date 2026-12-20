# `file` — 88 commands

[← command index](../commands-index.md)

## `file.cancelExport` — Cancel Export

**UI-only** (needs the open VectorCraft window)

````text
{} stop every export running in the background (Background Export): an export stops between artboards and writes no file once cancelled → {cancelled: n}
````

## `file.cancelOpen` — Cancel Opening

**UI-only** (needs the open VectorCraft window)

````text
{} stop opening every file being read in the background and every DWG drawing being converted (its progress window's Cancel): the files don't open and the drawings don't open or place; files waiting in the same picker batch are discarded too → {cancelled: n}
````

## `file.cancelPlace` — Cancel Place

**UI-only** (needs the open VectorCraft window)

````text
{} stop placing every file being read in the background (its progress window's Cancel) and every queued paste, waiting for its bitmap or for a dialog or drag to end: the files aren't placed, the pastes aren't pasted, and no undo step is recorded (a paste asking its own Swatch Conflict or Paste Profile Mismatch question waits for that answer) → {cancelled: n}
````

## `file.cancelSave` — Cancel Save

**UI-only** (needs the open VectorCraft window)

````text
{} stop every save running in the background (Background Save) before it replaces its file: the file stays as it was and the document keeps its file and stays modified; a save whose file was already being replaced finishes and is reported as saved → {cancelled: n}
````

## `file.clearRecent` — Clear Recent Files

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.close` — Close

shortcut `Cmd+W` · currently disabled · menu: File

````text
{index?}
````

## `file.closeAll` — Close All

shortcut `Cmd+Alt+W` · currently disabled · menu: File

````text
{} → {closed}
````

## `file.documentColorMode` — Document Color Mode

currently disabled · menu: File › Document Color Mode

````text
{mode: "cmyk"|"rgb", convert?: true (convert every color of the art (opacity masks, effect colors and graphs' series and label paints included), symbols, graph designs, pattern tiles, graphic styles (their effect colors included), brushes, swatches and the paints new art takes through the color settings, together in one undo step (Undo restores their original values; Redo reapplies the conversion); swatch links kept; Gray colors stay Gray, on the black plate), intent?, grays?: "profile" (default: RGB grays separate through the CMYK profile like any color, into light grays in cyan, magenta and yellow only, darker four-color grays and a rich black) | "black" (to CMYK, RGB grays with R = G = B go on the black plate only, K = their gray value)} → {changed: how many colors of the art, symbols, graph designs and pattern tiles changed; the colors of graphic styles and brushes are not counted}
````

## `file.documentSetup` — Document Setup…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+P`

````text
{}
````

## `file.export` — Export…

````text
{…as document.export} = document.export {path?, format?, artboard?, range?, scale?, …} (no path → dataBase64)
````

## `file.export.pdf` — Save as PDF…

**UI-only** (needs the open VectorCraft window)

````text
{} opens the Save PDF dialog; with params = document.exportPdf options written to path (asked when missing; viewAfterSaving opens the file) → {path, bytes, warnings}. A recorded export keeps the resolved settings of a saved PDF preset
````

## `file.export.png` — Export As PNG…

**UI-only** (needs the open VectorCraft window)

````text
{path?, …document.export options}; richBlack uses the blackOutput preference when omitted; no path: pick the file, then PNG Options with supplied options retained and defaults for omitted options
````

## `file.export.svg` — Export As SVG…

**UI-only** (needs the open VectorCraft window)

````text
{} opens SVG Options; with params = document.export {path?, svg?: {…SVG options}, range?…} (a .svgz path writes it gzipped)
````

## `file.export.svg.browser` — Show in Browser

**UI-only** (needs the open VectorCraft window)

````text
{svg?: {…SVG options}, exportSelection?} SVG Options' Show in Browser: write the SVG of one page (with exportSelection the selection's crop, else the first artboard the options choose) and its linked images to a new temporary folder and open it in the default browser (desktop; refused for control and MCP requests) → {path, warnings}
````

## `file.exportAs` — Export As…

**UI-only** (needs the open VectorCraft window)

````text
{format?, useArtboards?, range?} opens Export As (then the format's options); with {path, …document.export options} writes the file(s) → {path, warnings, files?}; richBlack uses the blackOutput preference when omitted; exportSelection: true writes the selection alone, cropped to it, as document.exportSelection writes it (artboard options are not used); under automation read roots, an SVG or SVGZ, or a file that carries the native document, is refused while the document links a JavaScript file outside them, or while the file would name a linked image's file outside them, as document.export refuses it. TXT writes text from the selected objects with selectionOnly: true.
````

## `file.exportForScreens` — Export for Screens…

````text
{folder?, zip?, artboards? | range? | fullDocument? | assets?, includeBleed?, includeArtboardFill?, subfolders?, preset?, formats?, settings?, prefix?} = document.exportForScreens (no folder → the files, or one zip, as dataBase64)
````

## `file.exportInBackground` — Continue in Background

**UI-only** (needs the open VectorCraft window)

````text
{} close the export progress dialog; the exports go on, shown in the status bar → {hidden: n}
````

## `file.exportSelection` — Export Selection…

**UI-only** (needs the open VectorCraft window)

````text
{multiple?: false} collect the selected objects as assets (assets.add: one of them all, as one image; true: one per object) and open Export for Screens on its Assets tab with them checked → {assets: [asset id…]}; document.exportSelection exports the selection in one go instead
````

## `file.formatOptions` — Format Options

````text
{format?: a writable format id or ait (default: the document's own)} → {id, label, extensions, mime, read, write, raster, options: {name: {type, default, description, value}}, saveFormats: [{id, label, extensions}]}; value = the document's option as last saved in that format, else (native, for a document not yet saved as one) as the last native save used it, else the default (EPS: useArtboards is true when the last save named artboards without it, and range then names them)
````

## `file.info` — File Info…

shortcut `Cmd+Alt+Shift+I` · currently disabled · menu: File

````text
{title?, author?, authorTitle?, description?, keywords?: [string…]|"a, b" (each once), rating?: 0–5, copyrightStatus?: "unknown"|"copyrighted"|"publicDomain", copyrightNotice?, copyrightUrl?, created?, modified?, colorMode?, units?, artboards?, objects? (the last six only as read back; ignored)} set the File Info in one undo step (SVG with metadata, PDF and PNG exports carry it); no params → {title, author, authorTitle, description, keywords, rating, copyrightStatus, copyrightNotice, copyrightUrl, created, modified (ISO 8601 UTC or null; read-only), colorMode, units, artboards, objects}
````

## `file.info.applyTemplate` — Import Metadata Template…

currently disabled

````text
{path?: an XMP file, name?: a template of the metadata templates folder by the name or file file.info.templates lists, data?: XMP text, dataBase64?: XMP bytes (exactly one source; at most 8 MB), mode: "replace" (clear the author, authorTitle, description, keywords, rating, copyright status, notice and URL, then take the template's; the title stays unless the template has one) | "keep" (keep the File Info, and take each field the template has) | "append" (keep the File Info, add the template's keywords, and take its other fields only where the File Info has none: a title only over an Untitled-N one, a rating only over 0, a copyright status only over unknown), apply?: true (false: change nothing and return the merged File Info), base?: {File Info fields as file.info takes them} merged into instead of the document's} merge a metadata template into the File Info in one undo step, none when nothing changes; a template value file.info would refuse is left out; a missing file, a file larger than 8 MB or one that is not XMP is an error → the File Info as file.info reports it, with changed: true|false (with apply: false, the merged File Info without changed)
````

## `file.info.saveTemplate` — Save Metadata Template…

currently disabled

````text
{name?: save into the metadata templates folder as <name>.xmp (a name with characters file systems reject, a dot at either end, or a device name is an error (spaces at either end are dropped); the same name replaces that template), path?: save to this file instead (not both), fields?: {File Info fields as file.info takes them} save these instead of the document's (default: the document's File Info)} write the File Info as an XMP metadata template: title (only one of its own, not Untitled-N), author, authorTitle, description, keywords, rating (1–5), copyrightStatus, copyrightNotice and copyrightUrl, each where it has a value; the dates are left out → {name, path} (with name), {path} (with path), or {data: the XMP text} with neither
````

## `file.info.templates` — Metadata Templates

````text
{create?: false (true: make the folder when it is missing)} the metadata templates in the metadata templates folder next to the preferences, sorted by name, at most 1,000 → {templates: [{name, file: the file name, path}], folder?: the folder (left out for a request that may not read it, in runs without preferences and on the web, where the list is empty)}
````

## `file.list` — List Folder

````text
{path} the files and folders in folder `path`, by name: what an agent may open there (held to the automation read root when one is in force) → {path, entries: [{name, kind: file|folder|link, size? (files, bytes)}], truncated (more than 5000 entries)} (#1163)
````

## `file.new` — New…

menu: File

````text
{preset?: a name from file.newPresets (start from it; the other params change it), presetCategory?: a category of file.newPresets (preset names a preset of that category; default: a saved preset first, then the built-in ones; an unknown category, or one without preset, is an error), name?|title?: document name (default Untitled-N), width?: pt=612|"210 mm", height?: pt=792 (each more than 0 and at most 3,999,856 pt, as artboard.new takes them), units?: "Pixels"|"Points"|"Picas"|"Inches"|"Millimeters"|"Centimeters"|"Feet"|"Yards"|"Meters"|"Feet & Inches" (default: prefs unitsGeneral, as print presets; screen presets: Pixels), orientation?: "portrait"|"landscape" (swaps width and height to match), artboards?: n (a whole number, 1–1000), artboardLayout?: {layout?: "gridByRow"|"gridByColumn"|"row"|"column", columns?: n (a whole number, 1–1000; default: all in one row), rows?: n (a whole number, 1–1000; gridByColumn only, an error with another layout: that many rows, in place of columns; a preset keeps them until columns without rows or another layout is given), spacing?: pt=20, rightToLeft?: bool}, bleed?: pt|[top, bottom, left, right]|{top?, …} (0–72 pt), backgroundContents?: "transparent"|"white" (a white artboard background, not an object), colorMode?: "rgb"|"cmyk" (a CMYK document starts with CMYK swatches and stores the colours applied to it as CMYK), rasterEffectsPpi?: 72|150|300 (1–2400), previewMode?: "default"|"pixel"|"overprint" (overprint turns Overprint Preview on, pixel Pixel Preview in the app; default leaves both), alignNewObjectsToPixelGrid?: bool (Advanced Options › Align New Objects to Pixel Grid: paths drawn in the document are pixel-aligned; default on for the Mobile and Web presets, else off; document.setup changes it later), profile?: a category of file.newPresets|null (the New Document profile the document starts from, see file.newProfiles; default: a built-in preset's category, kept by the saved and Recent presets made from it; null or no preset: the defaults), created?: Unix seconds|null (File Info's created date; default now, recorded in the journal so a replay matches), size?: a preset's size label (a preset file.newPresets lists can be passed back; ignored)} → {index, previewMode, profile?: the profile applied, warnings?: [text] (a color profile the profile's file carries that can't be used), profileError?: {profile, reason} (its file is a link or a folder, could not be read, was larger than 64 MiB or is not a native document, or the request may not read the profiles folder, a reason that leaves out the folder's path: the document has the defaults)}; the size is remembered in file.newPresets' Recent
````

## `file.newDialog` — New…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+N`

````text
{} opens the New Document dialog
````

## `file.newFromTemplate` — New from Template…

shortcut `Cmd+Shift+N` · menu: File

````text
{path} or {name, dataBase64}: open a template (or any readable file) as a new untitled document; the color management policies of edit.colorSettings apply as at document.open → {index, title, format, warnings (with the policies' notes)}
````

## `file.newPresets` — New Document Presets

````text
{category?: "Recent"|"Saved"|"Mobile"|"Web"|"Print"|"Film & Video"|"Art & Illustration"|"Branding"|"Social"} the New Document presets by category (Recent: the last sizes used; Saved: the user's presets) → {categories: [{name, presets: [{name, size: "1920 × 1080 px", width: pt, height: pt, units, orientation, artboards, artboardLayout: {layout, columns, rows? (a grid by column made with rows), spacing, rightToLeft}, bleed, backgroundContents, colorMode, rasterEffectsPpi, previewMode, alignNewObjectsToPixelGrid (on in the Mobile and Web presets)}]}]}; file.new {preset: name} starts from one
````

## `file.newPresets.delete` — Delete Preset

currently disabled

````text
{name} delete a saved New Document preset → {deleted}
````

## `file.newPresets.save` — Save Preset

````text
{name, preset?: start from this preset, …settings as file.new (default: Letter in prefs unitsGeneral)} save New Document settings as a user preset (the Saved category; same name = replace) in the preferences → {name, count}
````

## `file.newProfiles` — New Document Profiles

````text
{} the New Document profiles, one per built-in category of file.newPresets: native documents in the New Document Profiles folder next to the preferences, whose swatches, swatch groups, graphic styles, brushes, symbols, patterns, character and paragraph styles, composite fonts, SVG filters, graph designs, ruler origin and mode, transparency grid, document setup (other than bleed, background and Align New Objects to Pixel Grid), assigned color profiles, Document Raster Effects Settings (other than the resolution) and print settings a new document of that category starts with → {profiles: [{name, customized?: a profile file exists (else the shipped profile, today's defaults, applies), unusable?: why file.new does not read it (a link or a folder: new documents get the defaults, and file.newProfiles.edit refuses it), path?; customized, unusable and path left out for a request that may not read the folder}], folder?: the folder (none in runs without preferences and on the web)}
````

## `file.newProfiles.applyDefaults` — Use Profile Defaults

currently disabled

````text
{name: a built-in category of file.newPresets (not Recent or Saved)} give the active document the default fill and stroke and the default font of the category's New Document profile (VectorCraft's own command, File › Use Profile Defaults › <category>; a category without a profile file gives the shipped ones): the document's Default Graphic Style takes the fills, strokes, effects and transparency of the profile's, and its [Normal Character Style] the profile's attributes (a composite font of the profile they name replaces the document's of that name, as type.compositeFonts.import does), the profile's colors converted to the document's color mode, with the swatches, patterns, symbols and brushes they paint with, in one undo step (none when applying the profile leaves the document unchanged). As Redefine Graphic Style and Redefine Character Style do, objects still linked to the Default Graphic Style and type in [Normal Character Style] take the new definitions and keep their overrides. New art then starts as paint.default gives it (see appearance.newArt), and new type in the profile's [Normal Character Style]. An error when the profile's file can't be read, its [Normal Character Style] has attributes charStyle.new does not take, or the composite font it names can't join the document's (as type.compositeFonts.set checks them) → {name, changed: whether the document changed, warnings?: [text] (a color profile or font the profile's file carries that can't be used)}
````

## `file.newProfiles.edit` — Edit Profile

````text
{name: a built-in category of file.newPresets (not Recent or Saved)} open the category's New Document profile as a document to edit (File › Save keeps the changes for the next file.new); a category without a profile file gets the shipped profile written first; an error when its file is a link or a folder, which file.new does not read either; under automation roots it needs write and read access to the file, and an error names the file by its file name outside the read roots → document.open's result
````

## `file.newProfiles.reset` — Reset Profile

````text
{name: a built-in category of file.newPresets (not Recent or Saved)} delete the category's profile file, so the shipped profile (today's defaults) applies again (a link is removed, not the file it leads to; a folder is not deleted, an error); an open copy of it stays open; under automation roots it needs write access to the file, and an error names the file by its file name outside the read roots → {name, reset: whether a file was deleted}
````

## `file.newWithoutDialog` — New Without Dialog

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+N`

````text
{} makes a document with the settings the New Document dialog opens on (the first Recent entry, else the Print category's Letter), named after the next untitled document, without opening the dialog → {index, previewMode}
````

## `file.open` — Open…

````text
{path} open any readable file (see document.formats) as a new document; templates open untitled
````

## `file.openInBackground` — Continue in Background

**UI-only** (needs the open VectorCraft window)

````text
{} close the progress window for file opens and DWG conversions. Files queued in the same picker open with status bar progress too. Files keep that setting after PDF import or color profile confirmation → {hidden: n}
````

## `file.openRecent1` — Open Recent File 1

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent10` — Open Recent File 10

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent11` — Open Recent File 11

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent12` — Open Recent File 12

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent13` — Open Recent File 13

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent14` — Open Recent File 14

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent15` — Open Recent File 15

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent16` — Open Recent File 16

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent17` — Open Recent File 17

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent18` — Open Recent File 18

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent19` — Open Recent File 19

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent2` — Open Recent File 2

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent20` — Open Recent File 20

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent21` — Open Recent File 21

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent22` — Open Recent File 22

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent23` — Open Recent File 23

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent24` — Open Recent File 24

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent25` — Open Recent File 25

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent26` — Open Recent File 26

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent27` — Open Recent File 27

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent28` — Open Recent File 28

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent29` — Open Recent File 29

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent3` — Open Recent File 3

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent30` — Open Recent File 30

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent4` — Open Recent File 4

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent5` — Open Recent File 5

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent6` — Open Recent File 6

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent7` — Open Recent File 7

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent8` — Open Recent File 8

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openRecent9` — Open Recent File 9

**UI-only** (needs the open VectorCraft window)

````text
{}
````

## `file.openWith` — Open With

**UI-only** (needs the open VectorCraft window)

````text
{importer: "plugin.<id>" (an importer plug-in's format id, see document.formats), path?} File › Open With: open the file with that importer (document.open's importer), also a file whose extension a built-in format reads; without a path pick one of the files with the extensions it lists (on the web too, where the picked file's bytes open with the importer) → with a path, document.open's result; a picked file is read off the UI thread on the desktop, {background: true, status}, and opens once the importer returns (file.cancelOpen stops it) | null while the picker is open
````

## `file.package` — Package

currently disabled

````text
{folder?, name?: (default: "<document> Folder"), copyLinks?: true, linksFolder?: true (the linked files go in Links/, else next to the document), relink?: true (the packaged document links to the copies), copyFonts?: true (the fonts its type uses go in Fonts/; fonts whose licence doesn't allow embedding are left out), report?: true (<document> Report.txt)} copy the saved document as it is now into folder/name as <document>.vectorcraft with its linked files and fonts; the open document doesn't change → {folder, files: [paths relative to folder/name], links, fonts (counts copied), missingLinks: [file names not found], skippedFonts: [{font, reason}], warnings: [nested files copied unchanged or cycles/depth stopped]}; no folder → the same with {name: "<name>.zip", dataBase64} (a zip of the files in <name>/) instead of folder. The warnings and the report name a file outside the automation read roots by its file name. Under automation read roots, the package is refused, before any file is written, while the document, or a linked native document or a linked PDF, .ai or EPS file's native document, links a JavaScript file outside them (svgInteractivity; a URL is not checked), or while a linked native document, or a linked PDF, .ai or EPS file that carries one, can't be read to check it (a damaged file, or a PDF that needs a password to open); a PDF or EPS file without editing data is copied
````

## `file.place` — Place…

shortcut `Cmd+Shift+P` · currently disabled · menu: File

````text
{path | name | dataBase64 (a file's path, or its name with its bytes), link?: true (a raster image keeps its file's path; a VectorCraft document at path becomes one locked placed document showing artboard `page`, linked to the file and read again when it changes (links.update; saving it in this app updates it at once), drawn as vectors in every output; so does a PDF/.ai page at path, showing its `crop` box, unless password or textAs: "outlines" is given, and an EPS file, a PostScript file or a PostScript .ai at path, showing the art false gives; false: an editable copy of its art, as from dataBase64; other files are embedded), text?: {characterSet?: "unicode" (UTF-8, or UTF-16 with a byte-order mark, or without one by dataset.import's rule: an even length, at least half of its two-byte units holding a NUL byte, the byte order that reads a line break, valid UTF-16 with no NUL character; other bytes as the platform's 8-bit set) | "ansi" (the platform's 8-bit set) | "shiftJis" | "gb2312" (read as GBK) | "chineseBig5" | "cyrillic" (windows-1251, x-mac-cyrillic on mac) | "gb18030" | "greek" (windows-1253) | "turkish" (windows-1254) | "baltic" (windows-1257) | "centralEuropean" (windows-1250) (the WHATWG Encoding Standard's decoders: a byte-order mark is read as ordinary bytes, a malformed sequence as U+FFFD), platform?: "windows" (ANSI is Windows-1252) | "mac" (ANSI is Mac Roman), removeLineReturns?: false (each block of lines becomes one paragraph; blank lines end paragraphs), removeParagraphReturns?: false (drop blank lines), replaceSpaces?: n (runs of n ≥ 2 spaces become a tab)} (a .txt file, placed as area type filling rect, the replaced object's bounds, or else the artboard less a 36 pt margin), template?: false (onto a new locked template layer below the current layer), replace?: false (swap the one selected object, keeping its stacking place and transform; an image changed by Perspective Distort or Free Distort keeps its corners, which a raster image or a DCS file's image fills, with its file's clipping path drawn through them, and other files but text are refused; no at/rect; refused while an object of a symbol instance's art is selected), at?: [x, y] center (default: the first artboard's center; all retained geometry, including art outside a crop frame, must stay within ±4,000,000 pt on either axis after transformation, including template placement), rect?: [x, y, width, height] fit inside; aspect kept (wins over at), page?: 1 (PDF/.ai page, or a native document's artboard), crop?: "crop" (clipped to that page or artboard, default; an SVG, only when given: framed and clipped by its viewBox, else by its art's bounds) | "bounding" (the bounds of the art that shows, with its strokes and effects, as an export measures them: hidden objects and guides left out) | "art" | "trim" | "bleed" | "media" (a PDF page's boxes), password? (an encrypted PDF), textAs?: "text" | "outlines" (what a PDF page's text becomes), textAsDefault?: "text" | "outlines" (without textAs: what the text of a PDF placed embedded becomes, unless the PDF carries an editor's copy of its art or a VectorCraft document; it does not embed a linked page; the app sends its pdfTextAs preference), layers?: false (a PSD or PSB file: true embeds its layers as one group named after the file, read as document.open reads them: an image for each layer and a group for each layer group, with the layer's name, visibility, opacity, blend mode and opacity mask, at the place its merged image would take and clipped to the canvas when layers, hidden ones included, reach past it; never linked: link is then false unless given, and link: true is refused; a file without layers is embedded as its merged image, and so are one whose layers are all left out and one whose layers can't be read, with a warning), hiddenLayers?: false (with layers: true, the hidden layers come in hidden instead of being left out; refused without it), layerComp?: a layer comp's id or name (with layers: true, the layers come in as that comp of the file records them, as document.open reads it; refused without it, for a file that isn't a PSD file and for a comp the file doesn't list), importSlices?: bool (a PSD or PSB file: its slices become user slices, moved and scaled with the placed art, in the same undo step; default true when the file is embedded, false when it is linked, and true with link is refused; slices the file generated automatically are left out), dxf?: {…the DXF options of document.open} (a .dxf drawing: fit fills the artboard under at, else the first; fitted or uncentred art lands with its drawing's artboard on that artboard, else it is centred on at), showImportOptions?: true (in the app, a text file without text, a DXF drawing without dxf, a PSD or PSB file embedded without layers (with two layers or more, or with slices) and a PDF with several pages or a password and no page ask for those options first, and an encrypted PDF given page and no password asks for its password; false places them with the options last confirmed, a PDF on page 1 (or page), and asks only an encrypted PDF's password), importer?: "plugin.<id>" (an importer plug-in whose manifest sets place, see document.formats: it reads the file, which must have an extension it lists, also one a built-in format reads; without importer, a file no built-in format reads, by its content or its extension, is read by the first such importer by id that lists its extension; it is given the file, at most 128 MiB, with _context.mode "place", and its visible layers' objects (all objects without layers), guides left out, are placed as one group named after the file, from the bottom layer upward in each layer's listed order (returned object order without layers), embedded whatever link says), params?: {…} (the importer's own parameters, see plugin.info)} → {ids, name, format, linked, width, height, warnings, image?: the id of the image of a DCS file or PSD/PSB file placed in a clip group, which the Links commands take, slices?: [the ids of the user slices a PSD file brought in]}. A PSD or PSB file that names a clipping path places in a clip group of that path (even-odd), as does its merged image in document.open. Raster images come in at 100% of their physical size (the file's ppi, else 72); SVG, DXF, HP-GL (.plt, .hpgl, .hgl, .hpg; each page in its own place in rows; placed at its size, the pages that would pass ±4,000,000 pt where the group goes (centered on at, else the first artboard's center, or where replace puts it) are left out from the first such page on, with a warning; with rect, every page), PDF/.ai, EMF/WMF and PICT (.pct, .pic, .pict; clipped to the picture's frame), EPS (clipped to its bounding box; as document.open reads it), a .ai saved without PDF compatibility (from its editing data, as document.open reads it: the art of the layers that show on artboard `page`, clipped to that artboard unless crop is "bounding") and native documents as one group, with the images, symbols, patterns, swatches and brushes they use; in a document in CMYK mode the RGB colors of such a group become CMYK through its color settings, as edit.paste brings them (a linked placed document or page keeps its file's colors). A DCS file (an EPS file with one program per printing plate, DCS 1.0 or 2.0) is placed only from its path with link (else an error, as are document.open and links.embed): one linked image of its plates mixed into CMYK, clipped by the clipping path its composite is drawn through, its spot plates added as spot swatches in the process equivalents the file gives (a swatch of the same name is kept, with a warning); print separations and Separations Preview show each plate on its own ink, and plate files of their own are read from its folder. One undo step; selects what it placed (unless on a template layer); never touches the clipboard. The reported geometric size of placed SVG art uses its visible group members. A clip containing only hidden art adds no size unless its clipping path paints or a containing group's own fill or stroke paints the frame. A clip holding shown art adds its whole clipping frame, so the size can be larger than the visible art; hidden members stay editable and an explicit crop uses its frame. A PNG, JPEG, GIF or WebP image whose pixels can't be read (a file cut short) is an error, and nothing is placed
````

## `file.place.info` — Placed File Info

````text
{path | name | dataBase64 (a file's path, or its name with its bytes), page?, crop?, password?, thumbnail?: px, link?: bool, dxf?: {…}, layers?, hiddenLayers?, layerComp?, importSlices? (all as file.place)} what file.place would place, without placing it → {name, format, width, height (pt at 100%), pixelWidth?, pixelHeight?, ppi?: [x, y], colorMode?: RGB|Grayscale|CMYK (raster images; opaque CMYK PSD/PSB merged images keep 8- or 16-bit inks within VectorCraft's native CMYK limit of 536,870,912 pixels (134,217,728 on the web) and allocation allowance; other CMYK composites use the RGB decoder's allocation limit), plates?: [ink names] (a DCS file), slices?: the user slices a PSD or PSB file would bring in, warnings, thumbnailBase64?: PNG of at most `thumbnail` (≤ 512) px on its longer side}
````

## `file.place.queue` — Load Place Cursor

currently disabled

````text
{paths?: [path…], files?: [{name, dataBase64}…], link?, template?, page?, crop?, text?, dxf?, layers?, hiddenLayers?, importSlices?, thumbnail?: px} load the place cursor (the `place` tool) with up to 100 files (as file.place reads them): a click places the current file at 100% with its top-left corner there, except an HP-GL plot is centered where its queued box would be, with pages left out from the first that would pass the canvas edge and a warning; a drag places it at the dragged size (aspect kept), ←/→ and ↑/↓ cycle the files, Esc discards the current one; each placement is a file.place, and the previous tool returns after the last; headless, a click's placement notes (warnings from file.place), if any, appear as one {"status": "message"} entry in the pointer_gesture reply's requests; an encrypted PDF, .ai or .ait file stays in the cursor at 612 × 792 pt (VectorCraft's own size) with needsPassword: true and no thumbnail, and a click on it in the app asks for its password (headless, its file.place fails for want of the password) → {count, files: [{name, format, width, height, thumbnailBase64?, needsPassword?}], skipped: [{name, error}]}
````

## `file.print` — Print

shortcut `Cmd+P` · currently disabled

````text
{preset?: name (as print.setup's: its settings instead of the document's; the saved settings stay), settings?: {…settings of print.setup} (over the document's or the preset's), includeArtboardFill?: true (each artboard's background color prints behind its art; false leaves it out), path?, format?: pdf (default: a print-ready PDF) | postscript (the default for a .ps path: a PostScript file with DSC comments, %%Pages, a page per sheet with its paper size, marks, separations with their ink and halftone screen, the fixed flatness, negatives), level?: 3|2 (the PostScript language level. It defaults to the settings' graphics.postscript. With a PPD below level 3, it defaults to 2 and refuses an explicit level 3), dataFormat?: ascii|binary (PostScript image data. Defaults to the settings' graphics.dataFormat. Binary output reports when reused Level 2 images stay in ASCII85), flattenerPreset?: "medium" (PostScript: the preset that flattens transparency, high, low or a saved preset from flattener.presets.list), acknowledgeLoss?: bool (with path: write over the file the document was read from although reading it left things out), maxPages?: n (a whole number: the job is composed only when it prints at most n pages, copies counted; with more, nothing is composed or written and the reply is {pages, format}), forPrinter?: bool (the PDF goes to a print queue: a page whose paper is turned to landscape is written upright, the art turned a quarter anticlockwise, as a printer driver turns a landscape job; macOS prints a landscape page as it is, cut off on upright paper; paper wide in Portrait and transverse pages stay as they are), spoolerCopies?: bool (the PDF goes to a print queue that makes the copies: it holds one copy, and the reply adds copies and collate for the queue; pages still counts every copy; an error with a path or PostScript)} print the document, one page per sheet of paper (per tile, per ink, per copy; with copiesPerSheet, a sheet holds as many copies of an artboard as fit) → {pages, format, path, bytes, warnings}; no path → {dataBase64, bytes, pages, format, warnings}. Raster effects print at the document's raster effects resolution; a PDF leaves halftone screens and flatness to the output device. A PDF or PostScript print job can stop while reading separated image plates or between output sheets. If the print job observes cancellation before file replacement, the existing output file stays intact.
````

## `file.recentFiles` — Recent Files

**UI-only** (needs the open VectorCraft window)

````text
{} → [path…] most recent first; under an automation read root, only the files inside it
````

## `file.recovery.discard` — Discard Recovered Documents

currently disabled

````text
{file?} delete a copy left behind by a crash (default: every one; copies of open documents and of running VectorCraft apps stay) → {discarded: [file…]}
````

## `file.recovery.list` — Recovery Data

currently disabled

````text
{} the recovery copies in the store → {copies: [{file ("<area>/<name>"), title, path (the document's file, if it had one), format, saved (Unix seconds or null), open (the copy of a document open here), running (kept by another VectorCraft that is running)}], location}; copies neither open nor running were left behind by a crash; under automation read roots, path is null when the document's file is outside them, and location when the recovery folder is
````

## `file.recovery.restore` — Restore Recovered Documents

currently disabled

````text
{file?} open a copy left behind by a crash (default: every one; a running VectorCraft's copies are never taken) as a new document titled "<name> [Recovered]": modified, and Save asks where to save it (suggesting its original file) → {restored: [{index, title, file, path, warnings, missingLinks, modifiedLinks, updatedLinks}], failed: [{file, error}] (damaged copies, when restoring every one; a named one fails the command)}; under automation read roots, path is null when the original file is outside them. When cancellation stops a batch after at least one copy opens, the engine result lists those copies with cancelled: true. An MCP request canceled by the client receives no reply. The copy moves to this app's area and stays until the document is saved or closed
````

## `file.recovery.save` — Save Recovery Data

currently disabled

````text
{} write a recovery copy of every modified document changed since its last copy, in this app's own area of the store (the app does this every autosaveInterval minutes while autosaveRecovery is on; documents of more than 20000 objects are skipped while recoveryOffForComplex is on). Images are stored apart, each once while unchanged. A copy goes when its document is saved, reverted or closed → {saved: [{file, title, bytes, imageBytes (images written this time)}], skipped: [{title, reason}], location} (location: the recovery folder, or browser storage on the web; null under automation read roots when the folder is outside them)
````

## `file.reveal` — Show in Folder

**UI-only** (needs the open VectorCraft window)

````text
{} show the document's file in the system file manager (desktop) → {path}
````

## `file.revert` — Revert

shortcut `F12` · currently disabled · menu: File

````text
{confirmed?: bool (the app's own: it asks first, then runs the command with it)} discard the changes: reload the saved file into the same tab (history cleared; the tab keeps its place and view; a PDF's text is read with the text choice it was opened with, until the document is saved). Saved, modified documents only; if the file can't be read the document is left as it is → {path, warnings?: the notes of reading the file, as document.open gives them, then those of the color management policies of edit.colorSettings, which apply as at document.open}. The app asks first (a confirm dialog) unless confirmed: true
````

## `file.save` — Save

````text
{…as document.save} = document.save {path?, format?, options?, svg?: {…SVG options}}: .vectorcraft, .ai (a PDF that reopens editable), .pdf, .svg or .svgz (default: the document's own path and format)
````

## `file.saveAs` — Save As…

shortcut `Cmd+Shift+S` · currently disabled · menu: File

````text
{…as document.save} {path?, format?: vectorcraft|template|pdf|svg|svgz|ai|eps (default: the path's extension, else the document's own; ait, a .ait template, is written by file.saveAsTemplate), options?, svg?, precision?, modified?} the document takes on the new path, name and format (except a template, which is always a copy) → {path, format, bytes, warnings}; no path → {dataBase64, format, name, folder?, warnings}
````

## `file.saveAsTemplate` — Save as Template…

currently disabled · menu: File

````text
{…as document.save} {path? (saved with the format's extension: one naming another format is replaced, and one is added to a name without it), format?: template (default) | ait (also when format is not given and the path ends in .ait), compress?, version?, preview?, precision?} a template that opens as a new untitled document: a native template (.vctemplate), or a PDF-compatible .ait written as a .ai file is (the .ai options and the PDF options, as document.save takes them for .ai; aiVersion 7 is an error); the document is unchanged → {path, format, bytes, warnings}; no path → {dataBase64, format, name: "<name> template.<ext>", folder: the Templates folder (preference templatesFolder), warnings}. Under automation read roots, it is refused, before any file is written, while the document links a JavaScript file outside them, as document.save refuses it
````

## `file.saveCopy` — Save a Copy…

shortcut `Cmd+Alt+S` · currently disabled · menu: File

````text
{…as document.save} {path?, format?, options?, precision?} write a copy; the document keeps its path, title and modified state → {path, format, bytes, warnings}; no path → {dataBase64, format, name: "<name> copy.<ext>", folder?, warnings}
````

## `file.saveForWeb` — Save for Web (Legacy)…

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+Shift+S`

````text
{} open Save for Web (dialog `save-for-web`: fields = the export settings under the names and values ui.inspect lists (they differ from document.exportForWeb's in places, such as format: jpeg and size: {width, height}); `preset` loads a preset, view: original|optimized|twoUp|fourUp, zoom: fit|scale, kbps, colorSelection, path (the file Save… writes; set it to save without a panel on desktop), choice: save|done; Save… remembers the settings and writes the files, Done (choice: done then OK) only remembers them); with settings = document.exportForWeb, written to path, else a picked file (the web downloads the files); both save paths scale proportionally from width, or height when width is absent → {path, files, bytes}
````

## `file.saveForWeb.browser` — Preview in Browser

**UI-only** (needs the open VectorCraft window)

````text
{…document.exportForWeb settings} write the HTML page and its images to a temporary folder and open the page in the default browser (desktop) → {path}
````

## `file.saveInBackground` — Continue in Background

**UI-only** (needs the open VectorCraft window)

````text
{} close the save progress window; the saves go on, shown in the status bar → {hidden: n}
````

## `file.showPackage` — Show Package

**UI-only** (needs the open VectorCraft window)

````text
{folder} show a package folder (file.package's folder) in the file manager → {folder}
````
