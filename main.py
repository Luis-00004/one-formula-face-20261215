#!/usr/bin/env python3
"""One Formula, Same Face — silhouette-first reusable character formula.

Writes the entry text to /output/entry.txt (creating the directory).
Deterministic: byte-identical output on every run.
"""
from pathlib import Path

ENTRY = """TOVA RILL,34: silhouette-first
ANCHORS (negative-space, locked): 1) Cut-out: black centre-part bob; viewer-left hair 2cm longer than right, flat shelf at jaw over left shoulder; right shorter, bare neck slope/shoulder. 2) Asym: viewer-left cheek dimple only, right smooth. 3) Ratio: eye-to-mouth=0.62x cheek width; eye-gap=1 eye width. Oval, almond eyes, flat brows, straight narrow nose, thin upper/full lower lip, olive pored skin.
LOCK: matte gouache/paper grain, ink-navy/ochre/rust/bone only; key upper-left 45°, fill 3:1, 3200K, cyan rim right, hard shadow/high contrast.
TEMPLATE: [anchors+lock]+[SCENE: tram]+[POSE: 3/4 half-smile chin level]+[WARDROBE: ochre coat]+[CAMERA: 50mm waist-up]; swap brackets only, clothes below shelf; new face=recast anchors, keep lock.
SCENES: tram/ochre coat; bakery/rust apron; night ferry/ink top - anchors/light fixed.
REJECT: dimple flip, wedge swap, ratio drift, key flip, palette creep, bad hands, grain gloss.
NEGATIVE: mirrored/symmetric/photoreal.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
