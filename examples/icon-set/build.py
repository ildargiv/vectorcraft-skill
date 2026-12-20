"""Icon set — "Home & Smart Living", eight line icons on a 24 pt grid.

Follows the skill's icon-set rules (references/design-craft.md §9, workflows.md W3):
one style only (stroke, round caps & joins), drawn on a 24x24 pt grid with a 20x20 live area
and 2 pt padding. The contact sheet draws them at 3x (72 px, 6 px stroke) so the geometry is
readable, then the same art reduces cleanly to 24 px and still reads at 16 px.

    python examples/icon-set/build.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import FontBook, VectorCraft, emit_result, new_layer, out_dir  # noqa: E402

OUT = out_dir("icon-set")

W, H = 1240, 640
K = 3.0                      # 24 pt grid drawn at 3x
STROKE = 6.0                 # 2 pt stroke at 3x

BG, CARD, INK, MUTED, ACCENT = "#F2F4EF", "#FFFFFF", "#1C2A22", "#5F7468", "#2F6B4F"
GROTESK, TEXT = "Montserrat", "Inter"


def line(vc, d, name, color=INK, **kw):
    return vc.path(d=d, fill="none", stroke=color, strokeWidth=STROKE, cap="round", join="round",
                   closed=False, name=name, **kw)


def circle(vc, cx, cy, r, name, color=INK, width=STROKE, fill="none"):
    return vc.shape("ellipse", x=cx - r, y=cy - r, width=2 * r, height=2 * r, fill=fill,
                    stroke=color, strokeWidth=width, name=name)


# ------------------------------------------------------------------ eight icons, drawn around (cx, cy)
def icon_home(vc, cx, cy):
    line(vc, f"M {cx - 30} {cy - 2} L {cx} {cy - 30} L {cx + 30} {cy - 2}", "Roof")
    line(vc, f"M {cx - 21} {cy - 8} L {cx - 21} {cy + 28} L {cx + 21} {cy + 28} L {cx + 21} {cy - 8}", "Walls")
    line(vc, f"M {cx - 7} {cy + 28} L {cx - 7} {cy + 6} L {cx + 7} {cy + 6} L {cx + 7} {cy + 28}", "Door")


def icon_search(vc, cx, cy):
    circle(vc, cx - 4, cy - 4, 18, "Lens")
    line(vc, f"M {cx + 9} {cy + 9} L {cx + 28} {cy + 28}", "Handle")


def icon_bell(vc, cx, cy):
    line(vc, f"M {cx - 22} {cy + 16} C {cx - 16} {cy + 10} {cx - 16} {cy + 2} {cx - 16} {cy - 6} "
             f"C {cx - 16} {cy - 22} {cx - 8} {cy - 30} {cx} {cy - 30} "
             f"C {cx + 8} {cy - 30} {cx + 16} {cy - 22} {cx + 16} {cy - 6} "
             f"C {cx + 16} {cy + 2} {cx + 16} {cy + 10} {cx + 22} {cy + 16} Z", "Bell")
    line(vc, f"M {cx - 8} {cy + 24} C {cx - 6} {cy + 31} {cx + 6} {cy + 31} {cx + 8} {cy + 24}", "Clapper")


def icon_heart(vc, cx, cy):
    line(vc, f"M {cx} {cy + 28} C {cx - 8} {cy + 22} {cx - 30} {cy + 8} {cx - 30} {cy - 8} "
             f"C {cx - 30} {cy - 22} {cx - 20} {cy - 30} {cx - 10} {cy - 28} "
             f"C {cx - 4} {cy - 27} {cx - 1} {cy - 23} {cx} {cy - 19} "
             f"C {cx + 1} {cy - 23} {cx + 4} {cy - 27} {cx + 10} {cy - 28} "
             f"C {cx + 20} {cy - 30} {cx + 30} {cy - 22} {cx + 30} {cy - 8} "
             f"C {cx + 30} {cy + 8} {cx + 8} {cy + 22} {cx} {cy + 28} Z", "Heart")


def icon_calendar(vc, cx, cy):
    card = vc.shape("rectangle", x=cx - 28, y=cy - 22, width=56, height=50, fill="none", stroke=INK,
                    strokeWidth=STROKE, name="Frame")
    vc.effect("stylize.roundCorners", ids=[card["id"]], params={"radius": 7})
    line(vc, f"M {cx - 28} {cy - 6} L {cx + 28} {cy - 6}", "Header line")
    line(vc, f"M {cx - 14} {cy - 30} L {cx - 14} {cy - 16}", "Ring left")
    line(vc, f"M {cx + 14} {cy - 30} L {cx + 14} {cy - 16}", "Ring right")
    for dx, dy, nm in ((-13, 8, "Day 1"), (-3, 8, "Day 2"), (7, 8, "Day 3"), (17, 8, "Day 4"),
                       (-13, 18, "Day 5"), (-3, 18, "Day 6")):
        vc.shape("ellipse", x=cx + dx - 3, y=cy + dy - 3, width=6, height=6, fill=INK, stroke="none", name=nm)


def icon_media(vc, cx, cy):
    circle(vc, cx, cy, 29, "Disc")
    vc.path(d=f"M {cx - 9} {cy - 13} L {cx + 15} {cy} L {cx - 9} {cy + 13} Z", fill=INK, stroke=INK,
            strokeWidth=3, join="round", closed=True, name="Play")


def icon_controls(vc, cx, cy):
    for i, (y, knob) in enumerate(((-18, 10), (0, -12), (18, 8))):
        line(vc, f"M {cx - 28} {cy + y} L {cx + 28} {cy + y}", f"Track {i + 1}")
        vc.shape("ellipse", x=cx + knob - 7, y=cy + y - 7, width=14, height=14, fill=BG, stroke=INK,
                 strokeWidth=STROKE, name=f"Knob {i + 1}")


def icon_eco(vc, cx, cy):
    line(vc, f"M {cx - 26} {cy + 26} C {cx - 30} {cy - 6} {cx - 6} {cy - 30} {cx + 28} {cy - 30} "
             f"C {cx + 30} {cy + 4} {cx + 6} {cy + 30} {cx - 26} {cy + 26} Z", "Leaf")
    line(vc, f"M {cx - 26} {cy + 26} C {cx - 10} {cy + 10} {cx + 6} {cy - 6} {cx + 20} {cy - 20}", "Vein")


ICONS = [
    ("01", "Home", icon_home),
    ("02", "Search", icon_search),
    ("03", "Alerts", icon_bell),
    ("04", "Favourites", icon_heart),
    ("05", "Calendar", icon_calendar),
    ("06", "Media", icon_media),
    ("07", "Controls", icon_controls),
    ("08", "Eco mode", icon_eco),
]


def centered(fonts, text, cx, y, size, font, style, color, tracking, name=None):
    return fonts.text(text, cx, y, font, style=style, tracking=tracking, size=size,
                      color=color, justify="center", name=name)


def build(out=OUT):
    with VectorCraft() as vc:
        fonts = FontBook(vc)   # resolves Montserrat / Inter or installed fallbacks
        vc.run("file.new", {"width": W, "height": H, "units": "Pixels", "colorMode": "rgb",
                            "rasterEffectsPpi": 150, "name": "Icon set — Home & Smart Living"})
        vc.run("layer.setProps", {"id": 1, "name": "01 Paper"})
        vc.shape("rectangle", x=0, y=0, width=W, height=H, fill=BG, stroke="none", name="Background")

        new_layer(vc, "02 Header")
        fonts.text("ICON SET  /  HOME & SMART LIVING", 72, 76, GROTESK, style="SemiBold",
                   tracking=300, size=15, color=ACCENT)
        fonts.text("Line icons on a 24 pt grid", 72, 130, GROTESK, style="ExtraBold",
                   tracking=-10, size=40, color=INK)
        fonts.text("24 × 24 grid  ·  2 pt stroke  ·  20 × 20 live area  ·  round caps & joins",
                   1168, 124, TEXT, style="Medium", size=16, color=MUTED, justify="right")
        vc.shape("line", x1=72, y1=158, x2=1168, y2=158, stroke="#D5DDD2", strokeWidth=1.5, name="Header rule")

        # contact sheet: 4 columns x 2 rows on one consistent optical grid
        centres_x = [209, 483, 757, 1031]
        rows = [(262, "03 Icons row 1"), (436, "04 Icons row 2")]
        for r, (cy, lname) in enumerate(rows):
            new_layer(vc, lname)
            for c, cx in enumerate(centres_x):
                idx, name, fn = ICONS[r * 4 + c]
                # selection is not needed: fn draws explicitly; name everything for later edits
                fn(vc, cx, cy)
                centered(fonts, idx, cx, cy + 62, 12, GROTESK, "SemiBold", ACCENT, 200, name=f"{idx} index")
                centered(fonts, name, cx, cy + 86, 15, GROTESK, "SemiBold", INK, 120, name=f"{idx} label")

        new_layer(vc, "05 Footer")
        fonts.text("Stroke 2 pt (6 px at 3×)  ·  live area 20 × 20  ·  padding 2 pt  ·  shared radius",
                   72, 598, TEXT, style="Regular", size=15, color=MUTED)
        fonts.text("Reduce to 24 px; test the set at 16 px against the real UI.",
                   1168, 598, TEXT, style="Medium", size=15, color=MUTED, justify="right")

        vc.preview(os.path.join(out, "preview.png"), max_side=900)
        pre = vc.run("document.preflight", {"output": "screen"})
        bad = [f for f in pre.get("findings", []) if f.get("severity", "error") != "info"]
        print("layers:", [layer["name"] for layer in vc.inspect(depth=0)["layers"]])
        print("preflight:", [(c["kind"], c["status"]) for c in pre["checks"]], "| findings:", len(bad))
        print("native:", vc.save(os.path.join(out, "home-smart-icons.vectorcraft"), preview=True))
        print("png:   ", vc.export(os.path.join(out, "home-smart-icons.png"), scale=1))
        print("svg:   ", vc.export(os.path.join(out, "home-smart-icons.svg"), outline_text=True))
        files = {
            "native": os.path.join(out, "home-smart-icons.vectorcraft"),
            "png": os.path.join(out, "home-smart-icons.png"),
            "svg": os.path.join(out, "home-smart-icons.svg"),
            "preview": os.path.join(out, "preview.png"),
        }
        result = emit_result(out, pre, files,
                             layers=[layer["name"] for layer in vc.inspect(depth=0)["layers"]],
                             fonts={f: fonts.family(f) for f in (GROTESK, TEXT)})
    return result


if __name__ == "__main__":
    print("done ->", build())
