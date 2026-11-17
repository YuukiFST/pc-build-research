# 25 · Affordable B550 VRM thermals, US$95-135 Micro-ATX (August 2020)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Affordable B550 VRM Thermal Performance, In Search of the Best Value Board
- **URL:** https://www.youtube.com/watch?v=wuPH9pCCK-E
- **Date:** 2020-08-12
- **Transcript:** `sources/transcripts/20200812_affordable-b550-vrm-thermal-performance-in-search_wuPH9pCCK-E/`

Part 1 of the B550 VRM series (part 2, US$140-170, is not in this repo; part 3 is video 26).
Boards without a VCore VRM heatsink were skipped: the creator says they should only run 65 W TDP parts and should be avoided "at all costs".

## Test setup

- Corsair Obsidian 500D: one rear 120 mm exhaust, two top 140 mm exhausts, front H150i RGB Pro XT 360 mm radiator with three 120 mm intakes.
- Corsair RM850X, 32 GB Vengeance RGB Pro DDR4-3200.
- **21°C room**, held constant with a thermocouple next to the system; absolute temperatures, not delta over ambient.
- K-type thermocouples (eight probes), **peak rear PCB temperature** reported.
- Blender stress test; latest BIOS available at the time; only XMP changed for stock runs; maximum LLC for the overclock run.
- The creator calls these conditions "best case".

| Config | CPU | CPU load |
|---|---|---|
| 1 | Ryzen 7 3700X, stock | about 85-90 W |
| 2 | Ryzen 9, stock (see caption note) | up to 140 W |
| 3 | Ryzen 9 3950X, stock | about 140 W, lower voltage so slightly more current |
| 4 | Ryzen 9 3950X, 4.3 GHz all 16 cores at 1.375 V | up to 200 W |

**Caption note:** in this video the auto-captions render the config 2 CPU as "ryzen 9 3100x" and later "1300x", "3800x" and "3150x", none of which is a real Ryzen 9.
Video 26 reads the same setup script and names it the Ryzen 9 3900X, but this transcript never states the model legibly.

## Boards and prices (US$, August 2020)

| Board | Price | VCore VRM (as narrated) | Notes |
|---|---|---|---|
| Gigabyte B550M DS3H | US$95 | 5 phases; ON Semi 4C10N high side, 2x 4C06 low side; one inductor per phase | Very basic heatsink; no USB 3.2 Gen 2 |
| Gigabyte B550M Aorus Elite | US$110 (US$15 over the DS3H) | Same as DS3H | Bigger heatsink over the I/O cover, pre-installed I/O shield |
| ASRock B550M Pro4 | US$115 | 6 phases: uPI UP9505P, 3 signals doubled by UP1916S; Sinopower SM4337 high side, low-side part number garbled in captions ("sm336") | Massive heatsink; ALC1200; USB-C Gen 2. Same VRM as the ATX B550 Pro4 and the B550 Phantom Gaming 4 (smaller heatsink, expected slightly worse, not tested) |
| MSI B550M Pro-VDH WiFi | US$125 | 4 phases; 2x ON Semi 4C029 high side, 2x 4C024N low side | Intel AC3168 Wi-Fi (not Wi-Fi 6); heatsink 22 mm tall, 104 g |
| MSI B550M Bazooka | US$130 | Same as Pro-VDH | No Wi-Fi, no VGA; heatsink 38 mm tall (+73%), 178 g (+71%); VRM design copied from the B450 Tomahawk |
| Gigabyte B550M Aorus Pro | US$130 (US$20 over the Elite) | 10 phases: 5 signals doubled by ISL6617A; ON Semi 4C10N high, 4C06 low | ALC1220-VB; big heatsinks |
| Asus Prime B550M-A (WiFi) | US$135 | 4 phases; Vishay SiRA14DP high side, 2x SiRA12 low side | Small heatsink; ALC887; most expensive board here |

## Results: peak VRM temperature (°C, 21°C room)

