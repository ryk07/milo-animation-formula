# Milo Animation Formula

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Scene-Locked: The Milo Animation Formula — the formula a studio could hand to a
model so AI animation video of Milo the Orange Cat and the Rain Lantern holds
character, sound and visual quality scene after scene, from the first rainy
street to the lantern's glow.

## How it works

`main.py` (Python stdlib only) writes the formula text to `/output/entry.txt`
(993 characters, inside the 1–1000 gate). The formula packs five parts into
one paste-ready block:

1. **LOCK BLOCK** — Milo's design, proportions and look, worded once and pasted
   unchanged into every scene prompt: small ginger tabby, white chest and
   paws, amber eyes, pink nose, striped tail, red collar with brass bell;
   wet cobblestones, teal-blue rainy night, warm amber lantern glow.
2. **SOUND LOCK** — rain loop at −18 dB, lantern hum at 220 Hz sine −30 dB,
   no dialogue, piano in C major at 72 bpm, carried through every scene.
3. **WORKFLOW** — lock seed 4177 + one reference frame; 5 s clips at 24 fps,
   16:9, 1024×576; reject any clip where the collar, eyes or tail stripes
   drift; upscale ×2, denoise 0.3; cut on rain beats with 8-frame crossfades.
4. **SCENES** — five beats from the rainy street to the lantern's glow:
   shelter under the awning, the lantern found in a puddle's reflection,
   the flicker-on, the glow spreading down the street, Milo curled beside it.
5. **VISUAL QUALITY** — volumetric light, 35mm, shallow depth of field,
   film grain 0.2, one teal-blue/amber palette held from first frame to last.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic: two runs from different working directories produce
byte-identical output.
