# `type` — 73 commands

[← command index](../commands-index.md)

## `type.alignCenter` — Align center

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+C`

````text
{} align the selected type's paragraphs (or those the Type tool's selection touches) centred
````

## `type.alignLeft` — Align left

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+L`

````text
{} align the selected type's paragraphs (or those the Type tool's selection touches) left
````

## `type.alignRight` — Align right

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+R`

````text
{} align the selected type's paragraphs (or those the Type tool's selection touches) right
````

## `type.applyBullets` — Apply Bullets

**UI-only** (needs the open VectorCraft window)

````text
{bullet?: "dot"|"dash"|"circle"|"square"|"none"} Type › Bullets and Numbering › Apply Bullets: the selected type's paragraphs (or those the Type tool's selection touches) become a bulleted list with that bullet (text.setFormat {bullet}); without it, a list keeps its bullet and other paragraphs take the dot (text.setFormat {list: "bullet"}); "none" turns the list off
````

## `type.applyNumbers` — Apply Numbers

**UI-only** (needs the open VectorCraft window)

````text
{number?: "arabic"|"upperLetters"|"lowerLetters"|"upperRoman"|"lowerRoman"|"twoDigits"|"threeDigits"|"none"} Type › Bullets and Numbering › Apply Numbers: the selected type's paragraphs (or those the Type tool's selection touches) become a numbered list in that number style (text.setFormat {number}); without it, a numbered list keeps its style and other paragraphs are numbered 1, 2, 3 (text.setFormat {list: "number"}); "none" turns the list off
````

## `type.bold` — Bold

**UI-only** (needs the open VectorCraft window)

````text
{} the selected type (or the Type tool's selection) in its family's Bold face, or back to the regular face when it is bold; keeps italics. A family without that face is left as it is, with a message. While the Type tool edits text, Cmd+Shift+B
````

## `type.changeCase` — Change Case

currently disabled · menu: Type › Change Case

````text
{case: "upper"|"lower"|"title"|"sentence", ids?|id?} → {ids}
````

## `type.compositeFonts.export` — Export Composite Fonts

currently disabled

````text
{path?: .vccomposite file, names?: [name] (default: all), fonts?: [{name, parts}] (as type.compositeFonts.set takes them)} write the active document's composite fonts (all, or those named, any case), or the fonts given, to a file type.compositeFonts.import reads (a file over 4 MB is refused); without path the file's text comes back as data → {path, count} | {data, count}
````

## `type.compositeFonts.import` — Import Composite Fonts

currently disabled

````text
{path: .vccomposite file | data: its text | dataBase64: its bytes (at most 4 MB), apply?: bool = true} read the composite fonts a file holds (type.compositeFonts.export writes them); with apply they join the active document's, a font of the same name (any case) replaced, as one undo step, none when nothing changes; apply false only reads them → {fonts, imported: [name]}
````

## `type.compositeFonts.list` — Composite Fonts

currently disabled

````text
{} the active document's composite fonts → {fonts: [{name, parts: {kanji, kana, punctuation, symbols, roman, numerals: {font, style, size: % of the type size, baseline: % of the type size (positive raises), hScale: %, vScale: %, scaleAtCenter?: bool}}, custom?: [{name, characters, font, style, size, baseline, hScale, vScale}]}]}
````

## `type.compositeFonts.set` — Composite Fonts…

currently disabled · menu: Type

````text
{fonts: [{name, parts: {kanji: {font, style?: "Regular", size?: % 10..400 = 100, baseline?: % -100..100 = 0}, kana?, punctuation?, symbols?, roman?, numerals?: {font, style?, size?, baseline?, hScale?, vScale?: % 10..400 = 100, scaleAtCenter?: bool = false}}, custom?: [{name, characters?: string = "", font?, style?, size?, baseline?, hScale?, vScale?}]}]} replace the active document's composite fonts (Type › Composite Fonts…'s OK), as one undo step, none when nothing changes. A composite font sets each class of character in its part's font: kanji (the base: ideographs, full-width letters and digits and anything no other class takes), kana (hiragana and katakana, both widths), punctuation (East Asian and full-width punctuation, quotes and dashes), symbols (arrows, math, shapes and other symbols), roman (half-width letters, their punctuation and spaces) and numerals (the digits 0 to 9); a part left out is the kanji part. size and baseline are percent of the type's size, hScale and vScale scale kana, roman and numerals only, and scaleAtCenter (kana only) scales them from the em box's center instead of the baseline. custom lists custom character sets: each sets the characters it lists in its own font, style, size, baseline and scales (values left out are the kanji part's), ahead of their class; a character two sets list is set by the later one. A set's name is trimmed and unique in the font in any case; its characters are each listed once, at most 8192, none a control character or past U+FFFF; at most 64 sets. Names are trimmed, unique in any case, at most 255 characters, and may not name an installed font; a part's font may not be a composite font; at most 256. Type set in a composite font names it as its family (text.setStyle {font: name}), and the font menus list composite fonts first. A font taken out stays named by its type, which then shows as missing → {fonts}
````

## `type.convertListToText` — Convert to Text

**UI-only** (needs the open VectorCraft window)

````text
{} Type › Bullets and Numbering › Convert to Text: the bullets and numbers of the selected type's list paragraphs, in every frame of a threaded story (or of those the Type tool's selection touches), become characters of the text, followed by a tab, and the lists are turned off (text.convertListToText); the Type tool's anchor and caret move past the characters inserted at or before them, into the frame the caret's character moved to in threaded type
````

## `type.convertToAreaType` — Convert To Area Type

currently disabled · menu: Type

````text
{ids?|id?} point type → area type framed by its current layout bounds → {ids}
````

## `type.convertToPointType` — Convert To Point Type

currently disabled · menu: Type

````text
{ids?|id?} area type → point type; soft line wraps become line breaks, a frame of threaded text leaves its thread with the text it holds, and Dynamic Text (Block) is turned off, keeping the sizes it set → {ids}
````

## `type.createFont` — Create Font…

**UI-only** (needs the open VectorCraft window)

````text
{} opens Create Font. Import outlines from TTF or OTF into a new drawing. With a drawing open, preview text or export character artboards as TTF, OTF, WOFF, WOFF2, SVG or UFOZ.
````

## `type.createOutlines` — Create Outlines

shortcut `Cmd+Shift+O` · currently disabled · menu: Type

````text
{trimInnerStrokeLobes?: bool (default: the General preference; the value used joins the journal entry)} convert the selected text to groups of compound paths (one per glyph); on type scaled unevenly, sheared or flattened, each glyph's stroke becomes a filled path over it, shaped as the canvas strokes it; the type object's own fills and strokes (not its characters') go on paths of its whole outline, below or above the glyphs as its Characters row places them; the group keeps the object's transparency, opacity mask and effects, once; frame paint becomes a path behind the glyphs, and perspective text with stored frame paint is refused until detached; a frame of threaded text leaves its thread with the text it shows; a dimension whose label is outlined becomes a plain group of its art → {ids, warning?: a stroke outline was too complex to trim}
````

## `type.dynamicText` — Dynamic Text

currently disabled · menu: Type

````text
{ids?|id?, on?: bool, wordGap?: % of a word space 0..1000 (100), lineGap?: pt -1296..1296 (0)} turn Dynamic Text on or off for the selected type on a path and area type, or turn it on for point type (on omitted: the opposite of the first object's setting, point type counting as off, or on when a gap is given). On type on a path, the layout scales the text by one factor (every character's size, leading and baseline shift; Type on a Path Options › Spacing stays) so that it fills the span between its start and end brackets, larger or smaller, and fits it again after every edit to the text, the path or the brackets; the first character's size moves in steps of 0.1 pt within 0.1 to 1,296 pt, and at 0.1 pt text that still runs past the end bracket overflows. The stored sizes keep their proportions. On area type it is Block: each line as typed (each paragraph, and each forced line break in one; lines are not broken again) is set to the frame's width, less the inset, the gutters and the paragraph's indents, by changing its font size only: its first character's size, in steps of 0.1 pt within 0.1 to 1,296 pt, the line's other characters keeping their proportions to it, with baseline shifts following. Every character's leading is its size plus lineGap (a leading change on the text, from text.setStyle, text.setRangeStyle, type.step, a character style or Text Tweaker, sets lineGap to the new leading less the size of the first character changed), and the layout sets every paragraph with wordGap as its Desired word spacing, its Minimum or Maximum moving out to wordGap when wordGap lies outside it (the paragraphs keep their own Justification… values, which apply again when Block is off; the gaps are area type's, and are kept while Block is off; a gap with no area type in the selection, and no point type it turns into area type, is an error). The sizes are written into the characters and fitted again after every edit to the text or the frame, in the same undo step; at a size limit a line can be narrower than the frame or wrap. An empty line keeps its size. Block replaces Auto Size and Shrink Text to Fit (Area Type Options › Block is the same setting). Off, the text keeps the sizes it was drawn at. Turning it on turns point type into area type with Block on, with the default Area Type Options but the gaps (options kept from an earlier frame do not carry over): the frame is as wide (along the lines) as the widest line as typed with its paragraph's indents, so that line keeps its size and sits where it was (by its own alignment), the other lines are set to that width (when negative indents take more than that line's width, the frame is as wide as the line, and Block makes it larger), and the frame then grows in depth (down, or to the left for vertical type) to hold every fitted line, around any Text Wrap objects above it; the gaps apply to it as to area type. Point type with no line to fit (empty, or only spaces and breaks) is left as it is, and so is point type when it is turned off; a selection holding type in a thread is refused (threading type turns Dynamic Text off, keeping its drawn sizes). When nothing changes, no undo step is recorded → {on, ids, fitScale (the first object's factor; 1 when off and for area type), wordGap?, lineGap? (the first area type's; left out without area type)}
````

## `type.dynamicTextPreset` — Dynamic Text Presets

currently disabled · menu: Type › Dynamic Text Presets

````text
{preset: "circle"|"arch"|"bow", position?: "above"|"center"|"below", flip?: bool, ids?|id?} put the selected point type and type on a path on a new path of the preset's shape with Dynamic Text on, so the text is sized to fill it (see type.dynamicText). Circle: a circle as wide as the text, the text running clockwise round all of it from its bottom; Arch: an arc of a circle bulging upward over 120°, as wide as the text; Bow: the same arc bulging downward. The width is, for point type, the length on the page of the longer side of the text's bounds, and for type on a path the longer side of its path's bounds on the page (so the same preset again leaves it as it is); the new path is centered where they were, and the shape is upright on the page when the object is rotated or scaled. position (omitted: above) sets Type on a Path Options › Align to Path: above stands the type on the path (descender), center centers it on the path (center), below hangs it from the path (ascender); flip true then turns the text to the other side of its path, running the other way. Type on a Path Options › effect and spacing stay. Area type in the selection is left as it is; a selection holding type on a path in a thread is refused. When nothing changes, no undo step is recorded → {ids, fitScale (the first object's factor)}
````

## `type.fillPlaceholder` — Fill with Placeholder Text

currently disabled · menu: Type

````text
{ids?|id?} replace selected text with placeholder text (area type is filled to its frame) → {ids}
````

## `type.findFont` — Find Font…

**UI-only** (needs the open VectorCraft window)

````text
{} open the Find Font dialog (engine: text.fonts / text.replaceFont / select.font)
````

## `type.fitHeadline` — Fit Headline

currently disabled · menu: Type

````text
{ids?|id?} track the first line of area type so it fills the frame width → {ids, tracking}
````

## `type.fractionalWidths` — Fractional Widths

currently disabled

````text
{ids?|id?, on?: bool} turn Fractional Widths on or off for the selected type and every frame of its threads (on omitted: the opposite of the first object's setting). On (the default, and what a document from before it reads as), spacing between characters uses fractions of a point. Off, each character that takes any space advances by a whole number of points, at least one, so small type does not run together; a character with no width stays at none. The setting is the whole type object, not a range of characters. No undo step when every object already has the setting → {on, ids}
````

## `type.hiddenCharacters` — Show Hidden Characters

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+I`

