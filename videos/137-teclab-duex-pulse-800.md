# 137 · Duex Pulse 800W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali hosting, Jackson running the bench and teardown)
- **Title:** Duex PULSE será que é boa mesmo?
- **URL:** https://www.youtube.com/watch?v=x9BOZYNRMWQ
- **Date:** 2024-09-24
- **Duration:** 1:10:37
- **Format:** live stream
- **Test starts at:** about 0:14:40 (found in transcript: "vou colocar no perfil aqui ... 800 w"); first readings at 0:15:00, 100% results at 0:25:00, overload at 0:28:30, power-reserve run from 0:36:00, teardown from 0:46:00.
- **Wattage:** not in the title; the hosts say "uma fonte de 800 w gold" (0:06:50) and load it on an 800 W profile.
- **Transcript:** `sources/transcripts/20240924_duex-pulse-sera-que-e-boa-mesmo_x9BOZYNRMWQ/`
- **Caption note:** auto-generated Portuguese captions; brand names and some numbers are mangled ("duex"/"Dux", "rle"/"riple" = ripple, "TK" = Toshin Kogyo).
  Much of the bench data was shown on screen; only what was spoken aloud is recorded here.

## Unit under test

| Spec | Value | Source in video |
|---|---|---|
| Brand / model | Duex Pulse 800 W (new Pulse line) | 0:06:50, 0:50 |
| Wattage | 800 W | 0:06:50, 0:14:50 |
| Efficiency rating | Cybenetics Gold | 0:01, 0:07 |
| ATX version | ATX 2.x only (host guesses ATX 2.52); not ATX 3.x, no ATX 3.0 bench test | 0:10, 0:43, 1:00 |
| 12VHPWR / 12V-2x6 | None; PCIe 6+2 and CPU 8-pin only | 0:10, 0:50 |
| Modularity | Fully modular (panel with 5 connectors on the board side, per teardown) | 0:47, 0:50 |
| OEM | King Power ("om King Power") | 0:07, 0:45 |
| TecLab seal | Yes; TecLab took part in the project with the OEM | 0:07, 0:18 |
| Topology | Active PFC (boost), half-bridge LLC resonant, synchronous rectification, DC-DC for 5 V and 3.3 V | 0:52-0:55 |
| Primary capacitor | Nichicon (series and temperature rating not spoken) | 0:53-0:55 |
| Secondary capacitors | TK (Toshin Kogyo) electrolytics plus solid (polymer) capacitors; solid caps also on the DC-DC board and modular panel (DC-DC solid-cap brand mangled in captions) | 0:54-0:56 |
| Fan | 120 mm ("12e 12h" part number), brand read as "HXR Rin" (mangled); King Power promised hydrodynamic (fluid-dynamic) bearing fans in the production units | 0:51, 0:45 |
| Inrush / input | Fuse, X capacitor, 2 + 2 Y capacitors, 2 coils (full EMI filter), MOV (surge), relay, NTC thermistor (soft start) | 0:52-0:53 |
| Protections | Not listed in the video; the unit shut down at about 137-138% load (see Results) | — |
| Cables | See cable table | 0:47-0:50 |
| Warranty | Not mentioned | — |
| Price | Not mentioned | — |
| Sample origin | Pre-production unit with no retail box and no serial number, described as the final product being shipped to Brazil; units "arriving in Brazil in the next days" by sea | 0:02-0:03, 0:07, 0:18 |

### Cables

| Cable | Count | Connectors | Length | Gauge / type |
|---|---|---|---|---|
| ATX 24-pin (20+4) | 1 | 1 | 60 cm | sleeved |
| CPU EPS 4+4 | 2 | 1 each | 70 cm | 18 AWG flat |
| PCIe 6+2 | 2 | 2 each (split) | 60 cm to first, +15 cm to second | flat |
| SATA | 3 | 3 each | 45 cm to first, +15 cm, +15 cm | 18 AWG flat |
| Molex | 1 | 3 | 45 cm to first, +15 cm, +15 cm | 18 AWG flat |

## Test setup

