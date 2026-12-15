#!/usr/bin/env python3
"""One Formula, Same Face — silhouette-first reusable character formula.

Writes the entry text to /output/entry.txt (creating the directory).
Deterministic: byte-identical output on every run.
"""
from pathlib import Path

ENTRY = """TOVA RILL, 34 - silhouette-first
ANCHORS (negative space first, never edit): 1) Cut-out: black chin bob, viewer-left wedge +2cm, flat shelf, left shoulder, bare right slope. 2) Asymmetry: dimple viewer-left cheek only, right smooth. 3) Ratio: eye-to-mouth=0.62x cheek width. Long oval, wide-set almond eyes, flat brows, narrow nose, full mouth, olive skin, centre part.
LOCK: matte gouache, paper grain, ink-navy/ochre/rust/bone only; key upper-left 3200K, cyan rim right, hard shadow, high contrast.
TEMPLATE: [anchors+lock verbatim]+[SCENE: tram]+[POSE: 3/4 half-smile, chin level]+[WARDROBE: ochre coat]+[CAMERA: 50mm waist-up]; swap brackets only, wardrobe below shelf; new face=recast anchors, keep lock.
SCENES: tram/ochre coat; bakery/rust apron; night ferry/ink top - same cut-out/dimple/ratio/light.
REJECT: dimple flips/vanishes, wedge swaps side, ratio drifts, eyes round, extra fingers, key moves right, neon/pastel creeps, grain gloss/noise.
NEGATIVE: mirrored/symmetric, photoreal.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
