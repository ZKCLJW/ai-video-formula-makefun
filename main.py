#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the formula (995 chars, within the 1-1000 gate) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Pure stdlib, deterministic. The formula
locks Milo with seed 424242 and milo_ref.png, one ElevenLabs voice, and a
single 9:16 / 24fps / Pixar-3D look across all three Rain Lantern scenes.
"""

import os

TEXT = """TEMPLATE: [STYLE]+[CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]+[MOTION]; CHAR+STYLE fixed.
CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar 3D. Seed 424242. milo_ref.png = first frame of every scene; reject scarf/eye drift, regen same seed.
WORKFLOW: Midjourney ref --ar 9:16 --seed 424242; Runway Gen-4 image-to-video 5s, 24fps, 720x1280; Topaz upscale; DaVinci LUT WarmGlow; CapCut 24fps.
SOUND: Milo=ElevenLabs 'WarmTom' (.45/.75), same voice ID; one meow. Rain -18dB; piano 72BPM A-minor, one track, duck -6dB.
QUALITY: 9:16, 720x1280, 24fps, Pixar 3D, 3200K light, dolly-in only, motion 0.35, same LUT, 5% grain.
SCENES, Milo & the Rain Lantern: S1 Milo walks alone in gentle rain, lantern unlit, rain only. S2 Lantern lights warm gold, rain turns to sparkles, piano enters. S3 Milo shares light with friends under one umbrella, warm meow, full piano.
CARRY-OVER: Last frame = next first frame; seed/ref/voice/LUT/BPM fixed; check: scarf, eyes, seed, voice, LUT."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    # Gate self-check: 1-1000 UTF-8 chars, not only whitespace.
    n = len(TEXT)
    assert 1 <= n <= 1000, "entry length %d outside 1-1000" % n
    assert TEXT.strip(), "entry is only whitespace"
    print("wrote %s (%d chars)" % (path, n))


if __name__ == "__main__":
    main()
