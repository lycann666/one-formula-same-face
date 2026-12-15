#!/usr/bin/env python3
"""Write the One Formula, Same Face entry to entry.txt.

No network, no third-party dependencies. The formula locks one named
character's face, one style, and one light setup, then reuses them
verbatim across scenes via fill-in slots.
"""

import os
from pathlib import Path

FORMULA = """Paste locks verbatim; edit [slots] only.
FACE: Mira, 29, oval face, olive skin, amber almond eyes, straight brows, full lower lip, left-cheek mole, chin-length black bob, silver front-left streak.
STYLE: flat gouache editorial, dry-brush grain, ink contour; palette only #173F35 #E9C46A #C75146 #F4EDE4 #2A9D8F.
LIGHT: warm 3200K window key camera-left, shadow right, teal fill; no rim/backlight.
TEMPLATE: 'Mira [FACE], [STYLE], [LIGHT], [SCENE], wearing [OUTFIT], [ACTION], holding [PROP], [MOOD], waist-up, eye-level.' Fix seed/reference; never paraphrase locks.
SAME MIRA: 1 rainy night market/yellow raincoat/laughing/umbrella; 2 dawn rooftop garden/green overalls/watering seedlings; 3 library/rust cardigan/reaching for atlas.
CHECK: □ mole/streak/eyes/brows same (likeness drift)? □ warm key left, shadow right (light mismatch)? □ 5 colors only, no neon/pastel (palette creep)? □ grain/ink same? Any ✗ reject: re-roll seed or inpaint face only; never rewrite locks."""


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR if set, else /output if usable, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path.cwd() / "output"


def validate(text: str) -> None:
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    # All three locks must be present and named, not implied.
    for lock in ("FACE: Mira", "STYLE: flat gouache", "LIGHT: warm 3200K"):
        assert lock in text, f"missing lock: {lock}"
    # The template must expose fill-in slots so the formula is reusable
    # without ever rewording the locks.
    for slot in ("[FACE]", "[STYLE]", "[LIGHT]", "[SCENE]", "[OUTFIT]",
                 "[ACTION]", "[PROP]", "[MOOD]"):
        assert slot in text, f"template missing slot: {slot}"
    # Palette creep is only checkable if the palette is an explicit,
    # countable set of hex colors.
    hexes = [word.strip(".;,") for word in text.split()
             if word.strip(".;,").startswith("#") and len(word.strip(".;,")) == 7]
    assert len(hexes) == 5, f"palette must lock exactly 5 hex colors, got {hexes}"
    # The same character must survive three different scenes.
    for scene in ("1 rainy night market", "2 dawn rooftop garden", "3 library"):
        assert scene in text, f"missing scene: {scene}"
    # The checklist must catch the three named failure modes and say
    # what to do on a failure, or it is decoration, not a checklist.
    for failure in ("likeness drift", "light mismatch", "palette creep"):
        assert failure in text, f"checklist missing: {failure}"
    assert "re-roll seed or inpaint face only" in text, "checklist missing remedy"


def main() -> None:
    validate(FORMULA)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"

    # Atomic write: a crashed run must never leave a half-written entry
    # behind for the harness to pick up.
    tmp_path = target_dir / "entry.txt.tmp"
    tmp_path.write_bytes(FORMULA.encode("utf-8"))
    os.replace(tmp_path, entry_path)

    # Round-trip at byte level: what landed on disk must decode as UTF-8
    # back to the formula, character for character, with no newline added.
    written = entry_path.read_bytes().decode("utf-8")
    assert written == FORMULA, "round-trip mismatch between formula and entry.txt"
    validate(written)
    print(f"wrote {entry_path} ({len(written)} characters, "
          f"{len(written.encode('utf-8'))} UTF-8 bytes)")


if __name__ == "__main__":
    main()
