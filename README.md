# Soundproof Dome Cat

[![bounty](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/fynix39/soundproof-dome-cat/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/fynix39/soundproof-dome-cat/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

**Soundproof: He Brought a Megaphone and Cymbals, the Cat Brought a Dome**

An entry for the make.fun bounty
[World's Worst Alarm Clock: Wake the Cat](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3).

A frantic little alarm clock throws everything it has at the problem — a
megaphone in one hand, clashing cymbals in the other, bells shaking, sweat
flying, feet stomping — while the huge orange cat sleeps blissfully curled
on a cushion inside a glass soundproof dome, dreaming of a fish. Every
sound wave bounces off the dome. None of it ever reaches the cat. The
picture carries no text of any kind; the joke is purely visual.

## How it works

- `draw.py` renders the artwork from scratch with Pillow at 3x scale and
  downsamples it to a clean 1024x1024 `entry.png` (no fonts, no external
  assets, no randomness — the same bytes every run).
- `main.ts` embeds that PNG as base64, verifies the PNG signature, the
  IHDR dimensions (1024x1024) and the 1 MiB size cap, then writes it
  atomically to `entry.png` inside `MAKEFUN_OUTPUT_DIR` (default
  `/output`) and reads it back byte-identical before succeeding.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
