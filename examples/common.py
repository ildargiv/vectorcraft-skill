"""Shared helpers for the VectorCraft skill examples.

Every ``examples/<name>/build.py`` does::

    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from common import VectorCraft, FontBook, emit_result, new_layer, out_dir

The helpers locate ``scripts/vc.py`` whether the repository/skill sits in a project checkout or
in ``~/.config/opencode/skills/vectorcraft``, and run a private **headless** session
(``--headless``) so examples never touch a designer's open VectorCraft window.

Examples are portable across machines: ``FontBook`` resolves the preferred typefaces
(Montserrat / Inter / Bodoni) against the fonts actually installed (``text.fontList``)
and falls back to common system families with the nearest available weight, so
``document.preflight`` passes even where the preferred fonts are missing.
"""
from __future__ import annotations

import json
import os
import struct
import sys

EXAMPLES = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(EXAMPLES)


def _find_scripts() -> str:
    for cand in (
        os.environ.get("VECTORCRAFT_SCRIPTS", ""),
        os.path.join(SKILL_ROOT, "scripts"),
        os.path.expanduser("~/.config/opencode/skills/vectorcraft/scripts"),
    ):
        if cand and os.path.isfile(os.path.join(cand, "vc.py")):
            return os.path.abspath(cand)
    raise SystemExit(
        "scripts/vc.py not found. Keep examples/ next to scripts/ (skill repo layout) "
        "or set VECTORCRAFT_SCRIPTS to the scripts folder."
    )


SCRIPTS = _find_scripts()
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from vc import (  # noqa: E402,F401  (re-exported for examples)
    HEADLESS,
    LIVE,
    VectorCraft,
    VectorCraftError,
    find_cli,
)

# Preferred family -> ordered fallbacks (first installed family wins).
FONT_FALLBACKS: dict[str, tuple[str, ...]] = {
    "Montserrat": ("Montserrat", "Inter", "Arial", "Helvetica", "DejaVu Sans",
                   "Liberation Sans", "Segoe UI", "Noto Sans"),
    "Inter": ("Inter", "Montserrat", "Arial", "Helvetica", "DejaVu Sans",
              "Liberation Sans", "Segoe UI", "Noto Sans"),
    "Bodoni Bd BT": ("Bodoni Bd BT", "Bodoni MT", "Georgia", "Times New Roman",
                     "DejaVu Serif", "Liberation Serif", "Noto Serif"),
}
STYLE_LADDER = ("thin", "extralight", "ultralight", "light", "regular", "normal", "book",
                "medium", "semibold", "demibold", "bold", "extrabold", "heavy", "black")


def _style_rank(style_name: str) -> int:
    s = style_name.lower().replace(" ", "").replace("-", "").replace("_", "")
    for i, name in enumerate(STYLE_LADDER):
        if s == name:
            return i
    for i, name in enumerate(STYLE_LADDER):
        if name in s or s in name:
            return i
    return STYLE_LADDER.index("regular")


class FontBook:
    """Resolve preferred font families/styles against the fonts installed on this machine."""

    def __init__(self, vc: VectorCraft):
        self.vc = vc
        data = vc.run("text.fontList") or {}
        self.families = [f for f in (data.get("families") or []) if isinstance(f, str)]
        self._by_lower = {f.lower(): f for f in self.families}
        self._styles: dict[str, list[str]] = {}
        self._resolved: dict[str, str] = {}

    def family(self, preferred: str) -> str:
        """Installed family for `preferred` (exact, fallback chain, case-insensitive)."""
        if preferred in self._resolved:
            return self._resolved[preferred]
        chain = FONT_FALLBACKS.get(preferred, (preferred,))
        chosen = None
        for cand in chain:
            if cand in self.families:
                chosen = cand
                break
            if cand.lower() in self._by_lower:
                chosen = self._by_lower[cand.lower()]
                break
        if chosen is None:
            raise VectorCraftError(
                f"no usable font for {preferred!r}; install one of: {', '.join(chain)} "
                f"(query text.fontList for installed families)"
            )
        self._resolved[preferred] = chosen
        return chosen

    def styles(self, family: str) -> list[str]:
        if family not in self._styles:
            data = self.vc.run("text.fontList", {"family": family}) or {}
            styles = [s for s in (data.get("styles") or []) if isinstance(s, str)]
            self._styles[family] = styles or ["Regular"]
        return self._styles[family]

    def style(self, family: str, wanted: str) -> str:
        """Nearest installed style for `wanted` (exact or closest weight on the ladder)."""
        styles = self.styles(family)
        for s in styles:
            if s.lower() == wanted.lower():
                return s
        target = _style_rank(wanted)
        return min(styles, key=lambda s: abs(_style_rank(s) - target))

    def set_style(self, obj, family: str, style: str | None = None, **params):
        """text.setStyle on an object/id with the style resolved for `family`."""
        oid = obj["id"] if isinstance(obj, dict) else obj
        args: dict = {"ids": [oid], **params}
        if style:
            args["style"] = self.style(family, style)
        return self.vc.run("text.setStyle", args)

    def text(self, text: str, x: float, y: float, family: str, style: str | None = None,
             tracking: float | None = None, leading: float | None = None, **kwargs):
        """vc.text with an installed family + nearest style/tracking applied via text.setStyle."""
        resolved = self.family(family)
        obj = self.vc.text(text, x, y, font=resolved, **kwargs)
        params: dict = {}
        if style:
            params["style"] = self.style(resolved, style)
        if tracking is not None:
            params["tracking"] = tracking
        if leading is not None:
            params["leading"] = leading
        if params:
            self.vc.run("text.setStyle", {"ids": [obj["id"]], **params})
        return obj


def out_dir(example: str, *parts: str) -> str:
    """Create and return ``examples/<example>/out/<parts…>``."""
    d = os.path.join(EXAMPLES, example, "out", *parts)
    os.makedirs(d, exist_ok=True)
    return d


def out_path(example: str, filename: str) -> str:
    return os.path.join(out_dir(example), filename)


def new_layer(vc: VectorCraft, name: str, top: bool = True) -> int:
    """Add a layer and make it current, so following art lands on it (returns its id)."""
    lay = vc.run("layer.new", {"name": name, "top": top})
    vc.run("layer.setCurrent", {"id": lay["id"]})
    return lay["id"]


def text_style(vc: VectorCraft, obj: dict | int, **style):
    """text.setStyle for an object returned by vc.text() (or an id)."""
    oid = obj["id"] if isinstance(obj, dict) else obj
    return vc.run("text.setStyle", {"ids": [oid], **style})


def png_size(data: bytes) -> tuple[int, int]:
    """(width, height) from PNG bytes; raises ValueError if not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    w, h = struct.unpack(">II", data[16:24])
    return int(w), int(h)


def bounds_of(vc: VectorCraft, ids: list[int]) -> dict[int, dict]:
    """{object id: bounds} for the given ids via doc_inspect."""
    nodes = vc.inspect(ids=list(ids)).get("nodes", [])
    return {n["id"]: n["bounds"] for n in nodes if "bounds" in n}


def emit_result(out: str, pre: dict, files: dict[str, str], **extra) -> dict:
    """Print a machine-readable build summary (used by tests) and return it."""
    checks = [{"kind": c.get("kind"), "status": c.get("status")} for c in pre.get("checks", [])]
    findings = [f for f in pre.get("findings", []) if f.get("severity", "error") != "info"]
    result = {"out": out, "checks": checks, "findings": findings, "files": files, **extra}
    print("RESULT_JSON:" + json.dumps(result, ensure_ascii=True))
    return result
