# Memory

The memory picks: capacity, speed and price.
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| Builds A, B, C | 32GB (2x16) DDR5-5200 CL40, Corsair CMK32GX5M2B5200Z40 (3,878.87) | R$ 1,820 under DDR5-6000 CL30. An X3D loses about 4% on it (videos 145, 168); a non-X3D loses 0.4% when the GPU is the limit (video 147) and 12-17% when the CPU is (videos 145, 167, 168, on a 7700X) |
| Build D | 32GB (2x16) DDR4-3200, Corsair CMK32GX4M2E3200C16 (2,203.15) | The 32GB floor on AM4, R$ 1,675.72 under the DDR5-5200 kit; DDR4-3200 to 3800 is worth 2% on a 5800X3D (video 168), and 3200 CL14 to 4000 CL15 at most 1% on Ryzen 5000 (video 314, 2020) |

- **For CPU-bound games buy the X3D, not the memory:** the 7800X3D step costs R$ 630.00 and makes the kit matter by 4%; DDR5-6000 CL30 costs R$ 1,820 and returns 12-17% at most on a non-X3D.
- **No build with 16GB (the user's rule, 2026-11-27):** 16GB is not enough for 2026 games, even as a stopgap. An 8GB card leans on system RAM (video 74), and Daniel Owen advises against dropping to 16GB before cutting elsewhere (video 219). 8GB of RAM is not viable (videos 70, 74). Hogwarts Legacy uses 22GB and shows frame-time spikes on 16GB, and over half a dozen games sit near or over 16GB at 1440p max settings (video 285).
- **Alternatives:** DDR5-6000 CL36 (4,589.00, R$ 710 more) matches DDR5-6000 CL26 in every game tested; DDR5-5200 CL40 trails it on a 9700X by a few frames in Siege, about 10% in Marvel Rivals, 8-10% in Horizon Zero Dawn and up to 17%, and on a 9800X3D by up to 7% in one game and nothing in Cyberpunk and Siege (video 283). It is the cheaper fix for a non-X3D build that plays CPU-bound games. DDR5-6000 CL30 (5,699.00) adds nothing over it in that test.
- **An X3D on 5200 CL40 against a 7600X on 6000 CL36:** on the same board the X3D costs R$ 80.13 less and should stay about 8% ahead (inference from sheet 14 and videos 168, 283), so build C keeps the X3D.
- **DDR4 for build D:** DDR4-3200 CL16 was Ancient Gameplays' value pick on a Ryzen 5 3600 (2020); faster or tuned kits mostly lift 1% lows in CPU-bound games at high FPS, and nothing at 60 FPS or 4K (video 323). Build D's kit is DDR4-3200.
- **EXPO Ultra Low Latency (2026):** AMD claims +4% in games over standard EXPO on a non-X3D CPU and next to nothing on an X3D, with DDR5-6000 CL26-36 kits that need AGESA 1.3.0.1 or later; a booth claim, not a test (video 322).
- **40°C:** DDR5 runs hot; keep case airflow over it (video 167). A CL36 kit peaked at 60°C after an hour of Prime95 and 41°C with a fan over it, and Hardware Unboxed has seen instability above 70°C (video 283), a level a 40°C room reaches without airflow (inference).

- DDR5-6000 CL30 worked on every B850 tested. DDR5-8000 failed on 4 boards (video 14).

**Capacity: 32GB in every build:**
- 16GB matched 32GB and 64GB in 12 of 13 games at 4K on a 9800X3D + RTX 5090 with Chrome and Discord open; Mafia: The Old Country needs about 20GB and ran "really terrible" on 16GB (video 74).
- 16GB matched 32-64GB in every spoken result on an RTX 5070 at DDR5-6000 CL36, except Need for Speed at 4K with apps open (video 70).
- An 8GB GPU changes the answer: in Spider-Man 2 with 16GB RAM the 16GB RX 9060 XT gave +35% average and +70% 1% lows over the 8GB card, which leaned on system RAM; in Marvel Rivals 16GB RAM spilled to the page file (video 74).
- 8GB RAM is not viable: every game stuttered (video 74), and three games would not launch (video 70).
- Both creators call 32GB the sweet spot and 16GB acceptable for a tight budget (videos 70, 74). The user's rule rejects 16GB anyway (2026-11-27): their averages hide the games that need more, Mafia: The Old Country at about 20GB (video 74) and Hogwarts Legacy at 22GB (video 285), and both tests are of games already out, not the 2026 releases.
- More capacity tests: on a 7800X3D with an RTX 4090 at 1440p max settings, Hogwarts Legacy uses 22GB and Ratchet & Clank 14.7GB; held to 16GB, Hogwarts shows frame-time spikes and traversal stutter, and at 8GB its 1% lows collapse; Discord and a 4K YouTube tab add about 2GB (video 285, DDR5). On DDR4-3200 CL16 in 2022 games, 16GB matched 32GB in averages with 25 browser tabs open, and 8GB lost about 5 FPS in Horizon Zero Dawn at 1080p (video 284; CPU and GPU not named). The 5500X3D's weak 1% lows in Baldur's Gate 3 and Spider-Man 2 are put down to DDR4 bandwidth (video 270).
- A 32GB DDR5-6000 CL30 kit went from US$115 in October 2025 to US$490 in February 2026, and DDR4 rose too, "no longer a viable option" for Hardware Unboxed (video 283).
- Rule for the build: 32GB (2x16) in every build, the user's rule (2026-11-27). Buy it as one 2x16 kit: four sticks run slower on AM5 (general knowledge) and gave odd results in video 70.
- GN reports RAM up to 500% pricier than a month earlier (video 05), and the memory crisis also lifted 16GB GPU prices (video 15). **This may tip the balance to AM4.**

| Date | 32GB DDR5 | 32GB DDR4 | Source |
|---|---|---|---|
| Dec 2025 | about US$350 (16GB 2x8 about US$200) | — | video 74 |
| Jul 2026 | from US$400 | from US$190 | video 22 |
| 2026-11-19 (Brazil) | R$ 4,190.00 DDR5-5200 CL40 (Corsair Vengeance, pick); R$ 4,655.00 DDR5-6000 CL36; R$ 5,499.99 DDR5-6000 CL30; R$ 6,459.99 Kingston Fury Beast 6000 CL30 | R$ 2,203.15 (Corsair Vengeance LPX 3200 CL16) | sheet 02 |

- In Brazil a 16GB (2x8) DDR5-6000 CL30 kit costs R$ 5,354.50, almost the price of 32GB (sheet 02), so the 16GB stopgap saved nothing at that date. On 2026-11-23 a 16GB (2x8) DDR5-5200 kit costs R$ 2,499.99, R$ 1,378.88 under the 32GB kit (sheet 15): the stopgap now saves money, and still loses to 16GB of DDR4 at R$ 1,099.99.
- **Pick changed on 2026-11-19 to DDR5-5200 CL40** (Corsair Vengeance CMK32GX5M2B5200C40, R$ 4,190.00; the gray CMK32GX5M2B5200Z40 is R$ 4,033.53 at a single store), at the user's call on value: R$ 1,310 less than DDR5-6000 CL30 and R$ 465 less than 6000 CL36 (sheet 02).
  Timings 40-40-40-77 at 1.25 V; meupc.net does not say whether either kit carries an EXPO profile.
**DDR5 speed on Zen 4 (videos 145-149):**

| Source | CPU, GPU | Comparison | Result |
|---|---|---|---|
| video 145 (HUB, 2024) | Ryzen 7 7700X, RTX 4090, 1080p | DDR5-5200 (spec) vs 6000 CL30 | **+12%** for 6000 over 13 games; +17-22% in Hogwarts, Spider-Man, Homeworld 3, Baldur's Gate 3; Hogwarts 1% lows +29% |
| video 145 | Ryzen 7 7800X3D, same | same | +4% |
| video 146 (AG, 2023) | Ryzen 7 7700X, RX 7900 XTX | 4800 CL38 to tuned 6000 CL30 | 17-27% in CPU-bound games; average about 20 FPS at 1080p, +13% at 1440p; 5200 CL40 figures on screen only |
| video 147 (eTeknix, 2022) | Ryzen 5 7600X, RTX 3090 | DDR5-5200 vs 6000 | **+0.4%** game average; +8.3% in Cyberpunk; Shadow of the Tomb Raider lower on 6000 |
| video 167 (HUB, 2023) | Ryzen 7 7700X, RTX 4090, 1080p | 5200 CL36 vs 6000 CL30 | +12% over 8 games; 6000 CL40 loses 6-12% to CL30; tuned 5200 close to tuned 6000 |
| video 168 (HUB, 2023) | 7950X3D / 7700X, RTX 4090, 1080p | 5200 CL40 vs 6000 CL30 | **+4% / +17%** over 7 games |
| video 281 (AG, 2025) | Ryzen 7 9700X / 7900X3D, GPU not named | 5600 CL32 to tuned 6200 CL32 | **+9% / +2%** over 16 tests (X3D 1% lows +6%); CS2 and Fortnite barely move; most of the gain comes from sub-timings |
| video 283 (HUB, 2026) | Ryzen 7 9700X / 9800X3D, GPU not spoken | 5200 CL40 vs 6000 CL36 and 6000 CL26 | 9700X: a few frames in Siege, about 10% in Marvel Rivals, 8-10% in Horizon, up to 17%; 9800X3D: up to 7% in Horizon, level elsewhere; CL36 equals CL26 |
| video 166 (HUB, 2025) | Ryzen 7 9700X | 5600 CL38 to 8000 and 6000 CL26-CL40 | CS2: a few percent; CL26 typically 4-5% over CL30 |
| video 148 (LTT, 2026) | 9800X3D, 9950X, 14900K, 285K | 4800 to 8400 | "almost no difference" at typical settings; no numbers spoken |
| video 149 (Jayz, 2024) | i9-13900K, RTX 4080 Super | 4800 CL40 vs 7200 CL34 | Shadow of the Tomb Raider -7% at 1080p, -5% at 1440p, 0% at 4K; nothing once RT made it GPU-bound |

- **Sources disagree on a non-X3D Zen 4 CPU:** about 12% in CPU-bound 1080p tests on an RTX 4090 (video 145) vs 0.4% on a 7600X with an RTX 3090 (video 147).
  The gap tracks how CPU-bound the test is: the slower the GPU and the higher the resolution, the smaller the loss (videos 145, 146, 149).
- The Ryzen 5 7600 is non-X3D Zen 4 like the 7700X and 7600X, so expect it inside that 0-12% range, near the low end with an RX 9060 XT 16GB or RX 9070 GRE at 1080p/1440p, and toward the high end at 1440p high refresh (inference).
- **An X3D upgrade later cuts the gap to about 4%** (video 145; "maybe 5% at most", video 146; video 148), so the DDR5-5200 kit ages well with an X3D.
- **Price decides at 2026 prices:** both 2022-2024 "buy 6000 CL30" verdicts rest on a small premium (videos 145, 146); at a US$200-300 premium LTT can no longer recommend fast RAM (video 148), and in Brazil the 6000 CL30 kit costs 31% more (sheet 02).
- **Rule:** keep DDR5-5200 CL40 for the 1080p/1440p builds with the 9060 XT 16GB or 9070 GRE; at 1440p high refresh with the 9070 XT, where the CPU sets the frame rate (video 45), take an X3D, which loses about 4% on this kit, before DDR5-6000 CL36 (R$ 710 more on 2026-11-23, sheet 15) or CL30.
- The DDR5-5200 CL40 against 6000 CL36 gap is measured on a 9700X and a 9800X3D (video 283), not on a Ryzen 5 7600X. Untested here: whether this 5200 kit runs 6000 by hand.
