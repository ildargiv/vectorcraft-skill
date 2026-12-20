"""Impact report — "Rooted in community", a one-page annual infographic.

Shows the editorial / data side of the skill (references/design-craft.md §7–8):
a strict 12-column-like grid, three KPI tiles, a **native VectorCraft graph**
(created with the ``create_graph`` MCP tool, then restyled through the command
layer) and a shape-built horizontal breakdown, all on one warm paper palette.

    python examples/impact-report/build.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import FontBook, VectorCraft, emit_result, new_layer, out_dir, text_style  # noqa: E402

OUT = out_dir("impact-report")

W, H = 1200, 1420

# ------------------------------------------------------------------ tokens
PAPER, CARD, INK, MUTED, HAIR = "#F3EFE4", "#FFFDF8", "#14231C", "#6B7A70", "#DDD5C3"
FOREST, DEEP, MINT, LIME, CLAY, MOSS = "#16382B", "#1E5C45", "#A9D5B8", "#C7E06B", "#D98E5F", "#7FA650"

GROTESK, TEXT = "Montserrat", "Inter"


def label(fonts, text, x, y, size=16, font=TEXT, style="Regular", color=MUTED,
          tracking=0, justify=None, name=None, leading=None):
    kw = {}
    if justify:
        kw["justify"] = justify
    if name:
        kw["name"] = name
    return fonts.text(text, x, y, font, style=style, tracking=tracking, leading=leading,
                      size=size, color=color, **kw)


def card(vc, x, y, w, h, radius=24, fill=CARD, name="Card"):
    c = vc.shape("rectangle", x=x, y=y, width=w, height=h, fill=fill, stroke=HAIR,
                 strokeWidth=1.2, name=name)
    vc.effect("stylize.roundCorners", ids=[c["id"]], params={"radius": radius})
    return c


def round_rect(vc, x, y, w, h, fill, radius=7, name="Bar", stroke="none"):
    r = vc.shape("rectangle", x=x, y=y, width=w, height=h, fill=fill, stroke=stroke, name=name)
    vc.effect("stylize.roundCorners", ids=[r["id"]], params={"radius": radius})
    return r


def seal(vc, cx, cy):
    """Concentric growth rings with a lime leaf at the centre."""
    for dia, col, sw in ((268, "#2F6650", 2.5), (216, "#3F7A61", 2.0), (160, "#5B9A80", 1.6)):
        vc.shape("ellipse", x=cx - dia / 2, y=cy - dia / 2, width=dia, height=dia,
                 fill="none", stroke=col, strokeWidth=sw, name=f"Ring {dia}")
    vc.shape("ellipse", x=cx - 58, y=cy - 58, width=116, height=116, fill=LIME, stroke="none",
             name="Leaf field")
    vc.path(d=f"M {cx - 4} {cy + 34} C {cx - 36} {cy + 6} {cx - 26} {cy - 26} {cx + 8} {cy - 38} "
             f"C {cx + 34} {cy - 10} {cx + 26} {cy + 24} {cx - 4} {cy + 34} Z",
            fill=FOREST, stroke="none", name="Leaf")
    vc.path(d=f"M {cx - 6} {cy + 36} C {cx - 2} {cy + 12} {cx + 2} {cy - 6} {cx + 4} {cy - 26}",
            closed=False, fill="none", stroke=LIME, strokeWidth=3.5, cap="round", name="Vein")
    for i, (dx, dy, r) in enumerate(((-118, -76, 5), (122, -48, 4), (-126, 62, 4), (112, 84, 6))):
        vc.shape("ellipse", x=cx + dx - r, y=cy + dy - r, width=2 * r, height=2 * r,
                 fill=CLAY if i == 3 else "#79B394", stroke="none", name=f"Seed {i + 1}")
    return


def style_graph(vc, gid, bar_colors, axis_col, legend_col):
    """Restyle a native graph's generated paths / type through command_run."""
    node = vc.inspect(ids=[gid])["nodes"][0]

    def walk(n, in_series=False):
        yield n, in_series
        child_series = in_series or n.get("kind") == "Group" and n.get("name") not in (
            "Legend", "Axes", "", None) and n["id"] != gid
        for c in n.get("children", []):
            yield from walk(c, child_series)

    bars, swatch, axis_lines, axis_text, labels = [], [], [], [], []
    for n, in_series in walk(node):
        b = n.get("bounds") or {}
        if n["kind"] == "Path":
            if in_series and n.get("fill") and n["id"] != gid:
                if b.get("width", 0) > 40 and b.get("height", 0) > 20:
                    bars.append(n["id"])
                elif b.get("width", 0) < 16 and b.get("height", 0) < 16:
                    swatch.append(n["id"])
            elif n.get("stroke") and n.get("stroke") not in ("None", "none", None):
                axis_lines.append(n["id"])
        elif n["kind"] == "Type":
            if n.get("name") in ("Hours",):
                labels.append(n["id"])
            else:
                axis_text.append(n["id"])

    # right-to-left draw order of the series: Q4 is the first bar path listed
    bars_sorted = sorted(bars, key=lambda i: vc.inspect(ids=[i])["nodes"][0]["bounds"]["x"])
    for idx, bid in enumerate(bars_sorted):
        col = bar_colors[min(idx, len(bar_colors) - 1)]
        vc.run("paint.setFill", {"ids": [bid], "color": col})
    if swatch:
        vc.run("paint.setFill", {"ids": swatch, "color": CLAY})
    if labels:
        text_style(vc, labels[0], style="SemiBold", fill=INK, size=13, tracking=60)
    if axis_text:
        vc.run("text.setStyle", {"ids": axis_text, "fill": MUTED, "size": 12})
    if axis_lines:
        vc.run("paint.setStroke", {"ids": axis_lines, "color": axis_col})
    return {"count": len(bars), "bars": bars_sorted}


