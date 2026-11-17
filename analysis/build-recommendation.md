# Build recommendations by resolution

Updated 2026-11-17, based on videos 01 to 23.

> **Prices:** every price here is the US price quoted in a video on that video's date.
> Hardware prices change over time and by region, so check current local prices before buying.

## Builds by resolution

The CPU platform, cooler, motherboard and memory are shared; the GPU changes with resolution.

| Resolution | GPU | CPU | Evidence |
|---|---|---|---|
| **1080p** | Arc B580 12GB; RX 9060 XT 8GB only if priced near it (Arc B570 10GB to save) | Ryzen 5 7500F / 7600 | Changed in November 2026: the 9060 XT 8GB costs about US$500 and the creator says avoid it (video 23); "top of C tier, overpriced" (video 15). The B580 sits near US$300 (videos 15, 23). In late 2025 the 9060 XT 8GB was the pick at US$270-290 (videos 16, 18) and beats the RTX 5060 (videos 01, 18). 10GB is the floor for 1080p high settings (video 17). |
| **1440p** | RX 9070 GRE 12GB; RX 9060 XT 16GB if clearly cheaper (Arc B580 to save) | Ryzen 5 7500F / 7600 | Changed in November 2026: the 9060 XT 16GB costs about US$650 (video 23) to US$500-600 (video 15), while the GRE is expected at about US$550 and is the creator's top 1440p pick (videos 15, 23). The 9060 XT 16GB was the best value at US$350-450 (videos 16, 17, 18) and is still "great at MSRP" (video 23). 12GB+ for most 1440p (video 17). |
| **1440p high refresh** | RX 9070 16GB | Ryzen 5 7500F / 7600; an X3D to chase high FPS | 9070 about 140 FPS at 1440p medium (video 15), 13% faster than the RTX 5070 (video 16), "buy without hesitation" at US$650-700 (video 23). X3D choice: 7800X3D top of SS tier at 171 FPS (video 19) vs 7600X3D / 7500X3D as the better value (video 20); see the CPU section. |
| **4K** | RX 9070 XT 16GB | Ryzen 5 7500F / 7600 | 16GB+ and 65+ FPS at 4K: 9070 XT is the value pick (videos 16, 17, 18), "the only high-end card worth buying" at about US$800 (video 23). At native 4K the CPU stops limiting the GPU (video 03). |

**Power supply by resolution (inference, no video yet):** 650 W 80 Plus Gold for 1080p/1440p builds; 750-850 W for the RX 9070 XT build (general knowledge: the 9070 XT draws about 300 W).

The rest of this file is the evidence behind the shared parts and the 1440p choice the user needs.

## User build (1080p, 1440p at most, 40°C ambient)

User constraints: plays at 1080p, 1440p at most, in a city where ambient temperature often reaches 40°C.
Brazilian prices have not been collected yet.

### Parts

| Part | Pick | Alternative |
|---|---|---|
| CPU | **Ryzen 5 7500F or Ryzen 5 7600** (AM5), whichever is cheaper | Ryzen 5 9600X if it costs about US$20 more than the 7600 or less; AM4 X3D (5700X3D/5600X3D) if DDR5 + an AM5 board are prohibitive |
| GPU | **Radeon RX 9070 GRE 12GB** at November 2026 prices | RX 9060 XT 16GB if clearly cheaper than the GRE; Arc B580 12GB to save money (see GPU section) |
| Cooler | **Thermalright Phantom Spirit 120 SE** (about US$40; silver non-RGB version about US$10 less) | Assassin Spirit V2 (about US$16) only in a cool room |
| Motherboard | **ASRock B850 Pro-A** (ATX, US$140) or **ASRock B850M Pro RS** (mATX, US$150) | ASRock B850M Riptide WiFi (US$170) if Wi-Fi is needed; B650M Pro RS / B650 Steel Legend WiFi if B650 is cheaper |
| Memory | 32GB DDR5-6000 CL30 | — |
| Power supply | 650 W, 80 Plus Gold, ATX 3.x, from a well-reviewed line (inference, no video yet) | — |
| Case | Mesh front, 3+ fans | — |

## Evidence by decision

### GPU: RX 9060 XT, and which version

**Over the RTX 5060 (raw performance and pairing):**
- 10-game average (video 01): 9060 XT +2% on a 9800X3D, +8% on a Ryzen 5 7600, +24% (avg) and +36% (1% low) on a Ryzen 5 5500.
- The RTX 5060 runs PCIe x8. With VRAM spilling (Horizon Zero Dawn) the 9060 XT was up to 61% faster on PCIe 4.0 and over 2x on PCIe 3.0 (video 01). The 9060 XT's full x16 link helps on older boards (video 15).
- On a Ryzen 5 7600 the RTX 5070 is only 7% ahead of the 9060 XT on average (video 01).
- At 1440p the 9060 XT becomes the bottleneck before a 5800X3D, even in Space Marine 2 (video 03).
- AMD has the lowest CPU driver overhead in 2026, at worst about 6% (video 15).

