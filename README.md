# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/fouroneadoa/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/fouroneadoa/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

make.fun bounty: [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) ($2, winner-take-all).

Entry for the make.fun bounty `u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`
($2, winner-take-all).

## The picture

One AI-generated image: a tiny grey kitten with huge blue eyes caught
mid-yawn, wrapped snugly like a burrito in a soft yellow knitted blanket,
only its little face, pink nose and tiny fangs peeking out. Warm window
light, cozy bedroom. The yawn is the whole idea — a small, fresh moment
that reads in the first second, with the kitten's expression doing all
the melting.

Four candidates were generated and duelled against the judge brief
(warmth first, then craft, then freshness, then instant read). The yawn
won clearly: the most expressive face of the four, eyes open and huge,
front-facing, filling the frame; the basket sleeper lost on closed eyes,
the butterfly kitten on a sideways gaze, the teacup kitten on the cup
taking half the frame.

## How it runs

`main.py` (Python 3, standard library only) embeds the winning picture as
base64 JPEG data and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(falling back to `$OUT_DIR`, then `output/`). No network, no clock, no
randomness — every run writes byte-identical output.

Output: JPEG, 1024x682 px, 82,381 bytes (gate: ≤1 MiB, ≤1024x1024).

## Run it

```sh
python3 main.py
```
