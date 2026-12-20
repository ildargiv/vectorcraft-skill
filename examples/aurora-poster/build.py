"""Aurora Nights — reference build for the VectorCraft skill.

A 1080x1350 festival poster built headlessly through the VectorCraft MCP server with
the dependency-free helper ``scripts/vc.py``. No LLM, no window, deterministic
(random seed fixed): run it to verify the whole toolchain and as a template for
your own scripts.

    python examples/aurora-poster/build.py

Outputs go to ``examples/aurora-poster/out/``:
    aurora-poster.vectorcraft   native layered document (with embedded preview)
    aurora-poster.png           1080x1350 export
    aurora-poster.svg           outlined text (font-independent)
    preview.png                 quick look for iteration
"""
import math
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import FontBook, VectorCraft, emit_result, new_layer, out_dir  # noqa: E402

OUT = out_dir("aurora-poster")

W, H = 1080, 1350

# ---------------------------------------------------------------- design tokens
INK = "#050817"
FIELD = "#101A4A"
VIOLET = "#2B1B55"
MINT = "#3CF2C8"
MINT_SOFT = "#7FF5DD"
MAGENTA = "#FF5DA2"
VIOLET_BRIGHT = "#7C5CFF"
CREAM = "#F7F3EA"
MIST = "#B9C2E6"

MARGIN = 76
DISPLAY = "Montserrat"


def glow_fill(color, y0, y1, peak=0.85):
    """Linear gradient that fades a hue out at top and bottom (document coords)."""
    return {
        "gradient": {
            "kind": "linear", "start": [0, y0], "end": [0, y1],
            "stops": [
                {"offset": 0, "color": color, "opacity": 0.0},
                {"offset": 0.35, "color": color, "opacity": peak},
                {"offset": 1, "color": color, "opacity": 0.0},
            ],
        }
    }


def ribbon(y0, amp, thick, x0=-100, x1=W + 100, n=6, drift=14):
    """A soft sine band as a closed polygon (top edge left->right, bottom right->left)."""
    top = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        top.append((round(x), round(y0 + math.sin(i * 1.15) * amp)))
    bottom = [(x, round(y + thick + i * drift)) for i, (x, y) in enumerate(top[::-1])]
    return "M " + " L ".join(f"{x} {y}" for x, y in top + bottom) + " Z"


def range_d(base, peaks, x0=-20, x1=W + 20):
    """A mountain range silhouette: peaks joined to a solid base."""
    pts = [[x0, base]] + peaks + [[x1, base]]
    line = "M " + " L ".join(f"{x} {y}" for x, y in pts)
    return f"{line} L {x1} {H + 20} L {x0} {H + 20} Z"


