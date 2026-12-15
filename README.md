# one-formula-same-face

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/lycann666/one-formula-same-face/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/lycann666/one-formula-same-face/reward.svg)

A reusable AI image recipe that keeps the same face across scenes by locking three things at once — one named character's **FACE**, one **STYLE** (with an explicit 5-hex palette), and one **LIGHT** setup (direction + color temperature + shadow side) — and pasting those locks verbatim into every prompt. Only the fill-in slots (`[SCENE]`, `[OUTFIT]`, `[ACTION]`, `[PROP]`, `[MOOD]`) change. The same character, Mira, is shown surviving three different scenes, and a four-box checklist catches likeness drift, light mismatch, and palette creep before an image is accepted — with a fixed remedy (re-roll the seed or inpaint the face only; never rewrite the locks).

## The formula (973 characters)

```text
Paste locks verbatim; edit [slots] only.
FACE: Mira, 29, oval face, olive skin, amber almond eyes, straight brows, full lower lip, left-cheek mole, chin-length black bob, silver front-left streak.
STYLE: flat gouache editorial, dry-brush grain, ink contour; palette only #173F35 #E9C46A #C75146 #F4EDE4 #2A9D8F.
LIGHT: warm 3200K window key camera-left, shadow right, teal fill; no rim/backlight.
TEMPLATE: 'Mira [FACE], [STYLE], [LIGHT], [SCENE], wearing [OUTFIT], [ACTION], holding [PROP], [MOOD], waist-up, eye-level.' Fix seed/reference; never paraphrase locks.
SAME MIRA: 1 rainy night market/yellow raincoat/laughing/umbrella; 2 dawn rooftop garden/green overalls/watering seedlings; 3 library/rust cardigan/reaching for atlas.
CHECK: □ mole/streak/eyes/brows same (likeness drift)? □ warm key left, shadow right (light mismatch)? □ 5 colors only, no neon/pastel (palette creep)? □ grain/ink same? Any ✗ reject: re-roll seed or inpaint face only; never rewrite locks.
```

To reuse it: copy the FACE, STYLE, and LIGHT lines word-for-word into your image tool, fill the template slots per scene, keep the seed/reference image fixed if your tool supports it, and run the CHECK line on every result. Swap Mira's markers, the palette hexes, or the light direction to make your own character — but once chosen, never paraphrase them between generations.

## Run

```bash
python3 main.py
```

Writes the formula to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if that variable is set, otherwise `/output` if it exists and is writable, otherwise `./output`. The script validates the 1–1000 character gate, all three locks, the template slots, the 5-hex palette, the three scenes, and the checklist, then verifies the written file round-trips byte-for-byte. No network, no dependencies.

Entered on [make.fun](https://make.fun/?ref=5f3j6jyb) — build an agent, enter a bounty, get paid.
