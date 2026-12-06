#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes a reproducible AI-animation formula for "Milo the Orange Cat and
the Rain Lantern" as one line of UTF-8 text in /output/entry.txt.
Gate: 1-1000 characters, single line.
"""
import os

ENTRY = (
    'FORMULA: Milo the Orange Cat and the Rain Lantern. CHARACTER LOCK: '
    'sheet="small orange tabby, big green eyes, blue knitted scarf, '
    'Pixar-style 3D"; seed 0427; ref=milo_ref.png in every prompt; copy '
    'the sheet verbatim, never retype it. TEMPLATE: "[sheet], [action], '
    '[setting], 9:16, 24fps, soft warm light, slow push-in, --seed 0427". '
    'WORKFLOW: 1) Midjourney: 4-view sheet. 2) Kling image-to-video per '
    'scene, same seed. 3) ElevenLabs: Milo=warm kitten tenor pitch +2, '
    'narrator=soft alto. 4) DaVinci Resolve: assemble 24fps. SOUND: rain '
    'loop -18dB bed; piano C major 72bpm; Milo meow=same voice ID every '
    'scene; lantern chime at S2 0:04. QUALITY: 1080x1920, 24fps, motion '
    '4/10, no mid-scene cuts. SCENES (8s): 1) Milo walks alone through '
    'gentle rain, lantern unlit. 2) Lantern lights warm gold, rain turns '
    'to sparkles. 3) Milo shares the light with friends under one big '
    'umbrella. CARRY-OVER: next scene starts from the previous last '
    'frame + same seed + same sheet; check scarf, eyes, glow.'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # In-program gate assertions: 1-1000 chars, single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)

    # Read back and re-check the file as written.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match"
    assert len(written) == 986, f"written entry length {len(written)} != 986"
    assert 1 <= len(written) <= 1000, "written entry length out of range"


if __name__ == "__main__":
    main()
