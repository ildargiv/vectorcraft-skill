# `info` — 1 commands

[← command index](../commands-index.md)

## `info.readout` — Info

````text
{} → {tool: the active tool's id, width?, height?: the selection's size on the page in pt, measured square to the page even when its bounding box is rotated (the combined bounds of direct-selected anchors and whole objects in a mixed selection), measured as prefs usePreviewBounds says; left out with nothing selected, boundsApproximate?: true when measuring the bounds reaches the work limit for transformed geometry or preview effects, readout?: what the Info panel shows for the tool in use: {kind: "drag", dx, dy, distance, angle} while the Selection, Direct Selection or Group Selection tool moves the selection or the Gradient tool draws a gradient vector on the art; {kind: "scale", width, height} (percent) during a Scale tool drag; {kind: "rotate", center: [x, y], angle: deg counter-clockwise, as object.rotate takes it} and {kind: "reflect", center, angle: the axis in deg counter-clockwise from horizontal, as object.reflect takes it} during a Rotate or Reflect tool drag; {kind: "shear", center, axis: 0 for a horizontal shear and 90 for a vertical one, angle: deg, as object.shear takes it} during a Shear tool drag; {kind: "brush", brush: name|null} while the Paintbrush is the tool; left out for any other tool and between drags. Lengths are in pt, a drag's angle is in deg counter-clockwise from the x axis, and center is the center of the selection's bounding box as the drag has carried it, in document coordinates}
````