| Board | 3700X (85-90 W) | Ryzen 9 stock (140 W) | 3950X stock (~140 W) | 3950X 4.3 GHz 1.375 V (200 W) |
|---|---|---|---|---|
| MSI B550M Bazooka | 49 | 60 | 68 (+8) | 94 |
| MSI B550M Pro-VDH WiFi | not stated, slightly above Bazooka | 71 | 76 | 104 |
| ASRock B550M Pro4 | not stated, "comparable to the MSI boards" | 76 | 81 | 105 |
| Gigabyte B550M Aorus Pro | "almost 60" (Gigabyte boards) | 74 | 86 | not stated (passed, no throttle or crash) |
| Gigabyte B550M Aorus Elite | "almost 60" (Gigabyte boards) | 82 | 88 | not stated (passed, no throttle or crash) |
| Gigabyte B550M DS3H | "almost 60" (Gigabyte boards) | 89 | 96 | not stated (passed, no throttle or crash) |
| Asus Prime B550M-A | 70 | 103 | 109 | **Crashed** a few minutes in; could not be stabilized |
| Reference: MSI B350 Tomahawk | Gigabyte boards "not too much better" | 103 | — | — |
| Reference: MSI B450 Tomahawk | — | up to 11 above the Bazooka | — | — |

- The Bazooka's 3950X stock value is narrated as "rise by 8 degrees" from 60; the Pro-VDH's as "5 degrees" to 76.
- MSI's onboard VRM sensor matched the thermocouples on the Bazooka, B450 Tomahawk and Pro-VDH.
- Creator's explanation for the Bazooka beating the B450 Tomahawk: 2 oz copper PCB, better thermal pads, better inductors cooled by the heatsink, and slightly lower voltages (onboard reporting, which "isn't always known to be super accurate").
- Aorus Elite vs Aorus Pro differ by 8°C on the Ryzen 9 stock numbers here; video 26 describes the same gap as 7°C.

## Creator's conclusions

- No board was a disaster: all worked up to the stock 3950X.
- **Asus Prime B550M-A: avoid "at all costs"** at US$135, even the non-Wi-Fi version; fine for gaming and 65 W CPUs; "at under a hundred dollars it might be worth considering".
- **Gigabyte B550M DS3H (US$95):** good for the price, but "I wouldn't recommend it for anyone running in high ambient environments"; keep it stock with a Ryzen 9.
- **ASRock B550M Pro4:** US$20 more than the DS3H, drops Ryzen 9 stock VRM temps from 89 to 76°C, adds USB 3.2 Gen 2 Type-C, better audio, more SATA.
- Gigabyte Aorus Elite (US$110) is outclassed by the Pro4; the Aorus Pro is outclassed by the cheaper Pro-VDH WiFi and "blown out of the water" by the Bazooka.
- **Best value: MSI B550M Pro-VDH WiFi, then ASRock B550M Pro4.**
- **MSI B550M Bazooka (US$130):** the pick for a future Ryzen 9 or overclocking; "even in a warmer environment this board will have no issue handling the 3950X".
- Avoid overclocking a Ryzen 9 on the Pro-VDH or Pro4 (104-105°C).
- ASRock blacklisted Hardware Unboxed after the Z490 coverage, so ASRock boards were bought with Patreon money.

## Relevance to the build

- The AM4 option (5700X3D/5600X3D) is a ~105 W TDP part; its package power cap of about 142 W sits close to the 140 W stock Ryzen 9 column here (general knowledge, not from the video).
  X3D chips cannot be all-core overclocked, so the 200 W column does not apply (general knowledge).
- A Blender all-core load is harsher than gaming; in games the VRM load will be lower (inference).
- **40°C room:** adding the ~19°C ambient gap to the Ryzen 9 stock column gives roughly Bazooka 79, Pro-VDH 90, Aorus Pro 93, Pro4 95, Aorus Elite 101, DS3H 108, Prime B550M-A 122°C (inference; assumes VRM temperature tracks ambient one to one).
- For a 5700X3D in a hot room: MSI B550M Bazooka or Pro-VDH WiFi, or ASRock B550M Pro4; avoid the Asus Prime B550M-A and the DS3H (the creator himself rules the DS3H out for high ambient).
- 2020 US prices and BIOS: check current Brazilian prices, and that the board ships with or can flash a BIOS supporting Ryzen 5000 X3D.