- TecLab standard live procedure: 100% load (800 W) for about 10 minutes, then 110% (880 W) overload, then a power-reserve run that raises the 12 V load until the unit shuts down, explodes or loses control.
- Input 115 V (115.2 V read on screen), the "most aggressive" everyday condition per the hosts.
- Ambient 24-25.5°C in the lab chamber (25.1°C at 100%, 25.5°C during the power-reserve run).
- Ripple cut-offs used by TecLab: 60 mV on 12 V, 35 mV on 5 V / 3.3 V / 5VSB (ATX limits: 120 mV and 50 mV).
- Efficiency must meet the rated level at 100% load; TecLab treats ±0.2 points as unit tolerance.
- Hotspot temperature by thermal camera; TecLab compares 100% and 110% hotspot readings instead of air in/out deltas.
- Tests not done on stream (done only for manufacturer development work): inrush current, crossload, hold-up time, low input voltage, and full voltage regulation across load steps (0:32-0:34).
  So there are no 90 V, hold-up, crossload or transient results in this video.

## Results

### 100% load (800 W, 115 V)

| Parameter | Start (0:15-0:17) | After ~10 min (0:25-0:28) |
|---|---|---|
| Efficiency | 88.6% | 88.6-88.7% |
| Power factor | — | 0.999 ("99.90 alguma coisa") |
| +12 V | above 12 V | 12.19-12.21 V |
| +5 V | — | 4.95 V |
| 5VSB | — | 5.02 V |
| +3.3 V | — | 3.22 V |
| -12 V | — | 12.11 V (magnitude) |
| Ripple 12 V | 22 mV | 20-21 mV |
| Ripple 5 V | 19 mV | 19 mV |
| Ripple 3.3 V | 12.6 mV | 12-12.5 mV |
| Ripple 5VSB | 13.79-14 mV | 14.8 mV |
| Cable temperature | — | 35.8-36°C |
| Hotspot | — | 69-70.8°C |
| Ambient | 24°C | 25.1°C |

### 110% overload (880 W)

| Parameter | Value |
|---|---|
| Efficiency | about 87-87.8%; the host first read 86.9%, then corrected himself to 87.8% |
| +12 V | 12.20 V |
| Ripple 12 V | 21.6 mV |
| Ripple 5 V | 19.5 mV |
| Ripple 3.3 V | 12.7 mV |
| Ripple 5VSB | 15 mV |
| Cable temperature | 36.7-37°C |
| Hotspot | 71.8-74°C (from about 70°C at 100%) |

### Power reserve / OPP

| Load | % of 800 W | Efficiency | +12 V | Ripple 12 V | Hotspot / other |
|---|---|---|---|---|---|
| 960 W | 120% | 87.4% | 12.17 V | 22.4 mV | — |
| 999-1000 W | 125% | 86.7-86.8% | 12.16 / 12.15 V | "still ridiculously good" | cables 39°C, hotspot 77-78.2°C |
| 1032-1050 W | 129-131.5% | 86.x% (captions cut) | 12.14 V | 23 mV | ambient 25.5°C, input 115.2 V |
| ~1050 W (held) | 131% | — | — | 23.2 mV | hotspot 85°C (+10°C) |
| 1080-1095 W | 135-137% | — | — | below 30 mV | **shut down** at about 1095 W (~36-37%) |
| 1096 W (after restart) | 137% | — | about 11.88 V (captions read "11388") | below 30 mV | **shut down again** at about 38% |

- Outcome: clean shutdown, no explosion and no loss of control; ripple never reached 30 mV on 12 V.

## Teardown and build quality

- Blue "gamer" heatsinks, large; the primary heatsink carries the dual bridge rectifier (screwed down, grey thermal paste) and the two active-PFC boost switches; a second heatsink holds the LLC primary switches.
- Shielded PFC coil, LLC coil, main transformer and a separate 5 V transformer.
- Synchronous rectification board: thermal pad, 4 clips, 6 MOSFETs.
- Every component on a heatsink uses grey thermal paste; the hosts credit this for the low temperatures.
- Mostly SMD components; heatsinks only about two fingers tall.
- Solder "well done"; plastic insulator on the chassis; modular panel with a large contact area, solder-reinforced ground traces (transformer) and solid capacitors, but no copper reinforcement bars.
- Capacitors: Nichicon primary ("top of the line"), Toshin Kogyo secondary ("excellent"), solid capacitors on the DC-DC.
- Ronaldo compared it with the TecLab Edition (Galax-sold) units: this Duex has many more heatsinks, while the TecLab units are ATX 3.1 designs with more efficient parts that need fewer heatsinks.

## Other topics covered

