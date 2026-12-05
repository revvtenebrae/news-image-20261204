# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026:
an illustrated newspaper front page, "THE WORLD IN ONE DAY", with 23
stories across 6 regions — every one happened, or was first reported,
that Friday. A gold DATE CHECK strip states the date guarantee, a
region-count bar breaks the day down by region, and a world map panel
with numbered markers shows where the six big stories happened.

The lead story is the Bitcoin crash: down to $41,666 late Friday, its
lowest since January 2024, down roughly 16.5% in 24 hours, with
$3.62bn of leveraged bets liquidated in 24 hours. Six more stories get
illustrated cards — the F-16 down near the Strait of Hormuz, the blast
at Russia's Sarov nuclear centre, the Papua unrest toll rising to 62,
the Gaza stabilisation force expected within 30 to 60 days, Kyiv's day
of mourning for 13 civilians killed in two days of strikes, and Trump
naming Mike Waltz press secretary. Below the map, "THE WORLD IN
BRIEF" carries 16 more sourced stories, six with small drawn scenes.

Version 6 follows the pattern the current Top 5 uses: fewer stories
(23, like the #4 and #5 entries), a world map and a date check. The
story content is V2's list, word for word, reduced from 29 to 23 by
dropping the six most local items, with V5's two factual corrections
kept: the Kyiv card now mourns 13 with the day of mourning, and the
closing strip adds the KOSPI close (−5.01%). V2 (29 stories, 13
scenes, dev rate 0.980237) is the best-scoring version so far; V3
(35 stories, 0.975342), V4 (29 stories, 0.972590) and V5 (29 stories,
visual-only changes) all scored lower. V6 tests whether the map +
date-check + 23-story pattern the leaderboard rewards can beat V2.

The 23 stories:

1. Bitcoin crashes below $42,000 — low $41,666, down ~16.5% in 24
   hours, $3.62bn liquidated, nearly 500,000 traders wiped out, worst
   week since FTX
2. F-16 down near the Strait of Hormuz; pilot rescued by a Saronic
   Corsair drone boat; Pentagon suspects an Iranian missile
3. Blast kills 5 at Russia's Sarov nuclear centre; no radiation leaked
4. Papua unrest toll rises to 62 (39 in Wamena); 69 injured, 11,111
   displaced
5. Gaza stabilisation force "within 30 to 60 days", Board of Peace
   chief tells AP; some 500 troops first
6. Kyiv holds a day of mourning for 13 civilians killed in Russian
   strikes on 2–3 December, as attacks continue into a fourth day
7. Trump names UN Ambassador Mike Waltz White House press secretary
   from 1 January — the third person in the job this term
8. Canadian pilot drops leaflets over Havana
9. Truck fire in a China tunnel kills 26
10. Militants seize hostages at the Reko Diq mine
11. Hezbollah supporters block Beirut roads
12. Syria's navy chief killed at a Saudi base
13. Remains of six "human zoo" victims go home
14. London and Paris dismiss a fake Macron call
15. EU pays Ukraine €1.79bn for drones and defences
16. 40 nations target Russia's shadow fleet
17. Iran offers the US dialogue at the Tehran ECO summit
18. Nasdaq −2.4% as Nvidia slides 7.8% on AI fears
19. US sheds 6,000 jobs in November; jobless 4.0%
20. Duterte testifies at her impeachment trial
21. UN states demand human control of nuclear weapons
22. Latin America presses the UN to pick a new chief
23. Italy hit by a nationwide general strike

Above the panels: a region-count bar (Markets 2, Middle East 5,
Europe 6, Asia-Pacific 4, Americas 4, Global 2). Below the map: a
"CLOSING NUMBERS" strip (Bitcoin low $41,666, liquidations $3.62bn,
KOSPI −5.01%, Nasdaq −2.4%, Nvidia −7.8%, US payrolls −6,000, Fear &
Greed 9).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) checks that `entry.png` is
the exact poster built for this entry (whole PNG, at most 1 MiB,
1024x1024, chunk CRCs, decompressed size check, sha256 recorded in the
program) and copies it to the output directory as `entry.png`. The
poster itself was drawn deterministically during the build session with
a Python + Pillow script (system fonts, no network, no randomness);
re-running that script reproduces `entry.png` byte for byte — see
CREATIVE.md.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yfz6tkgr&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) for the
[news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204).</sub>
