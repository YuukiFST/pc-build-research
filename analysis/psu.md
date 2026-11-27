# Power supply

The power supply picks and every unit tested in the notes.
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| Every build | Pichau Cluster 750W, Gold, ATX 3.x (445.99) | Hotspot 69-71°C at 100% and 73-75°C at 110%, 21-23 mV of 12 V ripple, clean OPP at 923 W and a passed 200% excursion (video 97); 29.52 mV and OPP at 123% in a 41.9°C run on Cybenetics (sheet 06). The best-tested unit on sale in Brazil |

- **Sizing:** the RX 9070 XT averages about 310 W with spikes to 426 W (videos 41, 156), and partner cards ask for 750-900 W (video 191); with a 90-120 W CPU the build draws about 450 W, 60% of a 750 W unit (inference).
- **What the Cluster lacks:** a hot-box test, a long warranty (1 year at review, video 97), and agreement on 5VSB ripple: 47.94 mV on Cybenetics, near the ATX 50 mV limit, against 13-14 mV at TecLab (sheet 06, video 97). TecLab advised its OEM. The 850 W model reads 15.7 mV on 5VSB at 110% load at TecLab (video 311), in line with TecLab's 750 W figure but on another unit.
  **Which method to follow:** Cybenetics, for this rail. It has no stake in the unit, publishes its procedure and repeats the figure at 230 V (46.09 mV), while TecLab advised the OEM and its live does not state the load on the standby rail. So the 5VSB ripple is taken as 47.94 mV: inside the ATX 50 mV limit, above TecLab's own 35 mV pass line for minor rails (video 97). The 12 V rail, which feeds the CPU and the GPU, agrees in both labs at 21-30 mV. No unit with a store price has a cleaner record (table below), so the Cluster stays, and the Montech Titan PLA 750W is the unit to check first when it returns to stock (sheet 07).
- **Use 220 V where the outlet allows:** efficiency rises (video 104; 90.4% at 230 V for the Cluster, sheet 06) and low mains voltage cuts the overload margin (video 121).

**Alternatives.**
- **Montech Titan PLA 750W:** the best 45°C hot-box result on record (sheet 07); sold out in Brazil on 2026-11-19.
- **Duex Pulse 800W:** as cool as the Cluster, 69-70.8°C at 100% and 71.8-74°C at 110% (video 137); no store price. The Duex Pulse 850W reads 71-73°C at 100% and 74-75°C at 110% with 22 mV on 12 V, a clean OPP at 1,150 W (+35%) and passed ATX 3.1 excursions, on a pre-retail sample (video 312); it has no store price either.

