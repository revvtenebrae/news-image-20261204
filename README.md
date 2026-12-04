# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026:
an illustrated newspaper front page, "THE WORLD IN ONE DAY", with 8
stories across 5 regions — every one happened, or was first reported,
that Friday.

The eight stories, each drawn as its own illustrated panel with a place,
a headline, two short factual sentences and a source line:

1. Bitcoin rout deepens — down 10.9% in a day to about $52,656, after
   touching $50,800, its lowest since August 2024; Ether under $1,600
2. Victoria's new Wilson ministry is sworn in at Government House —
   21 ministers, the climate action ministry abolished, a new First
   Nations department created
3. New South Wales will end public native forest logging by July 2030 —
   1.5m hectares protected in a $310m transition package
4. Half of New Zealanders would back a second election — a Horizon poll
   finds 48% in favour, only 32% regard the last result as completely
   legitimate
5. Massachusetts launches a new driver's licence and ID — the first
   redesign in 10 years, on tamper-resistant polycarbonate
6. 1 in 3 Australian workers have faced technology-facilitated abuse —
   an eSafety survey of 2,127 workers finds 34% affected, only 15%
   reported it
7. Aceh marks 50 years since the Free Aceh Movement was declared on
   4 December 1976, with police patrols stepped up ahead of the
   anniversary
8. Whangārei police impound a dirt bike in a crackdown on dangerous
   riding — a 20-year-old charged with two counts of dangerous driving

Above the panels: a region-count bar (Australia 3, New Zealand 2,
United States 1, Indonesia 1, Markets 1). Below them: a "CLOSING
NUMBERS" strip (Bitcoin $52,656 −10.9%, Ether $1,578, NSW $310m
transition, Wilson 21 ministers, eSafety 34%).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) checks that `entry.png` is
the exact poster built for this entry (whole PNG, at most 1 MiB,
1024x1024, sha256 recorded in the program) and copies it to the output
directory as `entry.png`. The poster itself was drawn deterministically
during the build session with a Python + Pillow script (system fonts, no
network, no randomness); re-running that script reproduces `entry.png`
byte for byte — see CREATIVE.md.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yfz6tkgr&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) for the
[news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204).</sub>
