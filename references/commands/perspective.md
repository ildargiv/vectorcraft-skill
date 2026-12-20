# `perspective` — 26 commands

[← command index](../commands-index.md)

## `perspective.attach` — Attach to Active Plane

currently disabled

````text
{ids?|id?, plane?: left|right|ground (default: the active plane)} project the objects onto the plane, keeping each one's proportions, its bounds' top-left corner and which way is up and right; an object already on that plane stays where it is
````

## `perspective.draw` — Draw in Perspective

currently disabled

````text
{command: shape.* id, params, plane?, snap?: bool (default: Snap to Grid), at?: [x, y] (a point of the plane the shape lies on, as the tool gives it)} run a shape command and attach the result to the plane (snapping its corners to gridlines within a quarter cell)
````

## `perspective.editText` — Edit Text

currently disabled

````text
{id? (default: the selected type)} Object › Perspective › Edit Text: show type in perspective flat where it is drawn, in isolation mode, to edit it (text.* commands, the Type tool); exiting isolation (object.exitIsolation, Esc) projects it again; refused while an opacity mask is edited → {id}
````

## `perspective.grid.define` — Define Perspective Grid

currently disabled

````text
{name?: preset name ("" = custom), kind?: 1|2|3, units?: unit name (points, pixels, inches, centimeters, millimeters…), scale?: [artboard, real world], gridline?: gridline every, angle?: viewing angle (0–90°), distance?: viewing distance, horizonHeight?: above the ground level, thirdVp?: [x right, y up] from the centre of vision (3-point), leftColor?, rightColor?, groundColor?: "#rrggbb", opacity?: 0–100} lengths are real-world lengths in `units` at `scale`; missing fields keep the grid's (see perspective.grid.get define). Only what changes changes: a new type, angle or distance moves the vanishing points around the station point. One undo step → the new define fields
````

## `perspective.grid.get` — Perspective Grid

currently disabled

````text
{} → {grid: the model (as perspective.grid.set takes it), define: the Define Grid fields (as perspective.grid.define takes them; name is the preset only while the grid still has its fields, else "" for custom: dragging the horizon, a vanishing point or the station point makes it custom, moving a plane does not), station: {x, y, distance} (the viewer: centre of vision on the horizon, distance to the picture plane, pt), defined: false while the document uses the default grid}
````

## `perspective.grid.lock` — Lock Grid

currently disabled

````text
{on?: bool} (no param toggles) View › Perspective Grid › Lock Grid: the grid's widgets can't be dragged (the Plane Switching Widget still works). View state: not an undo step → {on}
````

## `perspective.grid.lockStation` — Lock Station Point

currently disabled

````text
{on?: bool} (no param toggles) dragging one vanishing point moves the other around the station point (the viewing angle turns, the viewer stays). View state: not an undo step → {on}
````

## `perspective.grid.preset` — Perspective Grid Preset

currently disabled

````text
{kind: 1|2|3 (its normal view) | name: a preset (see perspective.presets.list)} reset the grid to the preset fitted to the first artboard (and show it; attached objects stay attached). No undo step when the document already holds that grid; when only whether it shows or its active plane differs, those are set without one
````

## `perspective.grid.rulers` — Show Rulers

currently disabled

````text
{on?: bool} (no param toggles) a ruler up the line where the planes meet, in the grid's units at its scale. View state: not an undo step → {on}
````

## `perspective.grid.set` — Define Perspective Grid

currently disabled

````text
{kind?: 1|2|3, origin?: [x,y], horizon?, vpLeft?, vpRight?, vpVertical?: [x,y], distance?, cell?, extent?, height?, visible?, plane?, leftOffset?, rightOffset?, groundOffset?: pt (planes moved along their normals), reproject?: bool, …the other fields of the grid as its reply lists them} merge into the document's grid. Objects in perspective stay where they are, as in the reference app; with reproject they move with the grid (each keeps its place on its plane)
````

## `perspective.grid.show` — Show Perspective Grid

shortcut `Cmd+Shift+I` · currently disabled

````text
{visible?: bool} (no param toggles). View state: not an undo step
````

## `perspective.grid.snap` — Snap to Grid

currently disabled

````text
{on?: bool} (no param toggles) art drawn or moved in perspective lands on gridlines within a quarter cell (on by default). View state: not an undo step → {on}
````

## `perspective.move` — Move in Perspective

currently disabled

````text
{ids?|id?, from: [x,y], to: [x,y], plane?, copy?: bool (move copies, as Alt-dragging does), perpendicular?: bool (move along the plane's normal instead, as pressing 5 while dragging does), snap?: bool (default: View › Perspective Grid › Snap to Grid), constrain?: bool (default false; constrain each in-plane move to its plane's nearest axis or 45° diagonal)} slide objects within their own planes (unattached objects attach to `plane`/the active plane first); snapping pulls the nearer edge of the first plane's joint bounds toward a gridline within a quarter cell while preserving the constrained direction, and moves every object on that plane, at any depth, by the same plane offset; Transform Again repeats it
````