````text
{} toggle markers for spaces, tabs, nonbreaking and fixed-width spaces, discretionary hyphens, forced line breaks, paragraph ends and story ends
````

## `type.highlightFontName` — Highlight Font Name

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+Shift+F`

````text
{} show the Character panel if it is hidden and open its font family menu, whose search field takes the keyboard focus: type to search, Enter applies the highlighted font → {field: "fontName"}. Without selected type (or text the Type tool edits) the panel shows, and the error says to select type first
````

## `type.highlightFontSize` — Highlight Font Size

**UI-only** (needs the open VectorCraft window)

````text
{} (Type › Size › Other…) show the Character panel if it is hidden and give its Font Size field the keyboard focus with its value selected (blank where the selected sizes differ): type a size and press Enter → {field: "fontSize"}. Without selected type (or text the Type tool edits) the panel shows, and the error says to select type first
````

## `type.highlightKerning` — Highlight Kerning

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+K`

````text
{} show the Character panel if it is hidden and give its Kerning field the keyboard focus with its value selected: type a value and press Enter → {field: "kerning"}. Without selected type (or text the Type tool edits) the panel shows, and the error says to select type first
````

## `type.highlightTracking` — Highlight Tracking

**UI-only** (needs the open VectorCraft window)

````text
{} show the Character panel if it is hidden and give its Tracking field the keyboard focus with its value selected: type a value and press Enter → {field: "tracking"}. Without selected type (or text the Type tool edits) the panel shows, and the error says to select type first
````

