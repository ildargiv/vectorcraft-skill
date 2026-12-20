# `connector` — 2 commands

[← command index](../commands-index.md)

## `connector.create` — Smart Connector

currently disabled · menu: Object

````text
{start: [x, y] | {object, port}, end: [x, y] | {object, port}, route?: straight|curved|elbow, arrow?: bool} draws a connector between free points or ports (top, right, bottom, left, center) on editable shapes and symbols. The path follows the bound objects until an endpoint is moved directly or its object is removed → {id}
````

## `connector.get` — Smart Connector Info

currently disabled

````text
{id} reports a connector's route, endpoints and attached ports → {id, route, start, end, points}
````
