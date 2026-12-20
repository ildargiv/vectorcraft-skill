"""Shared helpers for the VectorCraft skill examples.

Every ``examples/<name>/build.py`` does::

    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from common import VectorCraft, new_layer, out_path, text_style

The helpers locate ``scripts/vc.py`` whether the repository/skill sits in a project checkout or
in ``~/.config/opencode/skills/vectorcraft``, and run a private **headless** session
(``--headless``) so examples never touch a designer's open VectorCraft window.
"""
from __future__ import annotations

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
