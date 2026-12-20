# Live window & desktop-app control

`vectorcraft-cli mcp` has two personalities:

| Mode | How it starts | What you get |
|---|---|---|
| **Open window** | plain `vectorcraft-cli mcp` while the person has enabled AI Integrations | Every call runs in *their open VectorCraft window* — they watch art appear, and all 34 tools work, including UI-only ones. File access is confined to the **agent folders**. |
| **Headless** | `--headless`, or plain `mcp` when AI Integrations are off, or any session with `--automation-read-root`/`--automation-write-root` | A private in-process engine with a CPU renderer. No window, no UI-only tools. Full engine. File access: anywhere (plain `--headless`) or confined to the automation roots. |

This skill's launcher (`scripts/mcp-connect.py`) runs **plain `mcp`** by default, so the same OpenCode
configuration works for both. Set `VECTORCRAFT_MCP_MODE=headless` to force private sessions.

## Letting agents use the open window (the person does this once)

1. In VectorCraft: **Edit › Preferences › AI Integrations**.
2. Turn on **Let AI agents use this window** and keep **Allow Agent Control** on; click OK.
   - The window starts serving agents at once on loopback — a free port unless a **Control Port** is set.
   - It writes `agent-connection.json` (port, pid, token file reference) into its settings folder
     (`%APPDATA%\VectorCraft\` on Windows). The token never enters the MCP client config.
   - **Closed-app choice**: while agents are allowed but VectorCraft is closed, plain `mcp` follows the saved
     choice — open VectorCraft and wait (default), run headless confined to agent folders, or return an error
     asking to open the app. `--when-closed launch|headless|error` (env `VECTORCRAFT_MCP_WHEN_CLOSED`)
     overrides it for one server.
3. Turn either switch off and the window instantly stops listening and removes `agent-connection.json`;
   plain `mcp` falls back to headless.

These settings are deliberately **refused when changed from an agent/control request**; an agent cannot open
the door for itself. `prefs.agents {connectAgents?, allowAgentControl?, controlPort?, readRoot?, writeRoot?,
whenAppClosed?}` reads status (and is intended for the person's UI path — from an agent it is refused for
changes). Never attempt to change them from MCP: ask the person or point them to Preferences.

## Agent folders (live mode file confinement)

In the open window, every file an agent opens/saves stays inside the **agent folders** (set in Preferences ›
AI Integrations, default `Documents/ArtCraft/Agents/VectorCraft`; created on demand). Call:

```
agent_folders {}   → the folders where this app opens and saves files for agents
```

Save native files and export there; the user can always open them from the app afterwards.

## Starting the app

```powershell
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\.config\opencode\skills\vectorcraft\scripts\start-vectorcraft-app.ps1"
# open a document too, and wait up to 30 s for the agent channel:
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\.config\opencode\skills\vectorcraft\scripts\start-vectorcraft-app.ps1" -File .\poster.vectorcraft -WaitAgent 30
```

The script only launches `vectorcraft.exe` and reports whether `agent-connection.json` exists. It never edits
preferences.

## UI-only tools (error in headless)

| Tool | What it does |
|---|---|
| `ui_inspect` (`inspect_ui`) | Active tool & options, panels, open dialogs (the `dialog` field of the result), view (zoom/center), window, open documents, perf. |
| `ui_screenshot` (`screenshot {window:true}`) | PNG of the desktop window — main, `preferences`, or a floating panel id like `swatches`. Use `max_side` to keep it small. |
| `invoke_menu {command, params?}` | Runs any command id by menu path, including **UI-only** commands (`ui:true`, e.g. `view.fitArtboard`, `view.zoomIn`, `file.newDialog`, `window.*`). |
| `open_panel {panel}` | Opens a dock panel: `layers`, `swatches`, `stroke`, `align`, `pathfinder`, `transform`, … (ids or display labels). |
| `select_tool {tool}` | Switches the active tool as if clicked. |
| `pointer_gesture {tool?, events:[{kind:"down"\|"drag"\|"up"\|"move"\|"doubleclick"\|"tripleclick", x, y, mods?, holdMs?, …}]}` | Real mouse gestures in document coordinates (e.g. rectangle drag `down(100,100) → drag(200,150) → up(200,150)`). |
| `press_key {key, mods?}` | Key press with modifiers, e.g. `{key:"Z", mods:{cmd:true}}` (cmd = Ctrl on Windows). Headless: runs the bound shortcut/command. |
| `type_text {text}` | Types into the focused widget (text tool, dialog field). |
| `answer_dialog {action:"confirm"\|"cancel", set?:[{field, value}]}` | Fills fields of the app's open dialog, then confirms or cancels. Use after `ui_inspect` shows a dialog, or after a reply `{"pending":"saveChanges"}`. |

Non-UI tools (`command_run`, `draw_shape`, `render_preview`, `export`, …) work in **both** modes; in the live
window they simply act on the open document you see.

## Typical live session

1. `agent_folders {}` → know where you may write. `ui_inspect {}` → see the document, tool, zoom, dialogs.
2. Build with engine tools (`command_run`, `draw_shape`, `command_batch`, `apply_effect`). Because the user
   watches, batch atomic blocks with a clear `label` ("Aurora ribbons") so their Undo history reads nicely.
3. Use `render_preview` for pixel-accurate artboard checks (identical bytes in app and headless) and
   `ui_screenshot` when you need to verify UI state (dialog fields, panel, zoom-level view).
4. Use `invoke_menu {command:"view.fitArtboard"}` to frame the result for the person; `open_panel
   {panel:"layers"}` to show the named layer structure you built.
5. Dialogs: after `file.newDialog`, `file.saveAs` without a path, etc., `ui_inspect` reports the open dialog; answer
   with `answer_dialog {action:"confirm", set:[…]}`. Prefer explicit-path tools (`save_file {path}`,
   `export {path}`) to avoid dialogs.
6. `save_file {path:"<agent folder>/project.vectorcraft"}` and `export {path:"<agent folder>/project.png"}`.
   If the user wants files elsewhere, ask them to save/copy from the app.

## Explicit loopback control (deprecated — do not use for new setups)

VectorCraft 0.26 still accepts `vectorcraft.exe --control PORT --control-token-file PATH` and
`vectorcraft-cli mcp --connect 127.0.0.1:PORT` with `VECTORCRAFT_CONTROL_TOKEN_FILE` set. It prints a
deprecation notice and is slated for removal; `agent-connection.json` discovery above replaces it and needs
no port or token in the client config. This skill does not use `--connect`.

## Security & etiquette

- Only enable **Let AI agents use this window** when you intend to let agents edit the open document; the
  agent can modify it. Save checkpoints (`save_file`) before risky batches, use `undo` freely.
- Agent file access in live mode is confined to agent folders by design; do not try to circumvent it.
- Headless with `--automation-read-root` / `--automation-write-root` gives the same confinement without a
  window (the CLI refuses files outside the roots, including linked images, templates, libraries and
  exports). Use it for untrusted briefs, batch jobs or CI.
- Report clearly to the user which mode ran (live window vs headless) when it matters — e.g. "saved inside
  your agent folder" vs "saved to the path you gave".
