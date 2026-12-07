"""Write the LOCK-3 AI animation formula entry to /output/entry.txt.

The entry is a compact, repeatable formula for AI animation video: a prompt
template, a workflow, a tool chain and exact settings, with character, sound
and quality each locked across scenes, applied to the Milo the Orange Cat
story. This script checks the text against the competition gate before it
writes anything, so a bad entry fails loudly here instead of on the server.
"""

import hashlib
import os
import sys

ENTRY = """LOCK-3: Repeatable AI Animation Formula
TEMPLATE: [CHARACTER] + [ACTION] + [CAMERA] + [LIGHT] + [STYLE] + [MOTION] + [SOUND]
CHARACTER LOCK: Sheet pasted verbatim every prompt; seed 4242 fixed; same reference image every scene.
SOUND LOCK: One voice per character (Milo: warm meow, milo-warm-01); SFX named per scene; one piano bed, 80 BPM, all scenes.
QUALITY LOCK: 9:16, 24fps, Pixar-style 3D, soft warm light, motion 0.7, no shake.
WORKFLOW: 1 Sheet+seed. 2 Gen scene 1. 3 Check vs sheet; fix prompt, never seed. 4 Last frame = next ref. 5 Sound last, same voices.
TOOLS: Image model for sheet/refs; video model (Veo/Kling) seed 4242; voice clone; editor.
MILO - RAIN LANTERN: 1 Milo, orange tabby, big green eyes, blue scarf, walks in rain, lantern unlit; dolly-in. 2 Lantern lights warm gold, rain turns to sparkles; Milo meows softly. 3 Milo shares light with friends under one big umbrella; wide shot.
CARRY-OVER: Last frame becomes next reference; seed, sheet, voice, music never change."""

MAX_CHARS = 1000
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"


TEMPLATE_SLOTS = ("[CHARACTER]", "[ACTION]", "[CAMERA]", "[LIGHT]", "[STYLE]", "[MOTION]", "[SOUND]")


def check_gate(text):
    """Return a list of gate failures; empty means the entry is valid."""
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "length %d outside %d-%d characters" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        problems.append("entry is not plain ASCII")
    for label in ("CHARACTER LOCK", "SOUND LOCK", "QUALITY LOCK", "MILO"):
        if label not in text:
            problems.append("missing required section: %s" % label)
    missing_slots = [slot for slot in TEMPLATE_SLOTS if slot not in text]
    if missing_slots:
        problems.append("template missing slots: %s" % ", ".join(missing_slots))
    return problems


def main():
    failures = check_gate(ENTRY)
    if failures:
        for failure in failures:
            print("gate FAIL: %s" % failure, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        print("gate FAIL: written file does not match entry", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    print(
        "gate PASS: %d characters, %d bytes, sha256 %s"
        % (len(ENTRY), len(written), digest)
    )
    print("wrote %s" % OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
