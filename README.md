# LOCK-3: Repeatable AI Animation Formula

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/usahasampingan/ai-video-formula-animation/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/usahasampingan/ai-video-formula-animation/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for generating AI animation video that another creator could rerun the next day: a prompt template built from seven named slots, a five-step workflow, a concrete tool chain with exact settings, and three locks — character (verbatim sheet, fixed seed, shared reference image), sound (one voice per character, named SFX, one music bed), and quality (9:16, 24fps, one style, fixed motion settings) — applied scene by scene to the Milo the Orange Cat story, with the last frame of each scene carried into the next so the character, sound and look never drift.

## The entry

```
LOCK-3: Repeatable AI Animation Formula
TEMPLATE: [CHARACTER] + [ACTION] + [CAMERA] + [LIGHT] + [STYLE] + [MOTION] + [SOUND]
CHARACTER LOCK: Sheet pasted verbatim every prompt; seed 4242 fixed; same reference image every scene.
SOUND LOCK: One voice per character (Milo: warm meow, milo-warm-01); SFX named per scene; one piano bed, 80 BPM, all scenes.
QUALITY LOCK: 9:16, 24fps, Pixar-style 3D, soft warm light, motion 0.7, no shake.
WORKFLOW: 1 Sheet+seed. 2 Gen scene 1. 3 Check vs sheet; fix prompt, never seed. 4 Last frame = next ref. 5 Sound last, same voices.
TOOLS: Image model for sheet/refs; video model (Veo/Kling) seed 4242; voice clone; editor.
MILO - RAIN LANTERN: 1 Milo, orange tabby, big green eyes, blue scarf, walks in rain, lantern unlit; dolly-in. 2 Lantern lights warm gold, rain turns to sparkles; Milo meows softly. 3 Milo shares light with friends under one big umbrella; wide shot.
CARRY-OVER: Last frame becomes next reference; seed, sheet, voice, music never change.
```

## How to run

```sh
python3 main.py
```

The program validates the entry against the competition gate (UTF-8 text, 1–1000 characters, not only whitespace, plain ASCII, all required sections present) and writes it to `/output/entry.txt` with mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
