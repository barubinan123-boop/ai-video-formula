"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the chosen formula (candidate E, "CINELOCK") to /output/entry.txt.
Deterministic, no network, no files read outside this repository.
"""

import os

ENTRY = """CINELOCK — one formula, three locks, zero drift
TEMPLATE: "Milo, small orange tabby, big green eyes, blue knitted scarf, [ACTION], [SETTING], Pixar-style 3D, 9:16, 24fps, soft warm light, seed 4177, ref Milo_v1.png"
WORKFLOW (7 steps): 1) Midjourney v6: 6-view Milo sheet. 2) Freeze seed 4177 + ref Milo_v1.png. 3) Runway Gen-4: S1 4s, S2 5s, S3 6s = 15s. 4) ElevenLabs "Warm Meow" clone, pitch 180Hz, Milo's only voice. 5) "Rain-Piano Bed": rain -18dB, piano 72BPM C-major, meow -12dB. 6) DaVinci Resolve: cut, colour-match, one LUT. 7) Topaz upscale 1080x1920 + lock-check.
CHARACTER LOCK: sheet + seed 4177 + ref in every prompt; Milo never re-described.
SOUND LOCK: one voice per character; Rain-Piano Bed identical in S1-S3.
QUALITY LOCK: 9:16, 24fps, Pixar 3D, motion 0.7, 5% push-in, one LUT.
SCENES: S1 (4s) Milo walks alone in drizzle, lantern unlit. S2 (5s) lantern lights warm gold, rain turns to sparkles. S3 (6s) Milo shares light with friends under one big umbrella."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