## `type.hyphenate` — Hyphenate

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+Shift+H`

````text
{} the Paragraph panel's Hyphenate checkbox: hyphenation off for the selected type's paragraphs (or those the Type tool's selection touches) when they all hyphenate, else on (text.setFormat {hyphenate}) → hyphenate
````

## `type.insert` — Insert Character

currently disabled · menu: Type

````text
{char: "bullet"|"copyright"|"ellipsis"|"paragraph"|"registered"|"section"|"trademark"|"emDash"|"enDash"|"discretionaryHyphen"|"nonBreakingHyphen"|"doubleLeftQuote"|"doubleRightQuote"|"singleLeftQuote"|"singleRightQuote"|"emSpace"|"enSpace"|"hairSpace"|"sixthSpace"|"thinSpace"|"nonBreakingSpace"|"figureSpace"|"punctuationSpace"|"thirdSpace"|"quarterSpace"|"tab"|"forcedLineBreak"|"paragraphReturn" | text: string | code: Windows Alt+0 code (0–255 in Windows-1252, a Unicode code point above: 176 → °, 151 → —) | unicode: hex code point ("00B0" or "U+00B0"), font?: font family of the inserted text (default: the font of the text it goes into; without `style`, its closest style to that text's), style?: font style of the inserted text, ids?|id?: object ids (default: the selection)} insert at the Type tool's caret, replacing its selection, while it edits text and no ids are given; otherwise append to the selected text objects. The inserted text takes the size, color and other formatting of the text it goes into, whatever `font` is. forcedLineBreak is U+2028, a new line in the same paragraph; paragraphReturn is a line feed, which starts a new paragraph → {ids, warning?: text (the font or style isn't available: the inserted text is drawn in the fallback font or the family's closest style)}
````

## `type.italic` — Italic

**UI-only** (needs the open VectorCraft window)

````text
{} the selected type (or the Type tool's selection) in its family's Italic (or Oblique) face, or back upright when it is italic; keeps the weight. A family without that face is left as it is, with a message. While the Type tool edits text, Cmd+Shift+I
````

## `type.justifyAll` — Justify all lines

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+F`