**16GB over 8GB:**
- 12GB is the minimum for most 1440p gaming; 8GB is for 1080p esports (video 17).
- 16GB is the minimum when spending over US$400 (video 16).
- The 9060 XT 8GB is close to the 16GB at 1080p but the gap grows at 1440p and with RT, where it loses to the B580 (video 15).

**Price drift is the open risk:**

| Date | 9060 XT 16GB price (US) | Source |
|---|---|---|
| Nov 2025 | US$350, best pick in its tier | video 16 |
| Dec 2025 | US$370 (was 350), "the only card in this range that makes sense" | video 18 |
| Apr 2026 | US$440, best budget 1440p card | video 17 |
| Nov 2026 | about US$500-600, "just not worth it" | video 15 |
| Nov 2026 | US$650, "US$300 above MSRP" | video 23 |

**Decision rule against the Brazilian price:**
- 9060 XT 16GB still priced well below a 9070 GRE: buy the 9060 XT 16GB.
- 9060 XT 16GB costing about as much as a 9070 GRE 12GB (about US$530 in video 15): buy the **9070 GRE**. It has 75% of the 9070 XT's cores and is near 100 FPS at 1440p ultra; it is the creator's new default recommendation (video 15).
- Tight budget: **Arc B580 12GB** (about US$300). About 60 FPS average at 1440p and beats the 8GB cards at 1440p RT (video 15); similar to an RTX 5060 (video 16). It is about 15-20% slower than the 9060 XT 8GB (video 16).
- The sources disagree on the B580's CPU driver overhead: still present on slow CPUs in December 2025 (video 18) vs fixed by November 2026 (video 15). With a Ryzen 5 7600 this matters little either way.
- The sources disagree on the 8GB 9060 XT: best sub-US$300 pick in late 2025 (videos 16, 18) vs "top of C tier, overpriced" (video 15) and "basically a 5060 with x16, avoid" at US$500 (video 23) in November 2026.
  The disagreement tracks price, not performance.
