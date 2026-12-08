"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt (1-1000 chars per RULES.txt).
Stdlib only; paths resolved from this file, never from the working directory.
"""

from pathlib import Path

ENTRY = (
    "MILO ANIMATION FORMULA - paste the LOCK BLOCK into every scene prompt, unchanged.\n"
    "LOCK: Milo, a small ginger tabby, white chest and paws, amber eyes, pink nose, "
    "striped tail, red collar with brass bell. Wet cobblestones, teal-blue rainy night, "
    "warm amber lantern glow, volumetric light, 35mm, shallow depth of field, film grain 0.2.\n"
    "SOUND (all scenes): rain loop -18 dB, lantern hum 220 Hz sine -30 dB, no dialogue, "
    "piano in C major, 72 bpm.\n"
    "WORKFLOW: 1) Lock seed 4177 + one reference frame of Milo. 2) Generate 5 s clips, "
    "24 fps, 16:9, 1024x576. 3) Reject clips where collar, eyes or tail stripes change. "
    "4) Upscale x2, denoise 0.3. 5) Cut on rain beats, 8-frame crossfades.\n"
    "SCENES: 1) Rainy street - Milo shelters under an awning, lantern dark. "
    "2) Alley - Milo finds the lantern in a puddle reflection. "
    "3) Milo lifts the lantern; it flickers on. "
    "4) Glow spreads down the street, rain turns gold. "
    "5) Milo curls by the lantern, glow steady, rain softening. "
    "Check each scene against the LOCK."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