def build(out=OUT):
    os.makedirs(out, exist_ok=True)
    t0 = time.time()

    with VectorCraft() as vc:  # headless by default; mode="live" drives the open window
        fonts = FontBook(vc)   # resolves Montserrat or an installed fallback
        # ------------------------------------------------------------ document
        vc.run("file.new", {"width": W, "height": H, "units": "Pixels", "colorMode": "rgb",
                            "rasterEffectsPpi": 150, "name": "Aurora Nights"})
        vc.run("layer.setCurrent", {"id": 1})   # draw the sky on the default layer

        # ------------------------------------------------------------ layer: sky
        vc.run("layer.setProps", {"id": 1, "name": "01 Sky"})
        vc.shape(
            "rectangle", x=0, y=0, width=W, height=H, name="Sky", stroke="none",
            fill={"gradient": {"kind": "linear", "start": [0, 0], "end": [0, H], "stops": [
                {"offset": 0, "color": INK}, {"offset": 0.45, "color": FIELD},
                {"offset": 0.78, "color": VIOLET}, {"offset": 1, "color": "#3A1D4E"}]}})

        # ------------------------------------------------------------ layer: atmosphere
        new_layer(vc, "02 Atmosphere")

        # 52 stars as one atomic undo step (one batch call instead of 52 round trips)
        random.seed(7)
        stars = []
        for _ in range(52):
            x, y = random.uniform(40, W - 40), random.uniform(40, 760)
            r = random.choice([1.5, 2, 2.5, 3.2, 4])
            stars.append({"id": "draw_shape", "params": {
                "shape": "ellipse", "x": round(x - r, 1), "y": round(y - r, 1),
                "width": 2 * r, "height": 2 * r, "fill": "#ffffff", "stroke": "none",
                "opacity": round(random.uniform(35, 95))}})
        res = vc.batch(stars, atomic=True, label="Stars")
        assert res.get("failed", 0) == 0, res

        # aurora ribbons: gradient fill fading at both ends + gaussian blur (live effect)
        ribbons = [
            ("aurora-1", ribbon(360, 70, 90), MINT, 55, 34, (260, 760)),
            ("aurora-2", ribbon(430, 95, 105), VIOLET_BRIGHT, 50, 40, (260, 800)),
            ("aurora-3", ribbon(520, 60, 80), MAGENTA, 38, 30, (320, 800)),
        ]
        for name, d, color, opacity, blur, (y0, y1) in ribbons:
            band = vc.path(d=d, fill=glow_fill(color, y0, y1), stroke="none",
                           opacity=opacity, name=name)
            vc.effect("blur.gaussian", ids=[band["id"]], params={"radius": blur})

        # moon: radial alpha halo + solid disc, kept clear of the headline
        vc.shape(
            "ellipse", x=770, y=8, width=300, height=300, stroke="none", name="Moon halo",
            fill={"gradient": {"kind": "radial", "start": [920, 158], "end": [1070, 158], "stops": [
                {"offset": 0, "color": "#FFF2C9", "opacity": 0.55},
                {"offset": 0.5, "color": "#FFE6A6", "opacity": 0.16},
                {"offset": 1, "color": "#FFE6A6", "opacity": 0.0}]}})
        vc.shape("ellipse", x=850, y=88, width=140, height=140, fill="#FFF6D8",
                 stroke="none", name="Moon")

        # ------------------------------------------------------------ layer: scenery
        new_layer(vc, "03 Scenery")
        vc.path(
            d=range_d(900, [[60, 840], [190, 720], [320, 830], [450, 640], [590, 820],
                            [720, 720], [860, 850], [990, 760], [1060, 830]]),
            fill={"gradient": {"kind": "linear", "start": [0, 640], "end": [0, 1100],
                               "stops": [{"offset": 0, "color": "#303C8C"},
                                         {"offset": 1, "color": "#0D1438"}]}},
            stroke="none", name="Mountains far")
        vc.path(d=range_d(1010, [[0, 930], [140, 850], [300, 960], [420, 820], [560, 980],
                                 [690, 860], [840, 990], [960, 880], [1080, 950]]),
                fill="#0B1238", stroke="none", name="Mountains mid")
        vc.path(d=range_d(1130, [[0, 1080], [180, 990], [360, 1085], [540, 1000], [760, 1090],
                                 [900, 1010], [1080, 1070]]),
                fill="#070B22", stroke="none", name="Mountains near")
        # snow cap on the tallest far peak
        vc.path(d="M 450 640 L 505 700 L 480 692 L 462 712 L 438 690 L 412 696 Z",
                fill="#E8EEFF", stroke="none", opacity=80, name="Snow cap")
        # drifting mist between the two nearest ranges
        mist = vc.path(d=ribbon(1040, 14, 26, drift=4), fill=glow_fill(MIST, 1000, 1120, 0.5),
                       stroke="none", opacity=35, name="Valley mist")
        vc.effect("blur.gaussian", ids=[mist["id"]], params={"radius": 26})

        # ------------------------------------------------------------ layer: type
        new_layer(vc, "04 Type")

        eyebrow = fonts.text("VECTORCRAFT PRESENTS", MARGIN, 150, DISPLAY,
                             style="SemiBold", tracking=300, size=24, color=MINT_SOFT)

        title = fonts.text("AURORA", MARGIN - 8, 410, DISPLAY,
                           style="Black", tracking=-30, size=196, color=CREAM)

        deck = fonts.text("FESTIVAL OF LIGHT & SOUND", MARGIN, 478, DISPLAY,
                          style="Medium", tracking=120, size=34, color=CREAM)

        # bottom meta block on the same left spine
        vc.shape("rectangle", x=MARGIN, y=1128, width=80, height=6, fill=MINT,
                 stroke="none", name="Accent")
        dates = fonts.text("21-23 DEC 2026", MARGIN, 1190, DISPLAY,
                           style="Bold", tracking=20, size=40, color=CREAM)
        place = fonts.text("REYKJAVIK \u00b7 ICELAND", MARGIN, 1242, DISPLAY,
                           style="Medium", tracking=180, size=26, color=MIST)
        web = fonts.text("aurorafest.is", MARGIN, 1296, DISPLAY,
                         style="SemiBold", tracking=60, size=22, color=MINT_SOFT)

        # ------------------------------------------------------------ look & check
        vc.preview(os.path.join(out, "preview.png"), max_side=900)

        # bounds of every text object must sit inside the safe margins
        text_ids = [eyebrow["id"], title["id"], deck["id"], dates["id"], place["id"], web["id"]]
        nodes = vc.inspect(ids=text_ids)["nodes"]
        for n in nodes:
            b = n["bounds"]
            assert b["x"] >= MARGIN - 12 and b["x"] + b["width"] <= W - MARGIN + 12, (n["name"], b)
            assert b["y"] >= 40 and b["y"] + b["height"] <= H - 30, (n["name"], b)

        pre = vc.run("document.preflight", {"output": "screen"})
        problems = [f for f in pre.get("findings", []) if f.get("severity", "error") != "info"]
        hist = vc.inspect(depth=0)["history"]
        print("layers:", [layer["name"] for layer in vc.inspect(depth=0)["layers"]], "| history steps:", len(hist))
        print("preflight:", [(c["kind"], c["status"]) for c in pre["checks"]], "| findings:", len(problems))

        # ------------------------------------------------------------ deliver
        print("native:", vc.save(os.path.join(out, "aurora-poster.vectorcraft"), preview=True))
        print("png:   ", vc.export(os.path.join(out, "aurora-poster.png"), scale=1))
        print("svg:   ", vc.export(os.path.join(out, "aurora-poster.svg"), outline_text=True))

        files = {
            "native": os.path.join(out, "aurora-poster.vectorcraft"),
            "png": os.path.join(out, "aurora-poster.png"),
            "svg": os.path.join(out, "aurora-poster.svg"),
            "preview": os.path.join(out, "preview.png"),
        }
        result = emit_result(out, pre, files, layers=[layer["name"] for layer in vc.inspect(depth=0)["layers"]],
                             history_steps=len(hist), fonts={DISPLAY: fonts.family(DISPLAY)})

    print(f"done in {time.time() - t0:.1f}s -> {out}")
    return result


if __name__ == "__main__":
    build()