- Duex history: older Duex PSUs had a "very bad" reputation; TecLab looked inside an old one with Jackson and said it was not even worth testing (0:06).
  Duex then approached TecLab wanting decent cost-benefit products.
- TecLab previously tested two Pulse units, 850 W and 500 W, both "very good" (0:02-0:03, 0:17).
- OEMs TecLab works with: King Power, Max Power, CWT, and "Soru" (the OEM of the TecLab Edition and of the new Gamemax GX Pro units) (0:07).
- Sea freight from Asia is very delayed; the TecLab-branded (Galax) PSUs, competitors of this Duex, took "an eternity" to arrive (0:03).
- 12VHPWR rant (0:11-0:14): the connector is a PCI-SIG/Intel standard, not Nvidia's; melting comes from incomplete insertion; older versions had a smaller contact area; use the adapter that ships with the card (Nvidia-approved), and insert fully.
  This PSU can still run such cards through that adapter.
- Seal policy (0:17-0:25): TecLab approves models, not brands; a 500 W approval does not cover a 700 W model, and an old test does not cover today's production.
  A sealed model must never be downgraded; otherwise it must change name/part number.
  Ronaldo says the warnings were not aimed at the influencer Giga Games, who earns commissions on cheap PSUs.
- Chat answer (1:01-1:03): between MSI MAG 650 and Rise Mode Zeus 650, TecLab recommends the Rise Mode Zeus, because MSI changed a model TecLab had tested.
  A viewer (Infogamer) reported the MAG 650 still uses 85°C capacitors; Ronaldo says 85°C capacitors are not recommended for Brazil's heat, and cites the Arrhenius rule (each 10°C cooler roughly doubles capacitor life), so 105°C parts are always recommended (1:03-1:06).
- Long warranties do not help if the unit delivers bad power (high ripple, missed efficiency) for 10 years (1:04).
- Older Rise Mode "Atomic" units were bad; the new Zeus line is "totally different" (1:02).
- Galax white graphics cards arrive in small quantities; importers include Pichau, KaBuM and Pato Loco (1:03).
- Noise (1:06-1:10): TecLab does not test noise; Cybenetics is the only certification they trust and it measures noise in an anechoic chamber, but noise is not a priority for TecLab.
  A viewer said the Galax Omega reads loud in Cybenetics reports yet sounds quiet; Ronaldo does not hear it as loud either.
  A fanless Cooler Master unit tested earlier had 3-4 times this unit's ripple and costs about R$3,500 in Brazil (R$2,500 would be close to the US price).
- Fan bearings explained (0:45): sleeve, then ball bearing, then Matsushita's patented FDB; "hydrodynamic" variants derive from it.

## Creator's conclusions

- Approved with praise: "a bem impressionante positivo" result, excellent ripple suppression, impeccable voltage stability, power factor and efficiency.
- Efficiency of 88.6% at full load sits "closer to Platinum than Gold" for a Gold-rated unit; it held about 87% even at 110%.
- Temperatures among the most impressive TecLab has seen (about 70°C hotspot at 100%).
- Shuts down at roughly 137-138% load: about 37% power reserve, with protection working.
- Build quality good in every aspect (Nichicon + Toshin Kogyo, LLC + DC-DC, sync rectification, paste on all heatsinks).
- "I can only recommend it with my eyes closed" (1:00), as a lower-cost option because it is plain ATX 2.x without 12VHPWR.
- Warning to Duex: the sealed part number must never be downgraded (e.g. swapping the Nichicon for an 85°C capacitor).

## Relevance to the build

- An 800 W Cybenetics Gold unit with about 70°C hotspot at 100% load and 25°C ambient, and still under 30 mV of 12 V ripple at 137% load, has wide headroom for a ~90 W CPU plus a 140-310 W GPU (roughly 300-450 W system draw) (inference).
- At that draw the unit would run near 40-55% load, the efficiency sweet spot, and well below the temperatures measured here, which matters in a 40°C room (inference; the video tested only at about 25°C ambient and 115 V).
- It has no native 12V-2x6 connector, so an RTX 40/50 card that uses one needs the adapter supplied with the card; Radeon cards with 8-pin connectors need nothing extra (inference from the hosts' advice).
- No price or warranty was given; check the Brazilian retail price and warranty before treating it as a value pick, and confirm the retail unit has Nichicon/TK capacitors like this pre-production sample (inference).
