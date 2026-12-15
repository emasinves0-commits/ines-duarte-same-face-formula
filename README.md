# Ines Duarte — Same Face Formula

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/emasinves0-commits/ines-duarte-same-face-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/emasinves0-commits/ines-duarte-same-face-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

One reusable AI image formula that locks a face, a style and a light across
three scenes. `main.py` writes the formula to `/output/entry.txt`.

The lock: Ines Duarte, 61 — long oval face (1:1.34), amber eyes one eye-width
apart, left brow higher, 4mm mole under the left eye — rendered in matte
gouache with a fixed four-hex palette under a 3200K key from camera-left.
Scene lamps may glow behind her but never become the key, so tram stop,
night ferry and dawn bakery all return the same woman in the same light.

Reuse: paste the LOCK verbatim, change only the `[SCENE]` `[POSE]`
`[WARDROBE]` `[CAMERA]` slots (each ships with a default), or replace the
FACE block alone to carry the style and light to another character. The QC
line is a pass/fail checklist over likeness, hands, light direction and
palette; on FAIL, reroll the seed or change one slot — never rewrite the LOCK.

Run: `python3 main.py` (writes `/output/entry.txt`, 996 characters).
