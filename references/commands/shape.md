# `shape` — 14 commands

[← command index](../commands-index.md)

## `shape.arc` — Arc

currently disabled

````text
{x1, y1, x2, y2, baseAlong?: x|y (default x; at a positive slope an x arc leaves (x1, y1) along x and a y arc along y, a negative slope swaps them and 0 is a straight chord), closed?, fillArc?, slope?: −100…100 (default 100), rotation?: deg clockwise about (x1, y1), easeEnds?: bool (default: prefs easeArcEnds)} or {x, y, lengthX, lengthY, reference?: 0–8 (default 0), baseAlong?: x|y (either case; default x), slope?: −100…100 (default 50), closed?, fillArc?, rotation?: deg clockwise about the reference point (x, y), easeEnds?: bool (default: prefs easeArcEnds)} (0: upright); easeEnds true draws an open arc whose slope is between 0 and ±100 as the quarter ellipse of slope ±100 blended with its straight chord, the chord weighted by 1 − |slope|/100, so each end leaves partly along the chord; a reference or baseAlong given as anything else (null included) or a slope outside its range is an error and draws nothing → {id}
````

## `shape.circleThroughPoints` — Circle Through Points

currently disabled

````text
{points?: [[x, y], [x, y]] or [[x, y], [x, y], [x, y]] (two: the ends of a diameter; left out: the two or three selected anchor points, where a path selected whole counts all its anchors and selected segments' ends do not count), center?: [x, y] (the circle's center; `points` then holds the one point its edge passes through, [[x, y]]), diameter?: length (the circle of that diameter from the one point in `points`, or around `center` without `points`), radius?: length (around `center`, without `points`), angle?: deg counterclockwise (with diameter or radius: the direction from that point or from the center to the circle's other point, default 0, to the right), anchors?: "standard"|"points" (default standard: four anchors at 0°, 90°, 180° and 270°; points: an anchor at each point and more between them so that no curve turns more than a quarter)} → {id, cx, cy, radius}: a circle with the current paint whose edge passes through the points, not pixel-aligned even while Align New Objects to Pixel Grid is on; two points that are the same, a point on `center`, three on one line, a diameter or radius of 0 or less, both of them, an angle without one, a radius without `center`, a circle reaching past the canvas, or one too small for its edges to differ at its coordinates are an error, and nothing is drawn
````

## `shape.curvatureCircle` — Curvature Circle

currently disabled

````text
{id, subpath?=0, segment, t: 0..1, convex?=false, constantRadius?=true, anchors?: "standard"|"touch" (default standard: a live ellipse with four anchors at 0°, 90°, 180° and 270°; touch: a path with an anchor where the circle touches the path and one every 90° from there)} → {id, cx, cy, radius, nominal}: a circle with the current paint that touches path `id` at `t` on the segment and bends as the path bends there (its circle of curvature), on the side the path bends toward, or on the other side with convex; with constantRadius, a segment that is the usual cubic of a circular arc of 90° or less gives a circle of that arc's own radius (nominal: true), on the concave side the arc's own circle, and with constantRadius false the cubic's own curvature at `t`; not pixel-aligned even while Align New Objects to Pixel Grid is on; a straight stretch, a cusp, a corner anchor (t 0 or 1 where two segments meet at an angle of more than half a degree and the anchor is not marked smooth with both handles pulled out, or where they turn by 90° or more; segments of no length between them are passed over, and an anchor reached past one is treated as not marked smooth), a guide, or a circle reaching past the canvas is an error, and nothing is drawn
````

## `shape.editFlare` — Edit Flare

currently disabled

````text
{ids?|id?: flares (default: the selected flares), cx?, cy? (the center, where it is drawn now), x2?, y2? (the rings' end point, where it is drawn now; else pathLength at direction from the center, both where it is drawn now, when either is given; else where it was), diameter?, opacity?, brightness?, growth?, fuzziness?, rays?, longest?, rayFuzziness?, rotation? (deg, turns the rays clockwise), pathLength?, rings?, largest?, direction? (as shape.flare: what is left out stays as it was)} draws each flare again in its place, moved, scaled, rotated, reflected or sheared as it has been since it was drawn, as one undo step (none when nothing changes); a flare whose parts were edited, or that is locked or hidden, is not one → {ids}
````

## `shape.ellipse` — Ellipse

currently disabled

````text
{x, y, width, height, onLayer?: layer id|null (draw normally on this layer), rotation?: deg clockwise about the centre (0: upright), anchors=4 (2–1000: smooth anchors spaced evenly by angle; any count but 4 draws a plain path, not a live ellipse)} → {id}
````

## `shape.flare` — Flare

currently disabled

````text
{cx, cy, diameter=100, opacity=50 (%), brightness=30 (%), growth=20 (%), fuzziness=50 (%), rays=15, longest=300 (%), rayFuzziness=100 (%), rotation=0 (deg, turns the rays clockwise), x2?, y2? (ring end, both or neither: one alone is an error; else pathLength at direction), pathLength=300, rings=10, largest=50 (%), direction=45 (deg counter-clockwise from 3 o'clock: where the rings run from the centre), seed?, ringSeed? (whole number below 2^53: deterministically places every ring along the path, including the first for small seed values, keeping their count and sizes)} → {id}
````

## `shape.line` — Line Segment

currently disabled

````text
{x1, y1, x2, y2, fill?: bool (Fill Line: the current fill, else none)} → {id}
````

## `shape.polarGrid` — Polar Grid

currently disabled

````text
{x, y, width, height, concentric=5, radial=5 (whole numbers; at most 999), concentricSkew=0, radialSkew=0 (−500…500 %: + crowds the ellipses toward the outside, the radial dividers clockwise of the top one), compound=false (the ellipses pair up into compound-path rings), fill=false (the current fill, else none), rotation?: deg clockwise about the centre (0: upright)} → {id}
````

## `shape.polygon` — Polygon

currently disabled

````text
{cx, cy, radius? (required unless edgeLength is given), edgeLength?: positive pt between adjacent corners (sets size instead of radius), onLayer?: layer id|null (draw normally on this layer), sides=6, rotation?: deg clockwise (0: a corner straight up)} → {id}
````

## `shape.rectangle` — Rectangle

currently disabled

````text
{x, y, width, height, onLayer?: layer id|null (draw normally on this layer), radius?: pt, rotation?: deg clockwise about the centre (0: upright)} → {id}
````

## `shape.rectangularGrid` — Rectangular Grid

currently disabled

````text
{x, y, width, height, rows=5, columns=5 (whole numbers; at most 999), rowSkew=0, columnSkew=0 (−500…500 %: + crowds the horizontal dividers toward the top, the vertical ones toward the right), frame=true (the outside as one rectangle, else its four sides), fill=false (the current fill, else none), rotation?: deg clockwise about the centre (0: upright)} → {id}
````

## `shape.spiral` — Spiral

currently disabled

````text
{cx, cy, radius, decay=80 (%), segments=10, clockwise?, rotation?: deg clockwise about (cx, cy)} (0: outer end at (cx + radius, cy)) → {id}
````

## `shape.star` — Star

currently disabled

````text
{cx, cy, radius1? (required unless edgeLength is given), radius2?: pt (default: half radius1), edgeLength?: positive pt between adjacent anchors (scales both radii proportionally; with no radii, inner:outer is 1:2), onLayer?: layer id|null (draw normally on this layer), points=5, rotation?: deg clockwise (0: a point straight up)} → {id}: a live star whose points and ratio object.setLiveShape changes
````

## `shape.threePointArc` — Three-Point Arc

currently disabled

````text
{start: [x, y], end: [x, y], through?: [x, y], toward?: [x, y], at?: "start"|"end" (default "start"; only with `toward`), join?: bool (default false)} → {id, cx, cy, radius, sweep, joined?}: an open circular arc from `start` to `end` in the current stroke (black when it is none) with no fill, its ends exactly at the two points (not pixel-aligned). With `through`, the arc passes through that point, an anchor of the path; with `toward`, it leaves the end `at` names heading toward that point (its tangent there). Give exactly one of `through` and `toward`; `at` with `through` is an error. `sweep` is the arc's turn in degrees, positive clockwise on the page. With `join`, an end of the arc on an end of an editable open path (inside the isolated group in isolation mode) joins the arc to that path, which keeps its look and, when one end joins, its direction (a path in the selection comes first); with both ends on open path ends the second path joins too, or the path closes when both are its own ends. The result then has `joined: true` and `id` is the joined path (or its compound path). A `join` that is not true or false is an error. Two points that are the same, three on one line, or an arc reaching past the canvas are an error, and nothing is drawn
````
