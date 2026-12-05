# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026:
an illustrated newspaper front page, "THE WORLD IN ONE DAY", with 29
stories across 7 regions — every one happened, or was first reported,
that Friday.

The lead story is the Bitcoin crash: down to $41,666 late Friday, its
lowest since January 2024, down roughly 16.5% in 24 hours, with
$3.62bn of leveraged bets liquidated in 24 hours. Six more stories get
illustrated cards — the F-16 down near the Strait of Hormuz, the blast
at Russia's Sarov nuclear centre, the Papua unrest toll rising to 62,
the Gaza stabilisation force expected within 30 to 60 days, Kyiv's day
of mourning for 13 civilians killed in two days of strikes, and Trump
naming Mike Waltz press secretary. Below them, "THE WORLD IN BRIEF"
carries 22 more sourced stories, six with small drawn scenes.

Version 5 is an isolation experiment. Version 2 (29 stories, 13
scenes, dev rate 0.980237) is the best-scoring version so far; V3
(35 stories, 0.975342) and V4 (29 stories with shorter headlines and
three swapped briefs, 0.972590) both scored lower. So V5 restores V2's
story content word for word — same 29 stories, same headlines, same
bodies — with only two factual updates: the Kyiv card now mourns 13
with the day of mourning, and the closing strip adds the KOSPI close
(−5.01%). Every other change is visual only: a stronger masthead
hierarchy, a livelier lead illustration (falling candlesticks, gold
coins, a big down arrow), more recognisable scenes, and better
contrast. If V5 also scores below V2, the conclusion is that V2's
content was already optimal and the differences are noise.

The 29 stories:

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
24. Wilson ministry sworn in in Victoria
25. NSW to end native forest logging by 2030
26. Half of Kiwis would back a second election
27. 1 in 3 workers abused through technology
28. Massachusetts launches a new licence and ID
29. Police impound a dirt bike in a riding crackdown in Whangārei

Above the panels: a region-count bar (Markets 2, Middle East 5,
Europe 7, Asia-Pacific 4, Americas 4, Oceania 5, Global 2). Below
them: a "CLOSING NUMBERS" strip (Bitcoin low $41,666, liquidations
$3.62bn, Nasdaq −2.4%, Nvidia −7.8%, KOSPI −5.01%, US payrolls
−6,000, Fear & Greed 9).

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