def build(out=OUT):
    with VectorCraft() as vc:
        fonts = FontBook(vc)   # resolves Montserrat / Inter or installed fallbacks
        vc.run("file.new", {"width": W, "height": H, "units": "Pixels", "colorMode": "rgb",
                            "rasterEffectsPpi": 150, "name": "Rooted in community — Impact Report 2026"})
        vc.run("layer.setProps", {"id": 1, "name": "01 Paper"})
        vc.shape("rectangle", x=0, y=0, width=W, height=H, fill=PAPER, stroke="none", name="Paper")

        # ---------------------------------------------------------- hero panel
        new_layer(vc, "02 Hero")
        panel = vc.shape("rectangle", x=64, y=64, width=1072, height=356, fill=FOREST, stroke="none",
                         name="Hero panel")
        vc.effect("stylize.roundCorners", ids=[panel["id"]], params={"radius": 34})
        # faint top-right corner arcs for depth
        vc.shape("ellipse", x=822, y=102, width=280, height=280, fill="none", stroke="#1D4737",
                 strokeWidth=42, name="Halo accent")

        seal(vc, 942, 242)

        label(fonts, "IMPACT REPORT  /  2026", 112, 112, size=15, font=GROTESK, style="SemiBold",
              color=MINT, tracking=320)
        label(fonts, "Rooted in", 108, 178, size=92, font=GROTESK, style="ExtraBold", color="#F6F1E4",
              tracking=-30)
        label(fonts, "community", 108, 278, size=92, font=GROTESK, style="ExtraBold", color=LIME,
              tracking=-30)
        label(fonts, "1,840 neighbours · 48,200 hours · one greener city.", 112, 388, size=21,
              font=TEXT, style="Regular", color="#CFE3D2", tracking=10)

        # ---------------------------------------------------------- KPI tiles
        new_layer(vc, "03 Results")
        kpis = [
            ("48,200", "Volunteer hours", "+18% vs 2025", "#1E5C45", DEEP),
            ("1,840", "Trees planted", "Across 12 neighbourhoods", "#D98E5F", CLAY),
            ("96%", "Mentors returned", "Second year running", "#7FA650", FOREST),
        ]
        cw, gap, cy0, ch = 336, 32, 456, 196
        for i, (num, lab, foot, accent, numcol) in enumerate(kpis):
            x = 64 + i * (cw + gap)
            card(vc, x, cy0, cw, ch, radius=22, name=f"KPI {i + 1}")
            vc.shape("ellipse", x=x + 28, y=cy0 + 28, width=12, height=12, fill=accent,
                     stroke="none", name=f"KPI dot {i + 1}")
            label(fonts, f"0{i + 1}", x + cw - 28, cy0 + 32, size=12, font=GROTESK, style="SemiBold",
                  color="#A39B8C", tracking=220, justify="right")
            label(fonts, num, x + 28, cy0 + 68, size=62, font=GROTESK, style="ExtraBold", color=numcol,
                  tracking=-30)
            label(fonts, lab, x + 30, cy0 + 130, size=18, font=GROTESK, style="SemiBold", color=INK)
            label(fonts, foot, x + 30, cy0 + 160, size=14, font=TEXT, style="Regular", color=MUTED)

        # ---------------------------------------------------------- graph card
        new_layer(vc, "04 Graph")
        card(vc, 64, 684, 664, 552, radius=24, name="Graph card")
        label(fonts, "VOLUNTEER HOURS", 104, 728, size=13, font=GROTESK, style="SemiBold",
              color=DEEP, tracking=280)
        label(fonts, "Momentum, quarter on quarter", 104, 758, size=27, font=TEXT, style="SemiBold",
              color=INK, tracking=-10)
        label(fonts, "Hours given, 2026", 688, 764, size=14, font=TEXT, style="Medium", color=MUTED,
              justify="right")

        g = vc.call("create_graph", {
            "type": "column", "x": 110, "y": 870, "width": 572, "height": 300,
            "categories": ["Q1", "Q2", "Q3", "Q4"], "series": ["Hours"],
            "rows": [[820], [1040], [1280], [1490]],
        })
        g["bars"] = style_graph(vc, g["id"], [DEEP, "#2E7A5C", "#4E9672", LIME], "#CFC7B6", MUTED)
        # value labels ride just above each restyled bar, centred on it
        bars_info = sorted((vc.inspect(ids=[i])["nodes"][0]["bounds"] for i in g["bars"]["bars"]),
                           key=lambda b: b["x"])
        for i, (val, b) in enumerate(zip(["820", "1,040", "1,280", "1,490"], bars_info, strict=True)):
            label(fonts, val, b["x"] + b["width"] / 2, b["y"] - 9, size=13, font=GROTESK, style="Bold",
                  color=DEEP if i == len(bars_info) - 1 else MUTED, justify="center")

        vc.shape("line", x1=104, y1=1200, x2=688, y2=1200, stroke=HAIR, strokeWidth=1.2,
                 name="Card rule")
        label(fonts, "Every season grew. Q4 alone added more hours than all of Q1.", 104, 1216,
              size=15, font=TEXT, style="Regular", color=MUTED)

        # ---------------------------------------------------------- breakdown card
        new_layer(vc, "05 Breakdown")
        card(vc, 760, 684, 376, 552, radius=24, name="Breakdown card")
        label(fonts, "WHERE THE HOURS WENT", 792, 728, size=13, font=GROTESK, style="SemiBold",
              color=DEEP, tracking=260)
        label(fonts, "Four programmes", 792, 758, size=27, font=TEXT, style="SemiBold", color=INK,
              tracking=-10)

        rows = [
            ("Mentoring", 42, DEEP),
            ("Tree planting", 28, CLAY),
            ("Repair cafés", 18, MOSS),
            ("Community events", 12, "#8FA396"),
        ]
        by = 838
        bar_x, bar_w = 792, 312
        for i, (name, pct, col) in enumerate(rows):
            y = by + i * 86
            label(fonts, name, bar_x, y, size=16, font=TEXT, style="SemiBold", color=INK)
            label(fonts, f"{pct}%", bar_x + bar_w, y - 2, size=20, font=GROTESK, style="ExtraBold",
                  color=col, justify="right")
            vc.shape("rectangle", x=bar_x, y=y + 30, width=bar_w, height=14, fill="#ECE6D8",
                     stroke="none", name=f"{name} track")
            wfill = bar_w * pct / 100.0
            round_rect(vc, bar_x, y + 30, wfill, 14, col, radius=7, name=f"{name} bar")

        vc.shape("line", x1=792, y1=1186, x2=1104, y2=1186, stroke=HAIR, strokeWidth=1.2,
                 name="Breakdown rule")
        label(fonts, "48,200 h", 792, 1202, size=22, font=GROTESK, style="ExtraBold", color=INK,
              tracking=-10)
        label(fonts, "312 projects · 3,100 volunteers", 1104, 1208, size=14, font=TEXT,
              style="Regular", color=MUTED, justify="right")

        # ---------------------------------------------------------- footer
        new_layer(vc, "06 Footer")
        label(fonts, "“Thank you to everyone who showed up, week after week.”", 64, 1300, size=24,
              font=TEXT, style="Medium", color=INK, tracking=-6)
        label(fonts, "— Amara Osei, Community Director", 64, 1342, size=15, font=TEXT,
              style="Regular", color=MUTED)
        vc.shape("line", x1=64, y1=1370, x2=1136, y2=1370, stroke="#D3CBB9", strokeWidth=1.2,
                 name="Footer rule")
        label(fonts, "COMMUNITY TRUST  ·  IMPACT REPORT 2026", 64, 1382, size=12, font=GROTESK,
              style="SemiBold", color=MUTED, tracking=260)
        label(fonts, "01 / 12", 1136, 1382, size=12, font=GROTESK, style="SemiBold", color=MUTED,
              tracking=200, justify="right")

        # ---------------------------------------------------------- look & deliver
        vc.preview(os.path.join(out, "preview.png"), max_side=900)
        pre = vc.run("document.preflight", {"output": "screen"})
        bad = [f for f in pre.get("findings", []) if f.get("severity", "error") != "info"]
        print("layers:", [layer["name"] for layer in vc.inspect(depth=0)["layers"]])
        print("graph bars restyled:", g["bars"]["count"])
        print("preflight:", [(c["kind"], c["status"]) for c in pre["checks"]], "| findings:", len(bad))
        print("native:", vc.save(os.path.join(out, "rooted-in-community.vectorcraft"), preview=True))
        print("png:   ", vc.export(os.path.join(out, "rooted-in-community.png"), scale=1))
        print("svg:   ", vc.export(os.path.join(out, "rooted-in-community.svg"), outline_text=True))
        files = {
            "native": os.path.join(out, "rooted-in-community.vectorcraft"),
            "png": os.path.join(out, "rooted-in-community.png"),
            "svg": os.path.join(out, "rooted-in-community.svg"),
            "preview": os.path.join(out, "preview.png"),
        }
        result = emit_result(out, pre, files, graph_bars=g["bars"]["count"],
                             fonts={f: fonts.family(f) for f in (GROTESK, TEXT)})
    return result


if __name__ == "__main__":
    print("done ->", build())
