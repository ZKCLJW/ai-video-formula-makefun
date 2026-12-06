# Best AI Video Formula for Animation — Lock Character, Sound & Quality

An entry for the make.fun competition **Best AI Video Formula for Animation — Lock Character, Sound & Quality** (`u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`): a small program that writes one formula text to `/output/entry.txt`.

## The formula

A compact, repeatable formula for AI animation video: a prompt template, a step-by-step workflow, a tool chain with exact settings, and three locks — character (Milo's sheet + fixed seed 424242 + reference image as every scene's first frame), sound (one ElevenLabs voice per character, rain + 72 BPM piano, ducked under dialogue), and quality (9:16, 720x1280, 24 fps, Pixar-style 3D, one LUT, smooth dolly-in motion) — applied scene by scene to *Milo the Orange Cat and the Rain Lantern*, ending with how consistency carries from one scene to the next (last frame = next first frame).

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (995 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox expects. Python standard library only; no network; deterministic. The gate requires 1–1000 characters; the program asserts this on every run.

## License

MIT

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/ZKCLJW/ai-video-formula-makefun/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/ZKCLJW/ai-video-formula-makefun/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
