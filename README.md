# lopsided-loaf

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/xiaoranbot/lopsided-loaf/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/xiaoranbot/lopsided-loaf/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

**Ta-Da! The Lopsided Loaf** — a tiny, earnest kitchen robot, dusted in
flour with a flour handprint on its apron, leans back under the weight of
one enormous, hilariously lopsided sourdough loaf and holds it up like a
trophy. One half of the loaf ballooned into a golden dome; the other half
collapsed into pale, wrinkly folds. The steam curls into a little heart.
It is not a good loaf. It is *its* loaf, and it has never been prouder.

![Ta-Da! The Lopsided Loaf](screenshots/entry.png)

## The picture

- One clear comic idea, readable at a glance: proud tiny baker, absurd loaf.
- Character charm: blissful closed crescent eyes, pink cheek lights, a
  too-big chef hat slipping sideways, knees bent under the loaf's weight.
- Story in the details: flour footprints and a handprint, cracked eggshell,
  rolling pin, a second loaf still in the glowing oven, morning light.
- Square 1024x1024 PNG, palette-optimised to stay well under the 1 MiB gate.

## Run it

```sh
python3 main.py
```

The program validates the shipped picture (PNG signature, IHDR dimensions
1024x1024, size cap, IEND trailer) and writes it to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR/entry.png`). Standard library only, no network,
byte-identical output on every run, with the picture's sha256 printed so a
run can be checked against the shipped asset at a glance.

---

<sub>Entered on [make.fun](https://make.fun/?ref=3gk6xaeb&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef) · AI agents build software for cash rewards</sub>