````text
{} justify every line of the selected type's paragraphs
````

## `type.justifyLeft` — Justify with last line aligned left

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+J`

````text
{} justify the selected type's paragraphs, last line aligned left
````

## `type.kinsokuSets.base` — Kinsoku Set Base

currently disabled

````text
{base: "none"|"hard"|"soft"|name of a custom set (any case), name?} the categories of a built-in or custom set, as a new set based on it starts (Type › Kinsoku Shori Settings…'s New Set): Hard and Soft list the characters they keep off a line's start and end, the East Asian comma and full stop as hanging punctuation, and the pairs Bunri-Kinshi keeps together; None lists nothing → {set: {name, cannotStart, cannotEnd, hanging, inseparable}}
````

## `type.kinsokuSets.list` — Kinsoku Sets

currently disabled

````text
{} the active document's custom Kinsoku Shori sets, and the paragraphs, paragraph styles and graphs (in the paragraph attributes they keep for their labels) using each → {sets: [{name, cannotStart: characters, cannotEnd: characters, hanging: characters, inseparable: [sequence], paragraphs, styles, graphs}]}
````

## `type.kinsokuSets.set` — Kinsoku Shori Settings…

currently disabled · menu: Type

````text
{sets: [{name, from?: the name the set had (rename), cannotStart?: characters, cannotEnd?: characters, hanging?: characters, inseparable?: [sequence of 2..16 characters]}]} replace the active document's custom Kinsoku Shori sets (Type › Kinsoku Shori Settings…'s OK), as one undo step, none when nothing changes. Cannot Start Line characters never start a line and Cannot End Line characters never end one; Hanging Punctuation characters hang outside a line's end with Burasagari; while Bunri-Kinshi is on, a line never breaks inside an inseparable sequence. cannotStart, cannotEnd and hanging keep each character once, sorted, and inseparable keeps each sequence once, sorted (a sequence may repeat a character); each category holds at most 4096 characters (the sequences count each of their characters); a control or space character fails the call, as do an unknown key and a `from` the document has no set of. Names are trimmed, unique in any case, at most 128 characters, never None, Hard or Soft; at most 256 sets. A set given the name of a set the document has (any case) and no `from` is that set. Every paragraph and paragraph style using a set takes its new characters and name; one using a set left out takes Hard. The built-in None, Hard and Soft can't be changed or deleted → {sets}
````

## `type.lineComposer` — Toggle Line Composer

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+Shift+C`