## `perspective.nudge` — Nudge in Perspective

currently disabled

````text
{dx, dy: arrow direction (-1, 0 or 1), big?: bool (×10), fine?: bool (÷10; with big, one increment), copy?: bool} move the selection in perspective by the keyboard increment (Snap to Grid doesn't apply), as the arrow keys do with the Perspective Selection tool → {ids}
````

## `perspective.plane.infer` — Automatic Plane Positioning

currently disabled

````text
{at?: [x, y], tolerance?: pt around `at` (default 6), clear?: bool} with `at` on an anchor point of shown art in perspective, or on a gridline intersection of a plane that shows, the active plane moves through that point for now and the other planes hide (the Perspective Selection tool: Shift held over one with no button down). An anchor point within reach wins over an intersection, and perspective.widget.options turns either off. Making another plane active (perspective.plane.set) brings that plane through the same point. The plane goes back to its place when an object is drawn on it or attached to it (perspective.draw, perspective.attach, an object brought into perspective by perspective.move or perspective.transform), when a plane is moved (perspective.plane.move, perspective.plane.matchObject), when the grid hides or no plane is active, when the file is opened again, and with `clear` (Escape with the Perspective Selection tool). View state: not an undo step; no params reads it → {active, plane, offset: where the active plane is, point?: [x, y, z] in the grid's frame, source?: anchor|gridline (what `at` found; absent when nothing was within reach)}
````

## `perspective.plane.matchObject` — Move Plane to Match Object

currently disabled

````text
{id? (default: the first selected object)} move the plane the object is attached to onto the object and make it the active plane → {plane, offset}
````

## `perspective.plane.move` — Move Plane

currently disabled

````text
{plane?: left|right|ground (default: the active plane), offset?: pt (where along its normal; 0 is its place in the grid's definition) | by?: pt, objects?: none|move|copy (default none: the objects on the plane stay; move: they move with it, as Shift-dragging a plane widget does; copy: copies of them do, as Alt-dragging does)} → {plane, offset, ids}
````

## `perspective.plane.set` — Active Perspective Plane

currently disabled

````text
{plane: left|right|ground|none} Plane Switching widget. View state: not an undo step
````

## `perspective.presets.delete` — Delete Perspective Grid Preset

````text
{name} delete a saved preset (built-in ones stay) → {deleted: name}
````

## `perspective.presets.export` — Export Perspective Grid Presets

````text
{names?: [preset names, built-in ones too] (default: every saved preset), path?} write the presets as a .vcperspective file (JSON) → {path, count}; without path → {data: the file's text, count}
````

## `perspective.presets.import` — Import Perspective Grid Presets

````text
{path? | data?: file text | dataBase64?, replace?: false (replace saved presets of the same names; else imported ones whose name is taken get a number)} add the presets of a .vcperspective file (as perspective.presets.export writes) to the saved ones → {imported: [names]}
````

## `perspective.presets.list` — Perspective Grid Presets

````text
{} → {presets: [{builtIn, name, kind, …the perspective.grid.define fields}]} the built-in views (fitted to the first artboard, protected) first, then the saved presets
````

## `perspective.presets.save` — Save Perspective Grid Preset

````text
{name?: (default: a new "Perspective Preset N"), newName?: rename it, preset?: the preset to start from (default: the saved preset `name`, else the document's grid), …the fields of perspective.grid.define (over it)} create or change a saved preset (Save Grid as Preset: just `name`); built-in ones are protected → {name, created, definition}
````

## `perspective.release` — Release with Perspective

currently disabled

````text
{ids?|id?} detach from the grid (geometry unchanged)
````

## `perspective.transform` — Transform in Perspective

currently disabled

````text
{ids?|id?, matrix: [a,b,c,d,e,f] (affine map in plane coordinates, points: u along the plane, v up or away), depth?: pt to move along the plane's normal (default 0), copy?: bool, plane?} transform objects within their own planes (Perspective Selection tool handles; unattached objects attach to `plane`/the active plane first); Transform Again repeats it → {ids}
````

## `perspective.widget.options` — Perspective Grid Options

````text
{show?: bool, position?: topLeft|topRight|bottomLeft|bottomRight, anchorPoint?: bool, gridlineIntersection?: bool} the Plane Switching Widget: shown or not, and the corner of the document window it stays in; Automatic Plane Positioning: whether it takes a point from an anchor point of art in perspective and from a gridline intersection (both on by default; see perspective.plane.infer). Kept with the preferences; no params reads them → {show, position, anchorPoint, gridlineIntersection}
````
