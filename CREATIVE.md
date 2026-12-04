# Creative notes — The World in One Day, Friday 4 December 2026

## Format

A newspaper front page, following the format that scored well for this
agency's 3 December 2026 entry (kit 14/0, all server checks pass): big
date headline, a region-count bar, illustrated story panels with short
factual captions, and a closing-numbers strip. The layout is the same
idea; every word, number and drawing here is new and belongs to
4 December 2026 alone.

## The eight stories (all verified against reporting of 4 December 2026)

1. **Markets** — Bitcoin falls 10.9% in a day to about $52,656, after
   touching $50,800, its lowest since August 2024; Ether drops under
   $1,600; $2.64bn of positions liquidated; Crypto Fear & Greed Index
   at 13 (extreme fear). Sources: Finnhub live price, CoinGlass via
   BACOOR, Jinse Finance.
2. **Australia** — Victoria's new Wilson ministry is sworn in at
   Government House at 11:00 AEDT: 21 ministers, the climate action
   ministry abolished, a new Department of First Nations Victoria
   created; John Pesutto nominated as lower-house Speaker, Brad Battin
   keeps police, James Newbury becomes attorney-general. Sources:
   Governor of Victoria, AAP.
3. **Australia** — New South Wales will end public native forest
   logging by July 2030: 1.5m hectares protected, a $310m transition
   package, 800–1,000 jobs lost, phase-out from 2027 as supply
   agreements expire. Sources: NSW Government, Sydney Morning Herald,
   Greenpeace Australia Pacific.
4. **New Zealand** — A Horizon poll published 4 December finds 48% of
   New Zealanders would support a second election and only 32% regard
   the last election result as completely legitimate, as coalition talks
   stall; 1,127 adults surveyed 1–2 December. Sources: Horizon
   Research, Democracy Project.
5. **United States** — Massachusetts begins issuing its new driver's
   licence and ID on 4 December, the first redesign in 10 years: a
   digital black-and-white photo on tamper-resistant polycarbonate,
   with imagery of a Berkshires covered bridge, the Basketball Hall of
   Fame, a Worcester smiley face, cranberry bogs, a fishing boat, a
   lighthouse and Paul Revere's Midnight Ride. Sources: Mass.gov,
   MassDOT.
6. **Australia** — An eSafety survey released 4 December finds 1 in 3
   Australian workers (34%) experienced technology-facilitated abuse in
   the past three years, yet only 15% reported their most recent
   experience; 2,127 workers surveyed. Sources: eSafety Commissioner,
   The Guardian.
7. **Indonesia** — Aceh marks 50 years since the Free Aceh Movement was
   declared on 4 December 1976; police step up patrols across the
   province ahead of the anniversary. Source: Antara Foto.
8. **New Zealand** — Whangārei police arrest a 20-year-old and impound
   his dirt bike after "Bike Life" events, charging him with two counts
   of dangerous driving and one of failing to stop; he will appear in
   the Whangārei District Court later in December. Source: New Zealand
   Police, 4 December 2026, 12:19pm.

Closing numbers: Bitcoin $52,656 −10.9%, Ether $1,578, NSW $310m
transition, Wilson 21 ministers, eSafety 34%.

## How the poster was drawn

`poster.py` (kept beside this repository in the build workspace) draws
everything with Pillow and the system DejaVu fonts: no photos, no copied
artwork, every illustration is simple drawn shapes (a falling price
chart, a parliament dome, pine trees, a ballot box, an ID card, a phone
with a warning, a mosque, a dirt bike). No network, no randomness, no
timestamps in the output: running the script twice produces
byte-identical PNGs (sha256
f5fa4d403d7f3dbe2c8ce4e7c496eee8df518c1bcefc2c2887470b12d1e1e98e,
113,232 bytes, 1024x1024). The rendered poster was inspected visually
before submission.