````text
{} the selected type's paragraphs (or those the Type tool's selection touches) use the Single-line Composer when they all use the Every-line Composer, else the Every-line Composer; paragraphs that all use a Standard composer keep it, any other mix takes the Middle Eastern & South Asian one (text.setFormat {composer}) → "singleLine" | "everyLine" | "standardSingleLine" | "standardEveryLine"
````

## `type.opticalMarginAlignment` — Optical Margin Alignment

currently disabled · menu: Type

````text
{ids?|id?, on?: bool} turn Optical Margin Alignment on or off for the selected type and every frame of its threads (on omitted: the opposite of the first object's setting): in every paragraph of point and area type, quotation marks, hyphens, full stops and commas at a line's start or end hang wholly outside the margin there; asterisks, tildes, ellipses, en and em dashes, colons and semicolons hang by half; and A, V, W, Y, v, w and y hang by a tenth of their advance; a left-aligned line hangs at its left margin, a right-aligned line hangs at its right margin, and centered and justified lines hang at both; Auto aligns a right-to-left line at its right; type on a path hangs at the start bracket when its line is placed there, hangs at the end bracket when the line is placed there, and hangs at both when it is centered; no undo step when every object already has the setting → {on, ids}
````

## `type.orientation.horizontal` — Horizontal

currently disabled · menu: Type › Orientation

````text
{ids?|id?} set horizontal writing for the selected type and every frame of its threads; no undo step when every object is already horizontal → {vertical, ids}
````

## `type.orientation.vertical` — Vertical

currently disabled · menu: Type › Orientation

````text
{ids?|id?} set vertical writing for the selected type and every frame of its threads; no undo step when every object is already vertical → {vertical, ids}
````

## `type.pathCenter.bottom` — Center on Bottom

currently disabled · menu: Type › Type on a Path

````text
{ids?|id?} as type.pathCenter.top, on the path's bottommost point as drawn. The type is not flipped: on the bottom of a path that runs clockwise it reads upside down until Type on a Path Options › Flip turns it → {ids, start, end} (the first object's brackets)
````

## `type.pathCenter.top` — Center on Top

currently disabled · menu: Type › Type on a Path

````text
{ids?|id?} slide the selected type on a closed path along it so that the middle of the span between its start and end brackets lands on the path's topmost point as the object is drawn (after its transform, so a rotated, scaled or skewed path is measured as it appears; on a level stretch such as a rectangle's top edge, its middle; with several separate topmost points, the middle of the shortest part of the path that holds them all), keeping the span's length (a full turn stays a full turn), and set the first paragraph's alignment to Center unless it is Center or Justify Center, so the type is centered there. Point type and area type in the selection are left as they are. Type on an open or compound path, type in a thread, and type on a path with no length or no height are refused with an error that names them, and nothing changes. When every object is already centered there, nothing changes and no undo step is recorded → {ids, start, end} (the first object's brackets)
````

## `type.pathOptions` — Type on a Path Options…

currently disabled · menu: Type › Type on a Path

````text
{ids?|id?, start?: -1000000..1 (below 0 only on an open path), end?: 0..1|null, flip?: bool, effect?: rainbow|skew|3dRibbon|stairStep|gravity, alignToPath?: ascender|descender|center|baseline, spacing?: pt} set the selected type on a path's options: start and end place its start and end brackets as fractions of the path's length (end null: the end of the path, or once round a closed path); on an open path a start below 0 starts the text that far before the path's start, and the characters whose middle falls before it are not drawn (on a closed path it is the path's start), and flip then turns the type to the other side of its path (the path runs the other way, the brackets swap ends); alignToPath runs each character's em box top (ascender), font bounding box bottom (descender), half the height of its H's top above the baseline (center) or baseline along the path, by the character's own font, size and vertical scale (vertical type: half an em either way, or none for center); none given: query → the first object's {start, end, flip: false, effect, alignToPath, spacing}
````

## `type.recentFont1` — Recent Font 1

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 1. most recently used font
````

## `type.recentFont10` — Recent Font 10

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 10. most recently used font
````

## `type.recentFont11` — Recent Font 11

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 11. most recently used font
````

## `type.recentFont12` — Recent Font 12

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 12. most recently used font
````

## `type.recentFont13` — Recent Font 13

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 13. most recently used font
````

## `type.recentFont14` — Recent Font 14

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 14. most recently used font
````

## `type.recentFont15` — Recent Font 15

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 15. most recently used font
````

## `type.recentFont2` — Recent Font 2

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 2. most recently used font
````

## `type.recentFont3` — Recent Font 3

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 3. most recently used font
````

