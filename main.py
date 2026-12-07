"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the compact, repeatable AI-animation formula to /output/entry.txt
(1-1000 chars, per the kit gate). The formula covers the prompt template,
workflow, tool chain, exact settings, the three locks (character, sound,
quality), the Milo example scene by scene, and the carry-over rule.
"""

import os

ENTRY = (
    "1 SHEET: Milo = small orange tabby, big green eyes, blue knitted scarf. "
    "Paste it verbatim into every prompt — never paraphrase. "
    "2 LOCK: seed 4177 + same Milo reference image (IPAdapter 0.7) in every scene. "
    "3 TEMPLATE: [SHEET] + [ACTION] + [SETTING] + Pixar-style 3D, soft warm light + "
    "[CAMERA: slow push-in] + [MOTION 3/10]. "
    "4 TOOLS: Midjourney keyframes, Kling 2.1 image-to-video, ElevenLabs, CapCut. "
    "5 SETTINGS: 9:16, 720x1280, 24fps, 5s per scene. "
    "6 SOUND: one ElevenLabs voice for Milo, saved by ID; rain loop at -18dB, "
    "gentle piano C-major, same meow clip every scene. "
    "7 SCENES: S1 Milo walks alone in gentle rain, lantern unlit. "
    "S2 lantern lights warm gold, rain turns to sparkles. "
    "S3 Milo shares the light with friends under one big umbrella. "
    "8 CARRY-OVER: each scene starts on the previous scene's last frame; "
    "any frame where the scarf or eyes drift is deleted and re-rolled on seed 4177 "
    "— a broken Milo never reaches the cut. "
    "9 NEGATIVE: no extra limbs, no scarf color shift, no face morph."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
