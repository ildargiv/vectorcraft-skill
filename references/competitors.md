# Competitor study — what the best AI-design skills and MCP servers on GitHub do, and what VectorCraft's skill borrows

Research pass: December 2026. Stars are approximate and were read from the GitHub API at that moment
(unauthenticated search is rate-limited, so counts are indicative, not live). Repos are grouped by what they
actually teach.

## A · Design *skills* (how an AI should think about making visuals)

| Repo | ★ (≈) | What it is | Pros worth stealing | Limits |
|---|---:|---|---|---|
| [`anthropics/skills`](https://github.com/anthropics/skills) → `canvas-design` | official | Agent Skill for posters/art in HTML/PDF | **Design-philosophy first**: write a 4–6 sentence art manifesto before touching pixels; visual-first (90 % design, only essential text); hidden conceptual reference; strict containment/margins/no overlaps; final pass is *"refine, don't add"*; multi-page option | No vector tool integration; output confined to HTML→PDF |
| [`kaankiziltug/logo-design-skill`](https://github.com/kaankiziltug/logo-design-skill) | ~9.7k | 7-phase logo design pipeline | Brief → category cliché study + word map → **8–12 one-liners** → **3 concepts in black-first SVG** → **test & refine loop ≥ 2** (audit, 16 px test, one-colour, reversed, squint, mirror, shelf, peer) → **checkpoint: show 3 concepts, recommend, STOP for user choice** → full kit (colour, lockups, board, guidelines). Optical corrections, letter/junction tests | SVG hand-coding only; no engine, no live preview loop |
| [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) | ~32.5k | Multi-candidate AI design workflow | **Multi-candidate exploration** (6 candidates → 3 directions); **92-style library with visual samples**; real images where images belong (no clip-art substitutes); frontend design depth | Web/HTML-oriented; style library is large but not tied to a vector engine |
| [`oil-oil/oil-ui`](https://github.com/oil-oil/oil-ui) | ~4.7k | UI design skill with governance | **Name the product + a concrete north star before building**; **3-direction side-by-side comparison**; visual scoring loop with real screenshots; **`DESIGN.md` governance** (palette/tokens/decisions kept alongside output) | UI/web focus; less about illustration/poster craft |
| [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | — | Design-system generator skill | 80-style taxonomy, industry reasoning rules, typography/colour/pattern catalogues; "pick a system, don't freestyle" | Huge rule tables can dilute the brief; UI-centric |
| [`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills) | ~18.5k | Agent Skills library mapped to Stitch MCP | Standard Agent Skill layout + MCP pairing; reusable, composable skill files | Bound to Google Stitch outputs |
| [`Manavarya09/design-extract`](https://github.com/Manavarya09/design-extract) / [`dembrandt/dembrandt`](https://github.com/dembrandt/dembrandt) | ~5.4k / ~4.3k | Extract design systems from live sites into `DESIGN.md` + tokens | Turning an existing visual identity into **explicit tokens** that later work must follow | Extraction only, not creation |
| [`scenario-labs/skills`](https://github.com/scenario-labs/skills) | ~5.2k | Skill collection with model routing | **Know the cost before spending** (route cheap vs expensive generation deliberately) | Not design-craft specific |
| [`jangtrinh/awesome-ai-design`](https://github.com/jangtrinh/awesome-ai-design) | ~10 | Curated list of AI design tools/MCP/skills | Good map of the ecosystem | Link list, no method |

**Takeaways that shaped this skill**: manifesto-first; explore 6 → 3 → 1; logo discipline (black-first, 16 px,
checkpoint/STOP); style directions with concrete recipes; `DESIGN.md` tokens; "refine, don't add"; looking loop.

## B · Vector / canvas MCP servers and live-design agents

| Repo | ★ (≈) | What it is | Pros worth stealing | Limits |
|---|---:|---|---|---|
| [`ahujasid/mcp-for-blender`](https://github.com/ahujasid/blender-mcp) | ~40k | Live Blender control via socket + code execution | **Two-way live app control**; `look` **visual verification** is first-class (viewport, camera, multi-angle, frames); compact scene summaries with field selection (token discipline); asset generation on demand | Blender-specific; Python code execution is a sharp tool |
| [`GLips/Figma-Context-MCP`](https://github.com/GLips/Figma-Context-MCP) | ~16.5k | Feeds Figma layout/style data to coding agents | **Simplify/translate design data** to only relevant layout & styling — less context, better results | Read-only bridge (design → code), not a drawing tool |
| [`penpot/penpot-mcp`](https://github.com/penpot/penpot-mcp) | ~539 | Official Penpot MCP via plugin bridge | Official plugin architecture; arbitrary plugin-API execution through WebSocket bridge | Needs plugin + browser session; smaller ecosystem |
| [`jgraph/drawio-mcp`](https://github.com/jgraph/drawio-mcp) | official | Several MCP integration modes for draw.io | **Four integration modes** (inline MCP App viewer, tool server, assistant plugins, project instructions); **deterministic Mermaid → editable cells** with layout algorithms | Diagram-centric |
| [`ZSeven-W/op-studio`](https://github.com/ZSeven-W/op-studio) | ~7.7k | AI-native vector design tool, Design-as-Code JSON, MCP server | **Style-guide library with fuzzy tag matching**; Design-as-Code documents (`.op` JSON); agent teams | Its own format/tool, not the designer's existing app |
| [`tonyzedginidze/svgdiagram`](https://github.com/tonyzedginidze/svgdiagram) | ~197 | Agent writes JSON against templates | **Template pick + tiny JSON → deterministic layout with real font metrics → publication-grade SVG** | Diagrams/templates only |
| [`NexusFox88/iso-topology`](https://github.com/NexusFox88/iso-topology) | ~307 | Isometric topology diagrams | **"The second edit is part of the workflow"**: preserve node ids/positions when editing, explain what changed; shared themes across layers | Narrow domain |
| [`excalidraw/excalidraw-mcp`](https://github.com/excalidraw/excalidraw-mcp) / [`yctimlin/mcp_excalidraw`](https://github.com/yctimlin/mcp_excalidraw) | ~5.7k / ~2.7k | Excalidraw MCP with live canvas | Real-time canvas sync (you watch the agent draw); programmatic canvas toolkit | Sketchy whiteboard aesthetic only |
| [`icebird1998/drawio-scientific-illustrator`](https://github.com/icebird1998/drawio-scientific-illustrator) / `scientific-illustrator` | ~1.5k / ~1k | Scientific figure agents | **Designer → Drawer → Reviewer → Corrector quality gates**; live visible canvas step-by-step | Diagram/scientific niche |
| [`aravindev/inkscape_mcp`](https://github.com/aravindev/inkscape_mcp) / `sandraschi/inkscape-mcp` | ~125 / ~117 | Inkscape MCP servers | Open-source vector editing through actions/CLI | Limited effect/typography surface |
| [`awdr74100/figwright`](https://github.com/awdr74100/figwright) | ~1.8k | Two-way Figma MCP | Agent → Figma → agent round trip | Figma-only, session-bound |
| [`alisaitteke/photoshop-mcp`](https://github.com/alisaitteke/photoshop-mcp) (118 tools) / [`zachshallbetter/adobe-mcp`](https://github.com/zachshallbetter/adobe-mcp) (1 198 tools) / [`ie3jp/illustrator-mcp-server`](https://github.com/ie3jp/illustrator-mcp-server) (63 tools) | ~1.2k / ~65 / ~282 | Adobe app MCP servers | Deep app-specific automation; script execution | **Tool overload** — dozens/hundreds of tools flood the model's context; brittle app scripting; licensing |
| [`wanshuiyin/ALIGN-Agentic-Loop-Image-GeneratioN`](https://github.com/wanshuiyin/ALIGN-Agentic-Loop-Image-GeneratioN) | ~53 | Iterative image generation loop | Iterative refinement with an **adversarial visual reviewer**; feedback-driven redraws | Raster generation, not vector |
| [`9929y/genai-mesh-gradient`](https://github.com/9929y/genai-mesh-gradient) | ~154 | Intent → constraints → feedback → editable SVG mesh gradients | **Editable output** (not a baked raster); constraint/feedback loop for gradient aesthetics | Single visual technique |
| [`SFKislev/Flue`](https://github.com/SFKislev/Flue) | ~118 | CLI control of desktop apps without MCP | Lightweight automation without an MCP server | Not design-specific |

**Takeaways**: live two-way control with visual verification (`look`) is the single most valued capability;
compact, scoped inspection beats dumping whole documents; deterministic templates beat freestyle for
diagrams; **preserve ids and explain second edits**; **fewer, well-designed tools + a searchable command
catalogue** beat a 100+ tool wall; quality-gate role separation (designer/reviewer) improves output.

## C · What this VectorCraft skill takes from each

| Idea borrowed | Source | How it lives in this skill |
|---|---|---|
| Art-direction manifesto (4–6 sentences), hidden concept, "refine, don't add" | canvas-design | [design-craft.md](design-craft.md) §1, §10; required in [workflows.md](workflows.md) W1 |
| Multi-candidate exploration 6 → 3 → 1 | huashu-design, oil-ui | [SKILL.md](../SKILL.md) open-brief protocol; W2 candidate sheet |
| Logo 7-phase pipeline, black-first, 16 px/one-colour/reversed/squint/shelf tests, checkpoint STOP | logo-design-skill | W2 in [workflows.md](workflows.md); [design-craft.md](design-craft.md) §9 |
| 3-direction comparison + north star | oil-ui | §1, W2 |
| Style library with recipes | huashu-design, ui-ux-pro-max | §6 (17 styles, each mapped to VectorCraft techniques) |
| `DESIGN.md` governance & tokens | oil-ui, design-extract, dembrandt | §11; swatches + layers + named objects |
| Live two-way app control and `look` | mcp-for-blender, excalidraw-mcp, figwright | Live window mode via plain `mcp`; UI tools (`ui_inspect`, `ui_screenshot`, `invoke_menu`, …); `render_preview` loop everywhere |
| Compact scene summaries with field selection | mcp-for-blender, Figma-Context-MCP | `doc_inspect` scoping (`depth`, `kind`, `ids`, `limit`), `document.find`/`document.node`, `summary:true` |
| Fewer tools, searchable catalogue | lesson from photoshop-mcp/adobe-mcp overload | 34 MCP tools + `command_list` filter/query/brief + generated namespace pages; no 100-tool wall |
| Deterministic template/layout recipes | svgdiagram, drawio-mcp | [cookbook.md](cookbook.md) verified snippets, `vc.py`, `command_batch`, examples |
| Second edit preserves ids; explain changes | iso-topology | W11; §10 iteration discipline; naming conventions |
| Designer/Reviewer/Corrector gates | scientific-illustrator | Rubric scoring loop (§10) + preflight/spelling/overflow checks in every workflow |
| Editable output over baked rasters | genai-mesh-gradient | Live effects stay editable; `outlineText` only at export; expand is a deliberate choice |
| Iterative adversarial visual review | ALIGN | Look → score → fix lowest criterion → re-look, before delivery |
| Cost-aware steps | scenario-labs/skills | Batch construction in one call; preview at low `max_side` while iterating, full resolution only to verify/export |

## D · Why this is (we argue) the strongest design MCP skill available

1. **A complete professional engine, not a toy canvas** — real compound paths, live effects, 24 export
   formats, CMYK/print preflight, image trace, graphs, patterns, 3D, 167 local fonts, editable `.vectorcraft`
   — and it is the *user's actual desktop app*, visible live when they want it.
2. **Two-way discoverability with a small tool surface** — 34 tools, aliases for intuitive names, plus the
   full 1 719-command catalogue searchable with `command_list {filter, query, menu, brief}` and rendered here
   as an indexed, validated reference (`commands/`).
3. **Craft, not just API** — the design-craft brain (manifesto, exploration, style recipes, typography,
   colour, logo discipline, critique rubric) is written specifically for the VectorCraft verbs, so every rule
   has a concrete way to execute.
4. **Visual verification is baked into the loop** — `render_preview` in headless and `ui_screenshot` in the
   live window; every workflow has explicit Look/Critique/Check gates (preflight, overflow, spelling,
   contrast), not just "draw and hope".
5. **Deterministic and reproducible** — every recipe in the cookbook was executed against 0.26.0; the
   reference, manifest and validation gate (`validate-docs.py`) keep docs honest against the live engine;
   `vc.py` lets scripts and CI rebuild designs without an LLM.
6. **Live or private, user's choice** — the self-healing launcher attaches to the open window when the person
   enables AI Integrations, otherwise runs a private headless session; file confinement via automation roots
   is documented and respected; no deprecated ports/tokens.
7. **Respectful iteration** — stable ids, named layers, in-place edits, change summaries; `DESIGN.md` tokens;
   the second edit is part of the workflow.

See [competitors.md](competitors.md) for the raw comparison table and [SKILL.md](../SKILL.md) for the
operating protocol that ties it together.
