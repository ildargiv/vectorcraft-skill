"""Logo exploration sheet — "North & Oak" specialty coffee roasters.

A 1600x1000 brand-direction board that follows the skill's logo protocol
(references/design-craft.md §9, workflows.md W2):

  1. three concepts, drawn **black on white** on identical cards (no colour to hide weak shapes);
  2. each concept labelled with its name and one-line rationale;
  3. the chosen direction shown as a colour lockup on a reversed (dark green) band, with the
     palette tokens spelled out.

    python examples/logo-sheet/build.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import FontBook, VectorCraft, emit_result, new_layer, out_dir  # noqa: E402

OUT = out_dir("logo-sheet")

W, H = 1600, 1000

# ------------------------------------------------------------------ design tokens
PAPER, WHITE, INK = "#F5EFE6", "#FFFFFF", "#1F1B16"
GREEN, CLAY, SAND, MUTED = "#2F6B4F", "#C97B5A", "#E7D8C9", "#8A8175"
HAIR = "#DDD2C1"

GROTESK, TEXT, SERIF = "Montserrat", "Inter", "Bodoni Bd BT"


def label(fonts, text, x, y, size=16, font=TEXT, style="Regular", color=MUTED,
          tracking=0, justify=None):
    kw = {"justify": justify} if justify else {}
    return fonts.text(text, x, y, font, style=style, tracking=tracking, size=size,
                      color=color, **kw)


# ------------------------------------------------------------------ the three concepts
def summit_ring(vc, cx, cy, color, scale=1.0):
    """A — circular seal: ring + summit peak + sun dot."""
    s = scale
    vc.shape("ellipse", x=cx - 108 * s, y=cy - 108 * s, width=216 * s, height=216 * s,
             fill="none", stroke=color, strokeWidth=24 * s, name="Ring")
    vc.path(d=f"M {cx - 62 * s} {cy + 52 * s} L {cx} {cy - 44 * s} L {cx + 62 * s} {cy + 52 * s} Z",
            fill=color, stroke="none", name="Peak")
    vc.shape("ellipse", x=cx + 16 * s, y=cy - 68 * s, width=28 * s, height=28 * s,
             fill=color, stroke="none", name="Sun")


def acorn(vc, cx, cy, color, paper):
    """B — oak acorn: cap, separated body, curved stem."""
    body = (f"M {cx} {cy - 30} C {cx + 42} {cy - 26} {cx + 58} {cy + 16} {cx + 47} {cy + 60} "
            f"C {cx + 39} {cy + 94} {cx + 16} {cy + 112} {cx} {cy + 112} "
            f"C {cx - 16} {cy + 112} {cx - 39} {cy + 94} {cx - 48} {cy + 60} "
            f"C {cx - 58} {cy + 16} {cx - 42} {cy - 26} {cx} {cy - 30} Z")
    cap = (f"M {cx - 66} {cy - 28} C {cx - 66} {cy - 92} {cx + 66} {cy - 92} {cx + 66} {cy - 28} "
           f"C {cx + 42} {cy - 12} {cx - 42} {cy - 12} {cx - 66} {cy - 28} Z")
    vc.path(d=body, fill=color, stroke="none", name="Acorn body")
    vc.path(d=cap, fill=color, stroke="none", name="Acorn cap")
    # paper-coloured gap so cap and body read as two parts
    vc.path(d=f"M {cx - 60} {cy - 27} C {cx - 38} {cy - 12} {cx + 38} {cy - 12} {cx + 60} {cy - 27}",
            closed=False, fill="none", stroke=paper, strokeWidth=6, cap="round", name="Cap gap")
    vc.path(d=f"M {cx} {cy - 74} C {cx} {cy - 88} {cx + 8} {cy - 96} {cx + 14} {cy - 104}",
            closed=False, fill="none", stroke=color, strokeWidth=12, cap="round", name="Stem")


def build(out=OUT):
    with VectorCraft() as vc:
        fonts = FontBook(vc)   # resolves Montserrat / Inter / Bodoni or installed fallbacks
        vc.run("file.new", {"width": W, "height": H, "units": "Pixels", "colorMode": "rgb",
                            "rasterEffectsPpi": 150, "name": "North & Oak — logo sheet"})
        vc.run("layer.setProps", {"id": 1, "name": "01 Paper"})

        # ---------------------------------------------------------- paper + header
        vc.shape("rectangle", x=0, y=0, width=W, height=H, fill=PAPER, stroke="none", name="Paper")

        new_layer(vc, "02 Header")
        label(fonts, "IDENTITY EXPLORATION  /  01", 80, 82, size=16, font=GROTESK, style="SemiBold",
              color=MUTED, tracking=300)
        label(fonts, "North & Oak", 80, 152, size=60, font=SERIF, style="Bold", color=INK, tracking=0)
        label(fonts, "Specialty coffee roasters — three black-first directions", 1520, 146,
              size=20, font=TEXT, style="Medium", color=MUTED, tracking=0, justify="right")
        vc.shape("line", x1=80, y1=182, x2=1520, y2=182, stroke=HAIR, strokeWidth=1.5, name="Header rule")

        # ---------------------------------------------------------- concepts (black on white)
        new_layer(vc, "03 Concepts")

        card_w, card_h, card_y = 448, 420, 214
        cards = [
            (80, "A — SUMMIT RING", "Circular seal. The ridge and sun sit inside the ring."),
            (576, "B — ACORN", "The oak in the name — one bold, ownable silhouette."),
            (1072, "C — WORDMARK", "Bodoni caps between hairlines: quiet, confident."),
        ]
        for i, (cx0, title, caption) in enumerate(cards):
            card = vc.shape("rectangle", x=cx0, y=card_y, width=card_w, height=card_h,
                            fill=WHITE, stroke=HAIR, strokeWidth=1, name=f"Card {chr(65 + i)}")
            vc.effect("stylize.roundCorners", ids=[card["id"]], params={"radius": 18})
            label(fonts, title, cx0 + 32, card_y + 46, size=15, font=GROTESK, style="Bold",
                  color=INK, tracking=180)
            label(fonts, caption, cx0 + 32, card_y + 392, size=15, color=MUTED)
            vc.shape("line", x1=cx0 + 32, y1=card_y + 66, x2=cx0 + card_w - 32, y2=card_y + 66,
                     stroke="#EFE7DA", strokeWidth=1, name="Card rule")

        cy = card_y + 225

        # A · summit ring
        summit_ring(vc, 80 + 224, cy, INK)

        # B · acorn
        acorn(vc, 576 + 224, cy, INK, WHITE)

        # C · wordmark
        cx = 1072 + 224
        label(fonts, "SPECIALTY COFFEE ROASTERS", cx, cy - 92, size=12, font=GROTESK, style="Medium",
              color=INK, tracking=320, justify="center")
        vc.shape("line", x1=cx - 96, y1=cy - 70, x2=cx + 96, y2=cy - 70, stroke=INK, strokeWidth=1.2, name="Rule top")
        label(fonts, "NORTH", cx, cy + 22, size=80, font=SERIF, style="Bold", color=INK, tracking=20,
              justify="center")
        label(fonts, "& OAK", cx, cy + 102, size=80, font=SERIF, style="Bold", color=INK, tracking=20,
              justify="center")
        vc.shape("line", x1=cx - 96, y1=cy + 126, x2=cx + 96, y2=cy + 126, stroke=INK, strokeWidth=1.2,
                 name="Rule bottom")

        # ---------------------------------------------------------- chosen direction, in colour
        new_layer(vc, "04 Selected lockup")
        band = vc.shape("rectangle", x=80, y=676, width=1440, height=232, fill=GREEN, stroke="none",
                        name="Selected band")
        vc.effect("stylize.roundCorners", ids=[band["id"]], params={"radius": 28})

        label(fonts, "SELECTED DIRECTION — A, IN COLOUR", 128, 726, size=14, font=GROTESK, style="SemiBold",
              color=SAND, tracking=280)
        summit_ring(vc, 200, 800, PAPER, scale=0.42)
        # swap the sun dot to clay on the small lockup by drawing it over the paper one
        vc.shape("ellipse", x=200 + 16 * 0.42, y=800 - 68 * 0.42, width=28 * 0.42, height=28 * 0.42,
                 fill=CLAY, stroke="none", name="Sun — clay")
        label(fonts, "NORTH & OAK", 272, 800, size=56, font=GROTESK, style="ExtraBold", color=PAPER, tracking=60)
        label(fonts, "SPECIALTY COFFEE ROASTERS  ·  EST. 2026", 276, 848, size=15, font=GROTESK,
              style="Medium", color=SAND, tracking=280)

        # palette tokens
        label(fonts, "PALETTE TOKENS", 1286, 736, size=13, font=GROTESK, style="SemiBold", color=SAND, tracking=240)
        chips = [(PAPER, "#F5EFE6"), (CLAY, "#C97B5A"), (GREEN, "#2F6B4F"), (INK, "#1F1B16")]
        for i, (col, text) in enumerate(chips):
            x = 1292 + i * 58
            vc.shape("ellipse", x=x, y=774, width=36, height=36, fill=col, stroke=SAND,
                     strokeWidth=1.5, name=f"Chip {text}")
            label(fonts, text, x + 18, 838, size=11, font=TEXT, style="Regular", color=SAND, tracking=40,
                  justify="center")

        # ---------------------------------------------------------- footer
        new_layer(vc, "05 Footer")
        label(fonts, "Black-first tests — 16 px legibility, one colour, reversed, squint, mirror, shelf.",
              80, 954, size=15, color=MUTED)
        label(fonts, "Night Green #2F6B4F  ·  Clay #C97B5A  ·  Paper #F5EFE6  ·  Ink #1F1B16",
              1520, 954, size=15, font=TEXT, style="Medium", color=MUTED, tracking=20, justify="right")

        # ---------------------------------------------------------- look & deliver
        vc.preview(os.path.join(out, "preview.png"), max_side=900)
        pre = vc.run("document.preflight", {"output": "screen"})
        bad = [f for f in pre.get("findings", []) if f.get("severity", "error") != "info"]
        print("layers:", [layer["name"] for layer in vc.inspect(depth=0)["layers"]])
        print("preflight:", [(c["kind"], c["status"]) for c in pre["checks"]], "| findings:", len(bad))
        print("native:", vc.save(os.path.join(out, "north-and-oak-logo-sheet.vectorcraft"), preview=True))
        print("png:   ", vc.export(os.path.join(out, "north-and-oak-logo-sheet.png"), scale=1))
        print("svg:   ", vc.export(os.path.join(out, "north-and-oak-logo-sheet.svg"), outline_text=True))
        files = {
            "native": os.path.join(out, "north-and-oak-logo-sheet.vectorcraft"),
            "png": os.path.join(out, "north-and-oak-logo-sheet.png"),
            "svg": os.path.join(out, "north-and-oak-logo-sheet.svg"),
            "preview": os.path.join(out, "preview.png"),
        }
        result = emit_result(out, pre, files,
                             layers=[layer["name"] for layer in vc.inspect(depth=0)["layers"]],
                             fonts={f: fonts.family(f) for f in (GROTESK, TEXT, SERIF)})
    return result


if __name__ == "__main__":
    print("done ->", build())
