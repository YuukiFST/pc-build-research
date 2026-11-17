# 128 · Gamer Ninja GN-650 650 W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, with Jackson on the bench)
- **Title:** REVIEW FONTE GAMER NINJA GN-650
- **URL:** https://www.youtube.com/watch?v=qZCZ9jRbs0Q
- **Date:** 2023-05-18
- **Duration:** 56:15
- **Format:** live stream
- **Test starts at:** about 00:18:17, when the 650 W load is on and the first efficiency is read (found in transcript; unboxing and cable inspection run from about 00:09:11).
- **Transcript:** `sources/transcripts/20230518_review-fonte-gamer-ninja-gn-650_qZCZ9jRbs0Q/`
- **Caption note:** auto-generated Portuguese. Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 650 W |
| Efficiency rating | None on the box (no 80 Plus seal). The Terabyte listing claims 80 Plus White, but Ronaldo did not see the seal on the box; he says the 750 W model may carry it. |
| Cybenetics | Not certified |
| ATX 3.x / 12VHPWR | Not mentioned (older-standard unit, inference from the cable set) |
| Modularity | Non-modular (fixed cables, inference from the description of the cables) |
| Topology | Box claims active PFC and "advanced topology". Teardown: simple group-regulated design, not DC-DC. |
| Input voltage selector | None (counted as a positive) |
| Primary capacitor | 85°C rating, cheap brand (brand not spoken) |
| Secondary capacitors | 105°C, "Xing Ling" or "Jing Lin" type cheap brand (the auto-captions do not settle which) |
| Fan | Sleeve bearing ("mancal") |
| Protections seen | Full EMI filter (X capacitor, two Y capacitors), MOV surge protector, shielded coil. No temperature sensor found on the board. |
| Cables | 18 AWG on almost all cables, some 20 AWG. One PCIe cable with a 6-pin plus a split connector on the same cable ("don't connect that"). |
| Rectifier bridge | Has a small smooth heatsink with little area |
| Power cord | Included |
| Warranty | 24 months (Terabyte listing) |
| Price | The 650 W was out of stock at Terabyte on the day. The 750 W model was listed at R$ 324 (down from R$ 599) at Terabyte, 2023-05-18. A "550" price was also read for the Terabyte listing; the auto-captions do not make clear whether it was a price or the 550 W model. |
| Sample origin | Sealed retail unit bought and sent by Guiga Games (Guilherme), one of four PSUs he sent |

## Test setup

- TecLab load bench (electronic load "test load"), oscilloscope for ripple, thermal camera for the hot spot.
- Ambient 24.3°C; TecLab keeps 24-26°C (25°C ± 1).
- Input 115 V (114.65 V read during the 110% step). 220 V not tested, because it is a gentler condition (lower current, lower temperature).
- Load profile: 100% (650 W) held about 10 minutes, then 110% (715 W), then a stepped overload to find whether the unit shuts down or loses control.
- TecLab cut lines: 12 V ≥ 11.7 V (ATX allows 11.4 V); 12 V ripple ≤ 60 mV (ATX allows 120 mV); minor rails ≤ 35 mV (ATX allows 50 mV). Best units stay below 30 mV on 12 V.
- Voltage regulation (3% criterion) not measured; only voltage stability at full load.

## Results

### 100% load (650 W, 115 V)

| Metric | Value |
|---|---|
| Efficiency | 81% |
| Power factor | 99.2% |
| 12 V | about 11.75-11.78 V (above the 11.7 V cut) |
| 5 V, 3.3 V, 5VSB | close to nominal (values not spoken) |
| 12 V ripple | 42 mV |
| 5 V ripple | below 35 mV |
| 3.3 V ripple | below 35 mV |
| 5VSB ripple | 26 mV |
| Hot spot | about 97-100°C, then readings of 105, 106 and 120°C; Ronaldo later sums it up as about 118°C |

### 110% load (715 W, 115 V)

| Metric | Value |
|---|---|
| Voltages | all above 11.4 V, practically at the 11.7 V cut |
| Efficiency | below 80% (exact value not spoken) |
| Power factor | unchanged (99.2%) |
| 12 V ripple | below 60 mV |
| 5 V, 3.3 V ripple | below 35 mV |
| 5VSB ripple | the worst of the minor rails, still passing |
| Hot spot | 140°C, then 148-150°C (about +30°C over the 100% step) |

### Overload / OPP

| Load | Overload | Observation |
|---|---|---|
| 743 W | 14% | Running |
| 760 W | 17% | 12 V ripple passes 60 mV, still inside ATX |
| 782 W | 20% | Still inside ATX on ripple and voltages; efficiency 77.9% |
| 800 W | 23% | **Shut down** before ripple left ATX; restarted alive (a "778" reading is also spoken around the shutdown) |
| Re-run around 760 W | 17% | Hot spot 151°C, then 160-164°C; shut down again |

- Ronaldo reads the shutdown as load-based (over-current or over-power), since there is no temperature sensor.
- Cable temperatures were not measured ("we got so excited we forgot").

## Teardown and build quality

- Simple group-regulated platform; voltages sit below 12 V because of it.
- Primary capacitor rated 85°C; Ronaldo says PSUs in Brazil should use 105°C parts and cites the Arrhenius rule (10°C cooler doubles electrolytic capacitor life).
- Secondary capacitors 105°C, which helps ripple, from a cheap brand also not seen in quality PSUs.
- Rectifier heatsink is smooth (no fins) and small, the likely reason for the high temperature.
- Full EMI filter, MOV, shielded coil. Sleeve-bearing fan.
- Suggested cheap fixes: a 105°C primary capacitor even from the same cheap brand, and a larger heatsink.

## Other topics covered

- TecLab plans to rebuild its PSU test table on teclab.net.br and remove tests from 2014-2016, since a unit tested years ago may have changed many times (example: a Sigmatech PSU and an old "VS 450" test).
- TecLab tests one or two units of a batch and does not certify every batch; Ronaldo recommends Cybenetics reports over 80 Plus because they list the internal components, so a buyer can spot a changed unit.
- A "KC/Aerocool"-type PSU (name cut in the captions) tested earlier was very loud with a bad result despite promising efficiency.
- Super Flower 850 W (CWT-built) tested earlier: good, well built.
- Ronaldo explains cable gauge: thinner wire (higher AWG) has more resistance and heats more (P = R·I²).
- Next lives: a new Pichau PSU, then Computex in Taiwan.

## Creator's conclusions

- **Approved** for what it is: a very low-cost 650 W that meets the specs of an 80 Plus White-class unit, with basic protections that shut it down at 23% overload instead of losing control.
- Ronaldo stresses it is "not a quality PSU, not a good PSU": cheap components (85°C primary capacitor), so durability after years is the open question.
- He expected it to fail within 5 minutes and to not even reach 650 W or 75% efficiency; it beat many units that promise more.

## Relevance to the build

- Inference: at 81% efficiency and a 118-150°C hot spot measured at 24°C ambient, this unit has no thermal margin for a 40°C room, and the 85°C primary capacitor will age fast there.
- Inference: it would carry a Ryzen 5 7600 plus a 140-200 W GPU, but its single shared PCIe cable (6-pin plus split) makes it a poor match for a 250-310 W card. A Bronze or better unit with 105°C capacitors is the safer buy.
