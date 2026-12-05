# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/revvtenebrae/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026:
an illustrated newspaper front page, "THE WORLD IN ONE DAY", with 29
stories across 8 regions — every one happened, or was first reported,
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

Version 4 keeps version 2's density (29 stories, 13 scenes) and
improves quality instead: livelier scenes, a stronger masthead, bigger
card headlines, and shorter brief headlines. It corrects the Kyiv toll
to 13 with the day of mourning, swaps the three weakest version-2
briefs for three verified ones (the migrant boat sinking off Tunisia,
Ukraine's strike on the Sverdlov explosives plant, and John Bolton's
sentence), and adds the KOSPI close to the numbers strip.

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
   from 1 January
8. Canadian pilot drops leaflets over Havana calling for free elections
9. Truck fire in a China tunnel kills 26 in Fujian
10. Militants seize hostages at Barrick's Reko Diq mine in Balochistan
11. Migrant boat sinks off Tunisia; at least 23 dead, four of them
    children
12. Ukraine hits the Sverdlov explosives plant in Dzerzhinsk, one of
    Russia's largest explosives makers
13. London and Paris dismiss a fake Macron–Burnham transcript pushed
    by the Kremlin
14. Hezbollah supporters block Beirut roads over a weapons case
15. Syria's navy chief killed at a Saudi base; Houthis claim the strike
16. Remains of six "human zoo" victims return home after 134 years
17. EU pays Ukraine €1.79bn for drones and air defences; Russian LNG
    ban starts 1 January 2027
18. 40 nations meet in Paris to target Russia's shadow fleet
19. Iran offers the US dialogue at the Tehran ECO summit
20. Nasdaq −2.4% as Nvidia slides 7.8% on AI fears; OpenAI trails its
    revenue targets
21. US sheds 6,000 jobs in November; unemployment 4.0%
22. Duterte testifies at her impeachment trial in Manila
23. UN nuclear-treaty states demand human control of nuclear weapons
24. Latin America presses the UN to pick its next chief quickly
25. Italy hit by a nationwide general strike
26. Wilson ministry sworn in in Victoria (21 ministers)
27. NSW to end native forest logging by 2030 (1.5m hectares, $310m)
28. Half of New Zealanders would back a second election (Horizon 48%)
29. Former national security adviser John Bolton sentenced to six
    months in prison for mishandling classified information, plus a
    $2.25m fine

Above the panels: a region-count bar (Markets 2, Middle East 5,
Europe 7, Asia-Pacific 4, Americas 6, Oceania 3, Africa 1, Global 1).
Below them: a "CLOSING NUMBERS" strip (Bitcoin low $41,666,
liquidations $3.62bn, Nasdaq −2.4%, Nvidia −7.8%, KOSPI −5.01%,
US payrolls −6,000, Fear & Greed 9).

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