**Rejected.**
Cooler Master MWE Gold 750 V3 (369.99; 65.5 mV of 12 V ripple at 115 V and 58.91 at 230 V, against TecLab's 60 mV pass line, with no hot overload test, and its 850 W sibling reaches 112.5°C on the heatsinks at full load in a 45°C box; sheets 05, 06, 07; build D used it until 2026-11-27),
Gamemax GX700 (379.99; 94-97°C at 100% and 102-104°C at 110% in a 25°C lab; video 112),
Rise Mode Zeus 650 (354.90; 83% efficiency and a double-forward design with OPP at +25%; video 106),
XPG Kyber 750 (over-temperature trip at rated load, 85°C bulk capacitor, 13.7 ms hold-up; videos 93, 99, 310, sheet 06), be quiet! System Power 11 (old platform, weak in a 45°C hot box on its 550 W sibling; sheet 07), Thermalright SG-750S (no test data), and every unit in "Avoid" below.

Evidence: 52 videos (93-144), almost all TecLab live bench tests from Brazil (2016-2026), so models and R$ prices are Brazilian-market.
GPU board power: RX 9070 224 W, RX 9070 XT 310 W, RTX 5070 231 W (video 41); Arc B580 141-170 W in games, 241 W transient, 600 W+ PSU recommended (videos 51, 52); Ryzen 5 7600 88 W all-core (video 34).
Estimated peak draw of the build: about 300-450 W depending on the GPU (inference), so a 650-750 W unit runs near 50-65% load.

**Pick spec: 650-750 W, 80 Plus Gold (or a measured Gold-level Bronze), LLC + DC-DC, 105°C Japanese or Nichicon primary capacitor, a clean OPP shutdown in TecLab's ramp, and the lowest hotspot available.**
Bought at 220 V where the outlet allows: at 50% load the CM MWE 650 White reads 91.3-91.6% at 230 V vs 89.6% at 115 V (video 104).

**How TecLab judges** (videos 97, 117): 12 V ripple under 60 mV to pass and under 30 mV for "excellence" (ATX allows 120 mV); minor rails under 35 mV (ATX 50 mV); 0.2-point efficiency tolerance; 110% load is mandatory; then a ramp until the unit shuts down, where a clean OPP shutdown passes and burning, smoke or losing regulation without shutting down fails.
Tests run at 115 V and about 24-26°C ambient. Only video 109 runs a 50°C chamber, and only videos 104, 109, 121 and 123 test 90 V input.

**Conflicts of interest:** the TecLab hosts work for or with Galax (videos 93, 94, 98, 100, 102, 125, 97), TecLab co-designed the Galax TecLab Edition (videos 93, 94), the Galax GL500S (video 125) and the "Mac One" line (video 144), advised the King Power OEM behind the Pichau Cluster (videos 97, 311), advised the Rise Mode Zeus 500 design (video 136), took part in the Duex Pulse project, which carries its seal (video 137), and its seal on Gamdias boxes is paid (video 102).
Galax and Pichau results are TecLab's own measurements, but weigh their verdicts with that in mind.

### Candidates for this build (650-850 W)

| Unit | Rating | Eff. at 100% | 12 V ripple 100% / 110% | Hotspot 100% / 110% | Overload | R$ (date) | Verdict | Source |
|---|---|---|---|---|---|---|---|---|
| **Pichau Cluster 750W** | Gold, ATX 3.x, native 12VHPWR | 88.8-88.9% | 21-22 / 23 mV | **69-71 / 73-75°C** | clean OPP 923 W (+23%); 200% excursion passed | not stated (2025-03); 1-year warranty | "impeccable" | video 97 |
| Galax TecLab Edition 900W | Gold, ATX 3.1, 12V-2x6 | 88.15% | 18.3 / 20 mV | 103 / 109°C | clean OPP ~1083 W (+20%) | KaBuM exclusive, no price (2024-09); 5 y | approved | video 93 |
| Gamemax GX700 | Gold, ATX 2.x | 88.3-88.4% | 37.6 / 40 mV | 94-97 / 102-104°C | shutdown ~1080 W (+55%), restarted | not stated (2024-01) | "super aprovada" | video 112 |
| Gamemax GX750 | Gold, modular | 87.1-87.2% | 30-31 mV | 103-105 / 107-108°C | shutdown 1065 W (+42%) | 489.99 KaBuM (2023-12-07) | approved | video 113 |
| Gamemax GX600 | Gold, DC-DC | "near Platinum" | 58.5 / 63.8 mV | 85 / 92°C | clean ~1000 W (+66%) | about 369 viewer offer (2023-11) | approved | video 116 |
| Gigabyte P750GM | Gold | about 89% | 24.5 mV / n.s. | 85-87 / 92.8°C | safe shutdown 895 W (+19%) | not stated (2021-08) | approved | video 108 |
| Super Flower Leadex III Gold 650 | Gold, modular, 5 y | 88.5-88.7% | 23-25 mV | 109-111 / 118-119°C | clean OPP 850 W (+31%); 110% at 90 V passed | 721-747 Terabyte (2021-01) | "exemplar" | video 121 |
| MSI MAG A850GL | Gold, ATX 3.0 | 88.2-88.3% | 32-35 mV | 117-121°C | 200% excursion passed | 589.91-709 KaBuM (2024-01/03) | approved | video 114 |
| Rise Mode Zeus 650 | no cert ("Bronze" in name), King Power, DC-DC | 83% | 16 / 20.5 mV | 92-94 / 102-103°C | shutdown 812 W (+25%) | KaBuM, no price (2024-05) | approved + "Chora na linguiça" seal | video 106 |
| Gamdias Cyclops 750B | Bronze + Cybenetics, non-modular | 84.85% | 34.9 / 42 mV | 92 / 105°C | clean OPP 921 W (+23%) | 339 launch (2024-03) | approved, paid TecLab seal | video 95 |
| Duex Pulse 800W | Cybenetics Gold, ATX 2.x | 88.6-88.7% | 20-22 mV | 70 / 74°C | clean ~1095 W | not stated (2024-09); pre-production sample | "with eyes closed" | video 137 |
| Galax Omega 850W | Cybenetics Gold, ATX 3.0, 5 y | 89.7-89.9% | 28.5 / 30.9 mV | 82-84°C | clean OPP 1306 W (+54%) | Pichau exclusive, no price (2024-03) | "impeccable" | video 100 |
| Pichau Nidus 850W | Gold, CWT, 12VHPWR | 87.7% | under 20 mV | 95-96 / 105-106°C | clean OPP ~1100 W | 849 (2023-05-19) | "with honours" | video 101 |

- **Best match for a 40°C room: Pichau Cluster 750W** (video 97): with the Duex Pulse 800W the lowest hotspot of the 650-850 W units, Nichicon 105°C primary, LLC + DC-DC, clean OPP and native 12VHPWR. Weak points: 1-year warranty at review time, and TecLab advised its OEM. Duex Pulse 800W shares the OEM and runs as cool (70 / 74°C) but lacks 12VHPWR (video 137).
- **Value alternatives:** Gamemax GX700/GX750 Gold (videos 112, 113) and the Rise Mode Zeus 650 with low ripple and a Chemi-Con primary (video 106); Gamdias Cyclops 750B at R$339 for a tight budget (video 95).
- **Pichau Cluster 850W (video 311, TecLab live, 2024-11-22, 115 V, 25.3°C):** 88.4% at 100% load with 20-21 mV on 12 V and a 79-80°C hotspot; 87.4% at 110% with an 85-87.2°C hotspot and 15.7 mV on 5VSB; clean OPP at 1,130 W (+33%); ATX 3.x excursions passed at 160%, 180% and 200%. King Power OEM, Nippon Chemi-Con 105°C primary (video 97 reads Nichicon on the 750 W), rifle-bearing fan, warranty not printed on the box. It runs about 10°C hotter than the 750 W, so the 750 W stays the hot-room pick. The Genesis and the Stardust 650W were shown, not tested.
- **Brazilian prices quoted in the videos are 2021-2025 and stale.** On 2026-11-19 meupc.net listed the Pichau Cluster 750W at R$ 445.99, Gamemax GX700 R$ 379.99, Rise Mode Zeus 650W R$ 354.90 and MSI MAG A850GL R$ 699.00; the Gamemax GX750 had no store price, and the Duex Pulse 800W, Galax Omega 850W, Leadex III Gold 650 and Gamdias Cyclops 750B were not listed (sheet 02).
  meupc.net lists only the Duex Pulse **Pro** line. Video 140's description lists a "Duex Pulse Pro 800W (Cybenetics Gold, TecLab)", which may be the unit of video 137; until that is confirmed it does not replace the Pulse 800W.
- **Cheaper 750 W units (sheet 05, 2026-11-19, Black Friday prices):** Thermalright SG-750S R$ 339.99 (Gold, 1 y), Cooler Master MWE Gold 750 V3 R$ 369.99 (Gold, 5 y), be quiet! System Power 11 U 750W R$ 379.99 (Bronze, 5 y), XPG Kyber 750W R$ 389.99 (Gold, 1 y), all R$ 56-106 below the Cluster.
  None has a TecLab test; Cybenetics covers two of them (sheet 06), and the Cluster stays the hot-room pick.
- **Cybenetics, 750 W, 115V (sheet 06):**

| Unit | Avg efficiency | Noise | 12V ripple, full load | OPP hot | Hold-up / PWR_OK | Bulk cap | Score (rank of 1,216) |
|---|---|---|---|---|---|---|---|
| **Pichau Cluster 750W** | 88.37% | 27.51 dBA | **29.52 mV** | **123.29% @ 41.9°C** | 21.7 / 18.9 ms | not listed | 78.92 (815) |
| Cooler Master MWE Gold 750 V3 (as GXII 750W) | 89.25% (Platinum) | **24.27 dBA** | **65.50 mV** | not tested | 22.7 / 19.0 ms | not listed | 78.02 (865) |
| XPG Kyber 750 | 88.92% | 29.50 dBA | 40.73 mV | 129.09% @ 37.65°C | 15.3 / 13.7 ms | **Teapo, 85°C** | 76.38 (922) |
| XPG Kyber II 750W | 88.86% | 29.32 dBA | 30.64 mV | 118.65% @ 43.5°C | 18.8 / 14.7 ms | Toshin Kogyo, 105°C | 83.43 (477) |

- The Cluster's Cybenetics ripple and OPP agree with TecLab's 21-22 mV and 923 W (video 97); its weak points there are a 140 A inrush and a rifle-bearing fan without semi-passive mode (sheet 06).
- The MWE Gold 750 V3 is quieter and more efficient, but its 12V ripple is over twice the Cluster's and above TecLab's 60 mV pass line (videos 97, 117; applying one lab's threshold to another lab's number is inference), and its OPP was not tested hot.
- The MWE Gold 850 V3 in use (video 313, December 2025): 368-390 W at the wall while gaming with an RTX 5070, "extremely silent" by ear, R$ 311 at KaBuM! on Black Friday 2025. It is an owner's report with no bench measurement, and the 750 W model is not mentioned.
  It is the value alternative with the longest warranty, not a hot-room upgrade.
- The Kyber 750 report confirms the 85°C Teapo bulk capacitor TecLab criticised (videos 93, 99) and a 13.7 ms PWR_OK hold-up, under the ATX 16 ms minimum (general knowledge): avoid it.
  The Kyber II fixes the capacitor but the store unit (KYBER750G-BKCTW, "KYBER SuperFrame") is probably the first Kyber (inference).
  TecLab's first live on the unit, sold in the "Kyber SuperFrame" box (video 310, 2023-11-07, 115 V, 25.2°C): it shut down at least three times after 11-12 minutes at 750 W with the hotspot at 147-152°C, and also tripped near 700 W; 12 V ripple 60-68 mV, 5VSB "almost 50 mV", efficiency falling from 88.3% to 87.7% as it heated. The store listing claimed a 105°C primary where the unit has an 85°C Teapo. That name ties the store unit to the first Kyber, though the part number is never spoken.
- Thermalright SG-750S and be quiet! System Power 11 have no Cybenetics entry.
- **Tom's Hardware hot box, about 45°C (sheet 07):** the closest lab condition to a 40°C room in any source here; it reports heatsink temperatures, not TecLab's hotspot, so the °C do not compare across labs.
  - Montech Titan PLA 750W (Seasonic): 77 / 82.5°C heatsinks at 750 W, 26 mV max ripple, OPP 146% hot, 10-year warranty, Editor's Choice. Sold out at TerabyteShop on 2026-11-19; the 1000 W model costs R$ 1,299.98 at KaBuM!.
  - MWE Gold 850 V3 (same Lite-On series as the 750 V3): 79°C heatsinks at 400 W, 86°C at 600 W, 112.5°C at 850 W; 52 mV ripple; "thermally stressed in harsh environments". At the build's 300-450 W, the 750 V3 carries a larger share of its rating and likely runs hotter (inference).
  - System Power 11 550W: old HEC platform, Teapo bulk cap, sleeve-bearing fan, 86°C heatsinks at full load, efficiency down 1.7% in the hot box. The 750 W model is untested (inference from the sibling).
  - No Tom's review exists for the Pichau Cluster, XPG Kyber 750, Thermalright SG-750S or MWE Gold 750 V3.

### More tested 550-1000 W units

Approved or tested units that are not candidates today: no store price here, outside 650-850 W, or hotter than the picks.

| Unit | Result | Source |
|---|---|---|
| C3Tech Gaming 650 | 84.4%, 22 mV, 75.6°C at 100%, TK capacitors on both sides, 5-year warranty; short test with no overload ramp. The coolest unit after the Cluster and the Duex | video 139 |
| Gamdias Cyclops 650 | 84.2%, 33 / 37.5 mV, 85.8 / 91.3°C, OPP at 804 W | video 102 |
| Cooler Master GXIII 850 | 87.6%, 48 / 58.5 mV, 83-88°C, 10-year warranty; the first unit tested failed Gold efficiency | video 103 |
| Gamemax GX800 | 51.5 / 53 mV, 90-97 / 97-99°C | video 111 |
| XPG Kyber 850 | 40.6 / 43 mV, 125 / 129°C | video 99 |
| Cooler Master MWE 650 White | 56 / 59 mV, 89-90 / 103°C, 85°C Capxon primary | video 104 |
| Pichau Nidus 650L | 40 / 64 mV, 113-114 / 128-130°C | video 107 |
| Corsair CX650 | 70-72 mV at 110%, clean OPP at about 830 W | video 122 |
| Husky Sledger 850 and 950 | over 88%, 18-21 mV, no temperature reading | video 142 |
| Galax Cybercore 1000 | 90.16%, 24-25 mV; oversized for these builds | video 96 |
| Rise Mode Elektra 650 | 82%, 27 / 32 mV | video 138 |
| Husky 650, KBM FN650, Corsair CX600, PCYes Electro V2 | teardown or real-use only, or no measurement in the note | videos 105, 126, 140, 143 |

### 40°C and low-voltage evidence

- The only hot-box test: Gamemax GX 850 at 50°C ambient. Hotspot reached 156°C near 92 V, 12 V ripple lost control at 90 V, and the unit died at about 1,040-1,080 W after about 18 minutes; at 115 V it held 87-88% at 850 W. The XPG Kyber 850 in the same chamber spiked to 200-300 mV ripple at 90 V and 144°C; it later shut itself down in overload, at about 115 V and 1,040 W, and survived (video 109).
- At 25°C the same kind of unit's hotspot rose about 45-50°C going from 115 V to 90 V (video 109).
- Leadex III Gold 650 and Leadex 550 held 110% load at 90 V for about 5 minutes (hotspot 141-143°C and about 129°C) (videos 121, 123). At 90 V the Leadex III's protection tripped at about 750 W against 850 W at 115 V: low mains voltage cuts the overload margin (video 121).
- Inference: in a 40°C room the case air passes heat 1:1 to the parts (video 87), so units that already sit above about 110°C at 100% in TecLab's 25°C lab (MSI A850GL 117-121°C, Montech Beta 650 122°C, XPG Kyber 850 125°C, XPG Pylon 650 123-128°C, Silverstone Viva 650 123°C, Pichau Nidus 650L 113-114°C, Gamer Ninja 148-150°C at 110%; videos 99, 107, 114, 118, 127, 128, 134) leave the least margin; running the PSU at 50-65% load and on 220 V lowers both heat and stress.

### Avoid (failed or weak in TecLab's tests)

| Unit | Problem | Source |
|---|---|---|
| Montech AP650 | 12 V ripple about 100 mV at 100%, 150 mV at 110%, 141-174°C, collapse at 860 W with no shutdown; not approved | video 129 |
| Corsair CV650 | 12 V ripple 93-94 mV (101-103 mV at 110%); fails TecLab's 60 mV line, passes ATX | video 117 |
| Aigo Storm S500 | 12 V ripple 60-70 mV, 3.3 V over 50 mV, 5VSB 90-100 mV: fails the ATX standard; no MOV | video 114 |
| Gigabyte P650B (rev 2.0) | rectifier bridge not touching its heatsink: hotspot 162-165°C at 100%, 180-190°C at 110%; lost control at about 820 W | video 120 |
| Gamemax GP 650 | burned at about 830 W after a shutdown at about 790 W | video 115 |
| Redragon RGPS 500 | no OPP; died at about 730 W with a shorted, unheatsinked bridge rectifier | video 135 |
| Pichau Nidus 550L | no OTP; died at about 710 W and lost 5VSB; hotspot 128°C at 110% | video 119 |
| Riotoro Venom 600, "RB" 650 W | Venom: no active PFC (PF 0.807), 143 mV; RB: smoke at 440 W | video 130 |
| Cooler Master MasterWatt 550 | 68-72 mV ripple; fell to 10.9 V at 700 W without shutting down | video 132 |
| Montech Beta 650, Gamer Ninja GN-650 | value-only verdicts: 122-125°C (Beta), 148-150°C at 110% (GN-650) | videos 127, 128 |
| XPG Kyber 750 | over-temperature protection tripped at 100% load, hotspot about 149-150°C; 85°C bulk capacitor | videos 93, 99 |
| Gamemax GX850 Pro | approved up to 110% (27 mV, 105-113°C), then died at 1,080 W with no OPP trip | video 110 |
| Cougar Atlas 600 | 59-61 mV at 100%, 80 mV at 110%, 520 mV and under 11 V past it with no shutdown | video 130 |
| 1STPLAYER DK 5.0 500W | 120-135°C, ripple about 400 mV near 620 W | video 131 |
| Silverstone ET500, Viva 650 | no shutdown in the ramp; Viva 64 mV and 123-133°C | video 134 |
| Deepcool DA500 | 85°C primary capacitor, 78 mV at 110% | video 133 |
| XPG Pylon 650 | ripple 78-94 mV, out of control past +21%; later batch has 12-13 secondary caps vs 21 in a 2021 sample | videos 118, 130 |

### Disagreements and caveats

- **Corsair CX650 "explodes" (Clube do Hardware thread):** TecLab's 2018 unit passed with a clean OPP at about 830 W and no explosion (video 122); the forum reports are the other side and are not tested here.
- **Gigabyte P750GM:** TecLab approved it and calls the Gamers Nexus explosion reports a batch problem (video 108); GN's own video is not in this repo.
- **XPG Pylon 650:** TecLab measured 78-82 mV, above Aris's (Cybenetics) 56.7 mV, possibly from a capacitor change between batches (videos 118, 130).
- **Component swaps:** retail Deepcool DA500 caps differ from the Cybenetics sample (video 133); XPG admitted an 85°C primary cap in the Kyber 750 advertised as 105°C (video 99). Certifications do not lock the internals (video 97).
- **"Bronze" in the name is not a certification:** Rise Mode Zeus 500/550/650 carry no 80 Plus listing (videos 106, 124, 136).
- **Wattage overkill is not needed:** an RTX 5090 averages about 510 W in Cyberpunk with 1,200 W transient peaks (video 141); the GPUs in this build draw 140-310 W (videos 41, 51), so 650-750 W is enough (inference).