- Budget cards in November 2026 (video 23): Arc A750 about US$200 (the creator's favourite budget card), Arc B570 US$290 (about US$260 on sale), Arc B580 near US$300.
- Avoid list in November 2026 (video 23): RTX 5050 (US$400), RTX 5060 (US$440), RTX 5060 Ti 16GB, RTX 5070 (US$900), RTX 5070 Ti (US$1,350), RTX 5080 (US$2,000).

### CPU: Ryzen 5 7500F or 7600

**7500F vs 7600 vs 9600X (video 19, US$ November 2026, 1080p averages):**

| CPU | Tier | Price | FPS |
|---|---|---|---|
| Ryzen 5 7500F | SS, best FPS per dollar | 120 | about 130 |
| Ryzen 5 7600 | C | 150 | 132 |
| Ryzen 5 7600X | B (bottom) | 170 | 135 |
| Ryzen 5 9600X | A | 170-180 (under 150 on sale) | 145 |

- The 7600 is "a 7500F with integrated graphics and a stock cooler" (video 19).
  This build uses an aftermarket cooler, so the stock cooler adds nothing; the iGPU helps only for troubleshooting without a GPU (general knowledge).
- The 7500F class shows a mild bottleneck with an RX 9070 / RTX 5070 at 1080p and none at 1440p (video 19).
- The 9600X is about 10% faster than the 7600 and worth it under US$150 (video 19).

- The Ryzen 5 7600X delivers over 70% of a 9800X3D's performance for under half the price; the 9800X3D costs 67% more per frame (video 03).
- A 9060 XT-class GPU cannot use a top CPU at 1080p ultra or at 1440p (video 03).
- AM5 is officially supported through 2027+ (video 12), which leaves a path to an X3D later.
  The creator's main reason to buy AM5 now is dropping in Zen 6/Zen 7 later (video 20). LGA1851 is replaced in 2027 (video 19).

**Which X3D for high refresh (sources disagree):**
- 7800X3D: top of SS tier, US$330-340, 171 FPS; 9800X3D top of S at about US$420 and 194 FPS (video 19).
- 7600X3D (US$249) or 7500X3D (US$228) for RX 9070-class GPUs; the 7800X3D/7700X3D costs about US$100 more and is worth it only on sale (video 20).

**5700X3D (AM4) alternative:**
- The 5800X3D matches or beats the 7500X3D in BF6 and ARC Raiders and loses in bandwidth-sensitive games (Spider-Man 2 -17%, Marvel Rivals -11 to 14%) (video 02).
- The 5800X3D is end of life; the 5700X3D is the AM4 option (video 07).
- No upgrade path.
- The 5600X3D matches the 7500F in games for about US$100 more and is an AM4 upgrade only (video 19); a 5600X3D platform costs US$449 (video 20).
- The 5800X3D (US$350) and Core i7-14700K (US$370) tie on DDR4-3600 at 177 FPS (12-game average); both make sense only for someone who already owns DDR4, not for a new build (video 22).

**Avoid:** Ryzen 5 5500 (PCIe 3.0, games like a 3600, worsens Nvidia overhead) (video 01).

### Cooler: Phantom Spirit 120 SE, not the box cooler

- No cooler from US$40 to over US$100 consistently beats the Phantom Spirit 120 SE (videos 04 and 07).
- Phantom Spirit 120 EVO: 85°C vs 95°C for the Noctua NH-U12S (US$100) on an i9-14900K at 253 W (video 09).
- At 38 dB every cooler tested holds a Ryzen 5 7600X at 82°C or less (video 08), in a normal room.
- Below 90°C AM5 CPUs hold maximum clocks; the cooler does not change FPS (video 07).
- **40°C ambient:** CPU temperature rises with ambient (GN reports "over ambient", video 05). That adds about 15-18°C to lab numbers and erases the box cooler's margin.
  The box cooler (Wraith Stealth) figures are general knowledge, not from the videos.

### Motherboard: ASRock B850 with power stages

- AMD ended B650 production; B850 is the default going forward (video 14).
- ASRock B850 Pro RS: 54°C with a Ryzen 9 9950X. The B850 Pro-A (US$140) has the same 14x 80A VRM and placed at the top (video 14).
- ASRock B850M Pro RS: 77°C with no power limit (video 14).
- **40°C ambient:** tests run at 21°C. The creator says avoid boards over 90°C "especially in a warm climate" (video 10), so the pick stays among boards measured at about 80°C or less.
- With a Ryzen 5 the VRM barely affects performance, but a board that sustains a Ryzen 9 keeps the upgrade path (videos 11 and 14).
  Video 21 says "virtually any" Ryzen board's VRM suffices for a Ryzen 5 or 7, but that is an opinion with no measurements.
- Video 21 (a feature and price guide, no thermals) does not name the B850 Pro-A or B850M Pro RS.
  New candidate without thermal data: ASRock B850M Challenger WiFi (US$130, Wi-Fi 7) (video 21).
- **Disagreement:** video 21 recommends the Gigabyte B850M Eagle WiFi 6E (US$149), which video 14 measured at 91°C even with a 170 W limit.
  The measured data wins for a 40°C room.
- ASRock Ryzen 9000 X3D failures: the creator believes BIOS 3.50 or later fixed them (video 21). Update the BIOS before installing an X3D.

**Avoid:**
- Asus Prime B850M-K (128°C) and Prime B850 Plus WiFi (110°C) (video 14).
- Gigabyte B850 Gaming WiFi 6 (150 W limit, 85°C), Gigabyte B850M Eagle WiFi 6E (91°C) (video 14).
- MSI Pro B850M-P WiFi (140 W limit, 121°C without it) (video 14).
- B650: every Asus Prime B650, Gigabyte B650M Gaming WiFi, B650M K, B650M D3HP, B650M C V2, MSI Pro B650M-P/B, ASRock B650M-H/M.2+ (videos 11, 12 and 13).

### Memory

- DDR5-6000 CL30 worked on every B850 tested. DDR5-8000 failed on 4 boards (video 14).
- GN reports RAM up to 500% pricier than a month earlier (video 05), and the memory crisis also lifted 16GB GPU prices (video 15). **This may tip the balance to AM4.**

| Date | 32GB DDR5 | 32GB DDR4 | Source |
|---|---|---|---|
| Apr 2026 | US$350 (year's low) | — | video 20 |
| Jul 2026 | from US$400 | from US$190 | video 22 |
| Nov 2026 | about US$460; no drop expected before mid-2027 | — | video 20 |

- Buy RAM and the GPU now; cases and motherboards can wait for deeper sales (video 20).

### Power supply

- No video evidence yet.
- Interim inference: estimated peak draw is about 300-330 W (7600 about 88 W PPT, 9060 XT about 160-200 W, rest about 50 W). A 650 W 80 Plus Gold ATX 3.x unit leaves headroom for heat, transients and upgrades.

## Not affecting the build

- RTX Spark laptop: poor for gaming, US$3,499 with performance near a desktop RTX 5060 (video 06).

## Open items

- [ ] Brazilian prices: Ryzen 5 7500F, 7600, 9600X, 7500X3D/7600X3D/7800X3D, Ryzen 7 5700X3D, Ryzen 5 5600X3D, RX 9060 XT 8GB/16GB, RX 9070 GRE, Arc B580/B570, the listed B850/B650 boards, 32GB DDR5-6000 and 32GB DDR4-3200/3600.
- [ ] Compare total AM5 cost (7500F/7600 + B850 + DDR5) with AM4 (5700X3D/5600X3D + B550 + DDR4). Video 21 prices two B550 boards (US$89 and US$110), but no video measures B550 VRM thermals.
- [ ] ASRock B850M Challenger WiFi: no thermal data yet (video 21).
- [ ] Power supply and case: no videos yet.
- [ ] Video 03 has no official transcript: fetch it once captions appear (`PGd7VKud2h0`).
