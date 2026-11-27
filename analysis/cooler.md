# CPU cooler

The CPU cooler picks.
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| Builds B, C, D | Thermalright Phantom Spirit 120 SE (404.94) | The cheapest dual tower priced in Brazil. None of 8 coolers from US$40 to over US$100 consistently beats it (video 04); on X3D CPUs most coolers sit within 3°C with identical clocks and FPS (video 07). 154 mm, under every case finalist's limit (sheets 10, 12) |
| Build A | Cooler Master Hyper 212 3DHP (169.99) | Cost cut: 94.24-97.85% of the FSP MP7 at 25 dBA on a 7900X, by version, and it cannot reach 30 dBA (sheet 11). Untested on the 5500X3D |

- **Why a dual tower on AM5:** the 7600X draws 116 W all-core (video 34) and over 100 W in some games (video 36), close to the 123 W where single towers sit 58-60°C over ambient (videos 84, 88, 90): about 98-100°C in a 40°C room (inference). A Ryzen 5 7600 on its box cooler reaches 98°C against 79°C on a Freezer 36 (video 173).
- **What the pick lacks:** only video 04 names the SE; videos 07 and 08 say "Phantom Spirit 120", and the EVO did not beat the Peerless Assassin 120 (video 84). No lab bench covers it (sheet 11). In an X3D gaming test it "loses ground to GPU heat in the case" (video 07).
- **Build A's cooler is the weakest link at 40°C:** a single tower at 68 W runs about 39°C over ambient (video 90), and the 5500X3D's power is unmeasured (video 69).

**Alternatives.**
- **ARCTIC Freezer 36 (239.99):** 99.00% of the FSP MP7 at 25 dBA on Hardware Busters (sheet 11), but weak on AMD in videos 08 and 84. Sources disagree.
- **Thermalright Peerless Assassin 120 Black (539.81):** the equal alternative, only if it drops below the SE (video 84).

- No cooler from US$40 to over US$100 consistently beats the Phantom Spirit 120 SE (videos 04 and 07).
- Phantom Spirit 120 EVO: 85°C vs 95°C for the Noctua NH-U12S (US$100) on an i9-14900K at 253 W (video 09).
- At 38 dB every cooler tested holds a Ryzen 5 7600X at 82°C or less (video 08), in a normal room.
- Below 90°C AM5 CPUs hold maximum clocks; the cooler does not change FPS (video 07).
- Arctic Liquid Freezer III 360: 46.7°C over ambient at 200 W, GN's best noise-normalized cooler in February 2024, US$130 (280: US$120) (video 28). The video tests no air coolers.
  A 7500F/7600 draws 88 W (video 34), far below 200 W, so the data does not justify an AIO for this build; the LF III is the AIO to look at if one is ever needed (inference).
- **Older GN rankings (videos 84, 88, 90):** best overall 2024 ID-Cooling Frozen A720 (US$55, 55.2°C over ambient at 200 W, 1°C ahead of the Peerless Assassin 120); best cheap SE-214-XT (US$15, 58°C over ambient at 123 W, cannot hold 250 W); best at equal noise Liquid Freezer III and Noctua NH-D15 G2 (US$150) (video 84). In 2023 the Thermalright Peerless Assassin (US$34) was best overall at 56°C over ambient at 200 W (video 88). The 2022 Deepcool AK400 (US$35) sat within error of the Assassin Spirit and NH-U12S Redux, 58-59°C over ambient at 123 W (video 90); Deepcool was banned from the US market in 2024 (video 84).
  None tests the Phantom Spirit 120 SE by name; the Phantom Spirit EVO did not beat the Peerless Assassin 120 and has louder fans (video 84). The Peerless Assassin 120 is the equal alternative if priced lower in Brazil.
  Single towers sit about 58-60°C over ambient at 123 W (videos 84, 88, 90), roughly 98-100°C in a 40°C room, past AM5's 95°C limit (inference); a 7500F/7600 at 88 W stays below that, but a dual tower keeps the margin.
- **Hardware Busters Cooler Bench (sheet 08, 24 air coolers, Ryzen 9 7900X at 176-205 W, 25°C chamber):** every air cooler ends at 92.0-95.3°C and 5,049-5,205 MHz, a 3% clock spread, because AM5 boosts to its temperature limit. The Phantom Spirit 120 SE is not in it.
  Tested relatives: Thermalright Peerless Assassin 140 Black (S tier, 99.48% of the reference, 32.7 dBA, US$42.39), ARCTIC Freezer 36 (B tier, 95.79%, 30.5 dBA, US$30.54), DeepCool AK400 (A tier). At 88 W (video 34) the 7600 sits far below that load, which agrees with "the cooler does not change FPS" (video 07; inference).
- **Hardware Busters bench at real-use noise (sheet 11, 7900X, 25°C):** at 25 dBA the Peerless Assassin 140 Black reaches 102.49% of the FSP MP7 (fourth of 24), the ARCTIC Freezer 36 Black 99.00% (ninth), the Cooler Master Hyper 212 3DHP Black 97.85% and its ARGB version 94.24%; at 30 dBA 103.50%, 98.95% and no result for the Hyper 212 3DHP, which cannot get that loud.
  Every air cooler ends at 93.4-95.3°C and within a 3.5% clock spread at 25 dBA.
  The Phantom Spirit 120 SE, the Phantom Spirit 120 EVO and the Peerless Assassin 120 have no Hardware Busters review and no Cybenetics report (50 reports checked, sheet 11).
  **Disagreement on the Freezer 36 on AMD:** within 1% of the FSP MP7 on Hardware Busters' 7900X (sheet 11) vs "struggles" on a 7600X (video 08) and "fell behind on the 200 W AMD bench" (video 84).
- **Decision (2026-11-19): keep the Phantom Spirit 120 SE (R$ 400.37, sheet 12).** The best written data (sheet 11) still does not cover it.
  The cheaper tested coolers in Brazil are the ARCTIC Freezer 36 (R$ 239.99, 99.00% at 25 dBA) and the Cooler Master Hyper 212 3DHP (R$ 189.99, 94.24-97.85% at 25 dBA by version, unclear which one meupc.net lists); the Peerless Assassin 140 Black is not sold on meupc.net.
  The Freezer 36 meets the "tested and cheaper" bar on Hardware Busters, but two videos that test it next to the Phantom Spirit place it behind on AMD (videos 08, 84), while no video places anything ahead of the Phantom Spirit (videos 04, 07, 08); with the sources split, the R$ 160 saving does not outweigh the direct evidence for the current part.
  The Phantom Spirit is 154 mm tall (sheet 12), under every case finalist's limit (165-180 mm, sheet 10).
- **40°C ambient:** CPU temperature rises with ambient (GN reports "over ambient", video 05). That adds about 15-18°C to lab numbers and erases the box cooler's margin.
  The box cooler (Wraith Stealth) figures are general knowledge, not from the videos.
