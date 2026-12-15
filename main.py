#!/usr/bin/env python3
"""Write one reusable AI image formula to /output/entry.txt.

The formula locks one face, one style and one light across three scenes:
paste the LOCK verbatim, change only the bracketed slots.
"""
import os

ENTRY = """INES DUARTE, 61 — LOCK verbatim; change only [slots].
FACE: long oval 1:1.34, high cheeks, deep amber eyes one eye-width apart, left brow higher, straight nose, thin mouth, sun-lined olive skin, silver-streaked black hair, widow's peak, 4mm mole under left eye.
STYLE: matte gouache, dry-brush grain, palette #173F3A #C96F2E #E8DCC3 #7A1F1F, no gloss.
LIGHT: 3200K key camera-left 45°, 3:1, cool #B9CBD6 rim right, shadow right; scene lamps glow behind, never key.
TEMPLATE: [LOCK]+[SCENE=rainy tram stop][POSE=three-quarter, chin level][WARDROBE=teal wool coat][CAMERA=50mm eye-level]; negative: beauty filter, younger, symmetry fix, extra colours.
SCENES: 1 tram stop/teal coat/ticket; 2 night ferry/rust scarf/rail; 3 dawn bakery/cream apron/tray — same mole, brow, palette, left key.
SWAP: replace FACE only; rest fits any character.
QC PASS/FAIL: mole/brow/age exact? amber eyes, 5 fingers? key left/shadow right? 4 hexes, matte grain? FAIL: reroll seed/change ONE slot, never rewrite LOCK.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
