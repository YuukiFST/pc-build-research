# Build recommendations by resolution

Updated 2026-11-17, based on videos 01 to 18.

> **Prices:** every price here is the US price quoted in a video on that video's date.
> Hardware prices change over time and by region, so check current local prices before buying.

## Builds by resolution

The CPU platform, cooler, motherboard and memory are shared; the GPU changes with resolution.

| Resolution | GPU | CPU | Evidence |
|---|---|---|---|
| **1080p** | RX 9060 XT 8GB (Arc B570 10GB / B580 12GB to save) | Ryzen 5 7600 | 9060 XT 8GB beats the RTX 5060 (videos 01, 18) and was the best sub-US$300 pick (video 16). 10GB is the floor for 1080p high settings, 8GB for esports (video 17). B570 is the only entry card worth buying (videos 16, 18). |
| **1440p** | RX 9060 XT 16GB, or RX 9070 GRE 12GB if priced alike (Arc B580 to save) | Ryzen 5 7600 | 12GB+ for most 1440p (video 17). 9060 XT 16GB best value at US$350-450 (videos 16, 17, 18). 9070 GRE near 100 FPS at 1440p ultra (video 15). B580 about 60 FPS at 1440p (video 15). |
| **1440p high refresh** | RX 9070 16GB | Ryzen 5 7600; an X3D (7800X3D) to chase high FPS | 9070 about 140 FPS at 1440p medium (video 15), 13% faster than the RTX 5070 (video 16). 7800X3D 20-24% over the 5800X3D (video 02). |
| **4K** | RX 9070 XT 16GB | Ryzen 5 7600 | 16GB+ and 65+ FPS at 4K: 9070 XT is the value pick (videos 16, 17, 18); 9070 also above 60 FPS at 4K ultra (video 15). At native 4K the CPU stops limiting the GPU (video 03). |

**Power supply by resolution (inference, no video yet):** 650 W 80 Plus Gold for 1080p/1440p builds; 750-850 W for the RX 9070 XT build (general knowledge: the 9070 XT draws about 300 W).

The rest of this file is the evidence behind the shared parts and the 1440p choice the user needs.

## User build (1080p, 1440p at most, 40°C ambient)

User constraints: plays at 1080p, 1440p at most, in a city where ambient temperature often reaches 40°C.
Brazilian prices have not been collected yet.

### Parts

| Part | Pick | Alternative |
|---|---|---|
| CPU | **Ryzen 5 7600** (AM5) | Ryzen 7 5700X3D (AM4), if DDR5 + an AM5 board are prohibitive |
| GPU | **Radeon RX 9060 XT 16GB**, if priced near US$350-450 equivalent | RX 9070 GRE 12GB if the 9060 XT 16GB costs about as much; Arc B580 12GB to save money (see GPU section) |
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

**Decision rule against the Brazilian price:**
- 9060 XT 16GB still priced well below a 9070 GRE: buy the 9060 XT 16GB.
- 9060 XT 16GB costing about as much as a 9070 GRE 12GB (about US$530 in video 15): buy the **9070 GRE**. It has 75% of the 9070 XT's cores and is near 100 FPS at 1440p ultra; it is the creator's new default recommendation (video 15).
- Tight budget: **Arc B580 12GB** (about US$300). About 60 FPS average at 1440p and beats the 8GB cards at 1440p RT (video 15); similar to an RTX 5060 (video 16). It is about 15-20% slower than the 9060 XT 8GB (video 16).
- The sources disagree on the B580's CPU driver overhead: still present on slow CPUs in December 2025 (video 18) vs fixed by November 2026 (video 15). With a Ryzen 5 7600 this matters little either way.
- The sources disagree on the 8GB 9060 XT: best sub-US$300 pick in late 2025 (video 16) vs "top of C tier, overpriced" in November 2026 (video 15).

### CPU: Ryzen 5 7600

- The Ryzen 5 7600X delivers over 70% of a 9800X3D's performance for under half the price; the 9800X3D costs 67% more per frame (video 03).
- A 9060 XT-class GPU cannot use a top CPU at 1080p ultra or at 1440p (video 03).
- AM5 is officially supported through 2027+ (video 12), which leaves a path to an X3D later.

**5700X3D (AM4) alternative:**
- The 5800X3D matches or beats the 7500X3D in BF6 and ARC Raiders and loses in bandwidth-sensitive games (Spider-Man 2 -17%, Marvel Rivals -11 to 14%) (video 02).
- The 5800X3D is end of life; the 5700X3D is the AM4 option (video 07).
- No upgrade path.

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

**Avoid:**
- Asus Prime B850M-K (128°C) and Prime B850 Plus WiFi (110°C) (video 14).
- Gigabyte B850 Gaming WiFi 6 (150 W limit, 85°C), Gigabyte B850M Eagle WiFi 6E (91°C) (video 14).
- MSI Pro B850M-P WiFi (140 W limit, 121°C without it) (video 14).
- B650: every Asus Prime B650, Gigabyte B650M Gaming WiFi, B650M K, B650M D3HP, B650M C V2, MSI Pro B650M-P/B, ASRock B650M-H/M.2+ (videos 11, 12 and 13).

### Memory

- DDR5-6000 CL30 worked on every B850 tested. DDR5-8000 failed on 4 boards (video 14).
- GN reports RAM up to 500% pricier than a month earlier (video 05), and the memory crisis also lifted 16GB GPU prices (video 15). **This may tip the balance to AM4.**

### Power supply

- No video evidence yet.
- Interim inference: estimated peak draw is about 300-330 W (7600 about 88 W PPT, 9060 XT about 160-200 W, rest about 50 W). A 650 W 80 Plus Gold ATX 3.x unit leaves headroom for heat, transients and upgrades.

## Not affecting the build

- RTX Spark laptop: poor for gaming, US$3,499 with performance near a desktop RTX 5060 (video 06).

## Open items

- [ ] Brazilian prices: Ryzen 5 7600, Ryzen 7 5700X3D, RX 9060 XT 8GB/16GB, RX 9070 GRE, Arc B580, the listed B850/B650 boards, 32GB DDR5-6000 and 32GB DDR4-3200/3600.
- [ ] Compare total AM5 cost (7600 + B850 + DDR5) with AM4 (5700X3D + B550 + DDR4). No video covers B550 boards yet.
- [ ] Power supply and case: no videos yet.
- [ ] Video 03 has no official transcript: fetch it once captions appear (`PGd7VKud2h0`).
