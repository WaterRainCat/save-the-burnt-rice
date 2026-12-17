# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![make.fun rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/WaterRainCat/save-the-burnt-rice/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![make.fun reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/WaterRainCat/save-the-burnt-rice/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

> 1. Off the heat now—don't stir, or the burnt taste spreads.
> 2. Gently spoon the pale top rice into a clean bowl, stopping above the crust; leave dark grains behind.
> 3. Lay a bread slice on top, cover 10 minutes to absorb the smoky smell, discard it, fluff with a fork.

## Why it works

- **Stop the damage first.** Getting the pot off the heat halts further
  scorching, and not stirring keeps the burnt taste where it belongs — in
  the crust — instead of folding it through the good rice.
- **Save the top, sacrifice the bottom.** Spooning gently into a clean bowl
  and stopping above the crust rescues the maximum edible rice while
  leaving every dark, charred grain behind.
- **Bread absorbs the smoke, water would ruin the texture.** A bread slice
  under a cover for 10 minutes soaks up the smoky smell with no added
  moisture, so the grains stay separate; a final fluff with a fork (never
  a pressing spoon) keeps them light rather than mushy.

Everything uses what a home cook already has at hand — no gadgets, no
shopping trip. The entry is 268 characters, inside the 280-character gate.

## Run

```bash
python3 main.py
```

This writes the three steps to `/output/entry.txt`. To write elsewhere,
set `OUTPUT_PATH`:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

The program validates the text (exactly three numbered steps, within the
character limit with margin), writes it, reads it back, and re-validates
before printing it.

Standard library only — no dependencies to install.