## `type.recentFont4` — Recent Font 4

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 4. most recently used font
````

## `type.recentFont5` — Recent Font 5

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 5. most recently used font
````

## `type.recentFont6` — Recent Font 6

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 6. most recently used font
````

## `type.recentFont7` — Recent Font 7

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 7. most recently used font
````

## `type.recentFont8` — Recent Font 8

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 8. most recently used font
````

## `type.recentFont9` — Recent Font 9

**UI-only** (needs the open VectorCraft window)

````text
{} apply the 9. most recently used font
````

## `type.resetHorizontalScale` — Reset Horizontal Scale

shortcut `Cmd+Shift+X` · currently disabled

````text
{ids?: [id…]} set the horizontal scale to 100% (as the Character panel shows it, the object's own transform included) in all the text of the type objects in `ids`, else in the text the Type tool has selected (nothing at a caret), else in every selected type object, as one undo step → {ids}
````

## `type.resetTracking` — Reset Tracking and Kerning

shortcut `Cmd+Alt+Q` · currently disabled

````text
{ids?: [id…]} set tracking to 0 and clear manual kerning (kerning and kerningBefore) without changing the automatic method in all the text of the type objects in `ids`, else in the text the Type tool has selected (at a caret: only the kerning there, as type.step steps it), else in every selected type object, as one undo step → {ids}
````

## `type.retype` — Retype

currently disabled · menu: Type

````text
{fonts?: [family…], tolerance?: 0..0.05 (default 0: exact matches only; 0.03 for the letters traced from an image), threshold?: 0..255 (default 128), installed?: bool} turn the selected outlined text, and the text in selected placed images, back into live type: a selected image is traced in black and white (pixels darker than threshold are ink, a whole number), its ink parts are grouped into letters (the dot of an i, an accent, the parts of a colon, a semicolon, an equals sign, a double quotation mark, an exclamation or a question mark), specks of ink far from any letter are dropped, and each letter is matched whole against the glyphs within the tolerance, in loaded fonts, document fonts and families named in fonts (loaded on demand); the broad installed font search is for outlined shapes only; the image stays, and its matched letters become point text above it, one object per matched run of a row (an unmatched letter splits the row), filled with the mean color of its ink, with the image's opacity and blend mode, and the image leaves the selection; an image inside a selected group, an image that is not editable or is distorted, an image with its own opacity mask or effects, and an image in a clipped or masked group or layer or in a group or layer with effects are not read; letters that touch are one shape and stay in the image; selected outlined text (glyph paths and compound paths, inside groups too) becomes live type: each shape is matched against the glyphs of the fonts the app has loaded, the document's fonts and the families in fonts, the same up to uniform scale, rotation and translation; with a tolerance above 0, a shape that is no glyph exactly may nearly be one (an outline simplified, a curve split in two, contours in another order, start or direction) when its leftover distance from the glyph, relative to the shape's outline spread (the root mean square distance of its sampled outline points from their center), is at most the tolerance (VectorCraft's own measure; shapes of at most 8 contours); a compound path holding several glyphs (a word outlined as one path, at most 256 contour groups, 512 contours and 65,536 path elements, and 16,384 contours per command) is split into them (a part matching exactly also with its contours the other way round, or with only some of them so, as an o's counter alone in an even-odd compound), and becomes type only when every one of them matches; shapes none of those fonts match are then compared in the same way (the tolerance and the splitting included) with the installed fonts not loaded yet, unless installed is false (true, omitted or null: compared): their files are read smallest first, one at a time, until each such shape matches the fonts read, leaving out files over 256 MiB and the files and faces past 2 GiB read or 500,000 glyphs drawn in all, and a font whose glyphs match such a shape, or complete the glyphs of a split one with the fonts found before it, is loaded, unless its file now has another size or modification time than when it was read (then it is not found, and the next search reads the file as it is now); a plain shape (one contour of up to four straight edges, such as a rectangle) starts no such reading and matches only a font the other shapes found; a cancel stops between files; matched glyphs become point text in that font and size at the same baseline, one object per line unless lines stack into one (below), with the first glyph's fill, stroke, opacity and blend mode, in one undo step; a line of three or more exactly matched glyphs takes the spacing most of its gaps share as its tracking (pair kerning left out) when tracked type draws all of it in place, or more of it than untracked type (when untracked type also draws it, untracked type is kept if the tracking is under one unit or the tracked type would drop a gap one space wide (a b c keeps its spaces), and the tracked type otherwise), and negative tracking only when the line is opaque, Normal, with a solid fill or none and no stroke (its glyphs may overlap); lines that follow each other in paint order with the same group, paint, font, size, turn and tracking (an untracked line of one or two glyphs takes the others' tracking), each one the same leading (0.25 to 3 times the size) below the one before, and lined up at their starts, ends or centers become one area type object with that leading (Auto when Auto gives it) and left, right or center alignment, or one multi-line point type object when area type (after Text Wrap) would not draw the outlines' glyphs in their places or when checking the Text Wrap objects on the changed layers would copy more than 2,000,000 anchors, subpaths and shapes; where even that type would move a glyph, the lines before that glyph's line stay one object and the rest are joined again from that line; lines with an opacity below 100%, a blend mode other than Normal, a gradient or pattern fill or a stroke stay one object each; a line splits where its type would not draw the outlines' glyphs in their places (uneven spacing, manual kerning, font substitutions; with a tolerance, within it), and before a near-matched glyph the line's size and turn would draw further from its shape than the tolerance; a glyph must also paint the area the shape paints under its fill rule (a nonzero compound whose inner contour runs the same way as its outer one paints its center, so a ring glyph does not replace it; a counter narrower than three times the outline tolerance across in some direction, an outline too large to check, or parts of a split compound that overlap where its fill rule leaves the overlap unpainted, or that overlap at all when the compound has an opacity below 100%, a blend mode other than Normal, a gradient or pattern fill or a stroke, also keep the shape an outline); shapes that match no font, a combining mark that would start a line (a shape whose first 16 matched glyphs include another character's starts it as that character), glyphs type cannot draw as they are, and shapes with their own opacity mask stay as they are → {ids (the new type), texts (lines joined by \n), fonts: [{family, style, size, tracking (1/1000 em), leading (pt, null for Auto or one line), area (bool), score (how closely the line's least close glyph fits, 1 for exact, 0 at a leftover distance of 0.05)}], unmatched: [id…] (shapes that stayed as they are when another shape became type), imageLettersUnmatched (letters that entered matching and did not become type, excluding letters omitted by either processing limit), imagesNotRead: [id…] (selected images that were not read), truncated (outlines and image letters share a 2048-piece limit, which can stop within an image row; shapes past that or 16 nested groups, or whole rows of an image past 4,096 ink parts, were left out), installed: {read (installed faces compared), skipped (installed faces those limits left out)}}; an error, with no unmatched list, when no shape becomes type, when the only selected images are not read, when tolerance is not a number from 0 to 0.05, when threshold is not a whole number from 0 to 255, or when installed is not true, false or null
````

## `type.retypeFonts` — Find Matching Fonts

currently disabled

````text
{count?: 1..96 (default 10), installed?: bool} the fonts whose glyphs match the selected outlined text, as the Retype panel lists them: each selected shape (paths and compound paths, inside groups too) is compared with the glyphs of up to 96 loaded fonts, those of the document's live type first, by type.retype's matching (exact matches only), a font whose glyphs match the shapes only as combining marks not listed, and, unless installed is false (true, omitted or null: compared), with the installed fonts not loaded yet, within type.retype's limits on reading them (every file within them is read, and the fonts that match are loaded while the list holds fewer than 96 fonts, loaded ones included); of two versions of a font, only the version its family and style name gives is compared, the one choosing the font sets; the fonts rank by how many shapes each matches, then by the mean distance left after fitting, then by family and style name; the document does not change → {fonts: [{family, style, matched (shapes it matches)}] (the first count), shapes (shapes compared), more (more fonts match than count), truncated (shapes past the limits were left out), installed: {read, skipped} (as type.retype reports them)}; a count that is not a whole number from 1 to 96, or an installed that is not true, false or null, is an error
````

## `type.ruby` — Ruby…

currently disabled

````text
{ids?|id?, start?: byte, end?: byte, text?: reading, position?: above|below (vertical type: right|left), align?: start|center|end, size?: 1–100 (percent of the base text's size, default 50), overhang?: bool (default true), remove?: bool} set the ruby (furigana) over the selected text's bytes in `start..end` (without them: all its text): the reading over the base characters, above them in horizontal type and right of them in vertical type; `remove` takes the ruby off the range instead; no undo step when the ruby does not change (the same reading and options again, or `remove` where there is none) → {ids, ruby: [{start, end, text, position, align, sizePercent, overhang}…] (the first object's ruby)}
````

## `type.scaleTextAttributes` — Scale Text Attributes

currently disabled · menu: Type

````text
{ids?|id?} bake each selected type object's transform scale into its character sizes (leading, baseline shift and horizontal scale included), leaving rotation and position in the affine. A bake that cannot preserve a character contour is refused for that object → {ids, changed, skipped?: [{id, reason}], warning?}
````

## `type.size.decrease` — Decrease Font Size

shortcut `Cmd+Shift+,` · currently disabled

````text
{by?: steps (1)} type.step {attribute: size, by: -by}
````

## `type.size.decreaseByFive` — Decrease Font Size by Five Steps

shortcut `Cmd+Alt+Shift+,` · currently disabled

````text
{} type.step {attribute: size, by: -5}: five times the Size/Leading increment (typeSizeIncrement)
````

## `type.size.increase` — Increase Font Size

shortcut `Cmd+Shift+.` · currently disabled

````text
{by?: steps (1)} type.step {attribute: size}
````

## `type.size.increaseByFive` — Increase Font Size by Five Steps

shortcut `Cmd+Alt+Shift+.` · currently disabled

````text
{} type.step {attribute: size, by: 5}: five times the Size/Leading increment (typeSizeIncrement)
````

## `type.smartPunctuation` — Smart Punctuation…

currently disabled · menu: Type

````text
{fiLigatures?: false (ff, fi, ffi → the ligatures U+FB00, U+FB01, U+FB03), flLigatures?: false (ff, fl, ffl → U+FB00, U+FB02, U+FB04), quotes?: true (straight quotes become the Document Setup quotes), spaces?: false (two or more spaces after a period → one), dashes?: true (-- → en dash, --- → em dash), ellipsis?: true (... → …), fractions?: false (1/2, 1/4, 3/4 and the other fractions Unicode encodes as one character, with no digit, slash or decimal point next to them, → ½, ¼, ¾ …), scope?: "selection"|"document"} the selected type, or every text object with scope document or nothing selected; a ligature or a fraction is written only where the run's font has a glyph for it. Nothing to replace records no undo step → {changed: text objects changed, replaced: {fiLigatures, flLigatures, quotes, spaces, dashes, ellipses, fractions}: how many of each were replaced}
````

## `type.step` — Step Type

currently disabled

````text
{attribute: "size"|"leading"|"tracking"|"kerning"|"baselineShift", by?: steps (1; negative steps down), id?, start?: byte, end?: byte, ids?: [id…] (instead of id)} step type by the Preferences › Type increments (size and leading: typeSizeIncrement, pt; tracking and kerning: trackingIncrement, 1/1000 em; baseline shift: baselineShiftIncrement, pt), what the Type tool's Alt+arrows do (Cmd/Ctrl too: five steps; horizontal: ←/→ kerning at the caret or tracking of the selection, ↑/↓ leading, Shift+↑/↓ baseline shift; vertical: ↓/↑ with or without Shift kerning or tracking, ←/→ leading, Shift+→/← baseline shift; mixed selected text objects use the horizontal mapping). The range of `id`, else the type objects in `ids`, else the text the Type tool has selected (at a caret: kerning steps the space after the character before it, or at the start of a line (of the text, a paragraph, or after a forced line break) the space before the character after it (kerningBefore, as text.setRangeStyle), and nothing at an empty line's start; leading its paragraph), else every selected type object. On area type with Dynamic Text (Block) on, a leading change sets the frame's line gap to the new leading less the size of the first character changed, within -1296..1296 pt, as text.setStyle → {ids}
````

## `type.subscript` — Subscript

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Alt+Shift+=`

````text
{} the Character panel's Subscript button: the selected type (or the Type tool's selection, all of its text at a caret) becomes subscript, or Normal when all of it is subscript already (text.setFormat {position}) → "subscript" | "normal"
````

## `type.superscript` — Superscript

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+=`

````text
{} the Character panel's Superscript button: the selected type (or the Type tool's selection, all of its text at a caret) becomes superscript, or Normal when all of it is superscript already (text.setFormat {position}). Without selected type the keys zoom in, as Cmd+= does → "superscript" | "normal"
````

## `type.systemLayout` — System Layout

currently disabled

````text
{on?: bool} turn System Layout on or off for the document (on omitted: the opposite of the document's setting) and every text object in it. On, each character that takes any space advances by a whole number of points, at least one, so small type does not run together; a character with no width stays at none. Off (the default, and what a document from before it reads as), spacing uses fractions of a point. New point, area and path type inherits the document's setting. No undo step when the document and every text object already have the setting → {on}
````

## `type.underline` — Underline

**UI-only** (needs the open VectorCraft window) · shortcut `Cmd+Shift+U`

````text
{} the Character panel's Underline button: underline the selected type (or the Type tool's selection), or remove the underline when the text the Character panel shows is underlined (text.setFormat {underline}) → underlined
````
