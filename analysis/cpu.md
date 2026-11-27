# CPU

The floor, the picks and the rejected CPUs.
Scaling in CPU-bound games is in [cpu-or-gpu-bound.md](cpu-or-gpu-bound.md); the CPU limits of 2026 releases are in [games-2026.md](games-2026.md).
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| Floor | Zen 4 six-core class (Ryzen 5 7500F, 7600, 7600X), or an AM4 X3D that matches it | See "Why the Ryzen 5 5600 class is out" |
| GPU-bound play (build B) | Ryzen 5 7600X (1,049.99) | R$ 110 under the 7600 and 2-3% faster over 12 games (video 187); over 70% of a 9800X3D for under half the price (video 03) |
| CPU-bound games (build C) | Ryzen 7 7800X3D (1,679.99) | 12.7% over the 7600X at 1080p (sheet 14) and about 4% lost on slow memory where a non-X3D loses 12-17% (videos 145, 168); it costs less than the 5800X3D |
| CPU-bound games, top (build A) | Ryzen 7 9800X3D (2,149.99) | 4-13% over the 7800X3D in Siege, Fortnite and CS2 (videos 165, 175) for R$ 470; 60.3°C in games against 67.2°C (sheet 14) |
| The cheapest build (build D) | Ryzen 5 5500X3D on AM4 (1,476.00) | The cheapest floor-level CPU and platform. Against a Ryzen 5 7600 it is level or ahead in F1 24 and FFXIV (video 69) and 5% ahead over 11 games on an RTX 5090 (video 272), while Hardware Unboxed puts the 7500F 4% ahead of it over 14 games (video 270) and the 7600X up to 12% ahead at 1080p (video 36). It is 13-15% over the 5600X (video 270) |

**Alternatives.**
- **Ryzen 5 7600 (1,159.99):** 88 W all-core against the 7600X's 116 W (video 34) and 2-3% slower (video 187; 4% in video 279); the cooler-running base for a hot room. On a 360 mm AIO both read about 60°C in Cyberpunk, and the gap opens under all-core load, 66°C against 84°C in Blender (video 279).
- **Ryzen 5 9600X (1,199.99):** 3.6% faster than the 7600X, at 59.4°C and 75 W in games against 69.8°C and 89 W (sheet 14). It is Ryzen 9000, the family in the ASRock death reports (video 78); build B is already on the Gigabyte board, so it costs R$ 150 more there.
- **Ryzen 7 5800X3D on AM4 (1,899.99) with 32GB of DDR4:** about a 7600X in games (video 79; +2.6%, sheet 14) on a platform R$ 1,355.71 cheaper than build B's. It costs more than the 7800X3D, has no upgrade path, and on DDR4 drops to 72 FPS in Spider-Man 2 with RT (video 180).
- **Ryzen 5 7600X3D (1,599.99):** within 8% of the 7800X3D in Siege (video 186) and 0-15% behind by game (videos 43, 181), for R$ 80 less: take the 7800X3D.
- **Core i5-14600KF on DDR4 (1,299.99):** matches the 5800X3D in games on fast DDR5 (videos 31, 195), and CPU plus board cost R$ 768.91 less (sheet 15). On DDR4-3600 CL14 the 14700K only ties the 5800X3D and the 14600K is at most 10% slower; 14th-gen loses about 16% from DDR5-7200 to DDR4 (video 22). On DDR5-6000 it ties a 5500X3D on average (about 203 against 206 FPS over 10 games) while the system draws 505 W against 407 W and the CPU reads 78°C against 62°C in Cyberpunk on the same 360 mm AIO (video 277); against a 5800X3D on DDR4-3600 it is 3% ahead on an RTX 4090 (video 278). No note tests it on DDR4 or measures a B760 board's VRM, and LGA1700 is a dead platform. With about 100 W more heat in a 40°C room it stays a candidate, not a pick.

**Rejected.**

| CPU | Why |
|---|---|
| Ryzen 5 5600 (829.99), 5600X (999.39), Ryzen 7 5700X (999.99) | Below the floor; the 5700X is only "a bit faster" than the 5600 in games (video 195) |
| Ryzen 5 5500 | PCIe 3.0, games like a 3600, worsens Nvidia overhead (video 01); "not good enough" (video 86) |
| Ryzen 5 8400F (759.99) | 12-14% behind the 7400F, over 30% in Siege (video 187) |
| Core i5-12400F | The 7500F is 18-20% faster, 35-42% in Siege and CS2 (video 189, on DDR5) |
| Core Ultra 5 225F (499.99) | 7500F +27-32% in Siege; needs DDR5 on a dead platform (video 190) |
| Ryzen 5 9500F | Not worth it above a 7500F price (video 188) |
| Core Ultra 5 245K | Gamers Nexus called it "not ready for launch" with BIOS and feature bugs and advised against buying it; the AM4 5700X3D beats it by 8-37% in games at 51.1 W against 71.5 W in Baldur's Gate 3 (video 318) |
| Ryzen 7 7700X3D (1,834.99) | Dearer and slower than the 7800X3D (videos 35, 186) |
| Ryzen 7 9850X3D (2,999.99) | 1.1% over the 9800X3D for R$ 850 more (sheets 14, 15) |
| Core Ultra 200 and 14th gen at the top | The 9800X3D is 24% ahead of the 285K (video 177) and the 14900K about 5% ahead of it (video 179); the 7800X3D is 6-9% ahead of a 14900K at far less power (video 174) |

**Not judged for lack of a price:** Ryzen 5 7500F (not sold on the sites read) and Core Ultra 5 250K Plus (180.8 FPS at 50.2°C, sheet 14; R$ 1,299.99 but no board price, and 140-150 W in games in video 35). Hardware Unboxed puts it 2-3% over the 9600X over 14 games, 12% over the 245K and 4% behind the 9700X, at US$200, 72°C all-core on a 360 mm AIO, and at most 5% lost on DDR5-6000 CL30 (video 319); it stays on the dead LGA1851 socket. The Ryzen 7 7700 runs cool (179.1 FPS at 58.0°C and 78 W, sheet 14) but costs R$ 1,829.99, above the 7800X3D (sheet 15).

**40°C.**
The 7600X is the hottest Ryzen 5 in TechPowerUp's chart (69.8°C in games, sheet 14), peaks over 100 W in some games (video 36) and reached 93°C in Cinebench on a 360 mm AIO (video 182): it gets the dual-tower cooler ([cooler.md](cooler.md)).
A fixed all-core clock 100 MHz under boost cut 14-15°C on a 7700X with no loss (video 153), and PBO adds about nothing in games (videos 34, 68): leave PBO off (inference).

**Why the CPU tests stay at 1080p:** on an RTX 5090 the 9800X3D leads the 5800X3D by 33% at 1080p maxed and 27% at native 1440p, where the GPU caps some games (Battlefield 6 Overkill at 103 FPS, Cyberpunk RT at 94); at medium settings the gap is the same at both resolutions (video 315). So 1080p margins carry over to 1440p wherever the GPU is not the limit.

## Why the Ryzen 5 5600 class is out

| Evidence | Source |
|---|---|
| A 5600 is about 25% bottlenecked by an RX 9070 or RTX 5070 at 1080p; the 5600X3D 8% | video 19 |
| On an RX 9070 at 1080p medium the 5800X3D is up to 21% faster than the 5600; in Space Marine 2 at 1440p ultra 23%. The creator: a 5600 can disappoint even with an RX 9070 | video 79 |
| Gears of War: E-Day on an RTX 5070: 9800X3D 97 FPS, 7600 96, 5600 79. Stalker 2: 7600 102, 5600 75-78. Hogwarts Legacy on an RX 9060 XT: 7600 91, 5600 76 | video 01 |
| A 5600X caps 2026 releases at about 60-80 FPS | videos 204, 208, 212, 218, 230; table in [games-2026.md](games-2026.md) |
| Starfield: 5600X 99 FPS, 5800X3D 148 | video 69 |
| The 7500F is up to 29% faster than a 5600X on DDR4-3200; the 7600X is 19% faster over 12 games | videos 151, 182 |
| The user's own experience: too weak for current CPU-bound games | user, 2026-11-27 |

**Other side.**
Hardware Unboxed still names the 5600 or 5600X the cheapest CPU worth buying on DDR4 (video 195), GN named the 5600 best under US$100 in 2024 (video 86), and ScatterVolt ranks it B tier at 107 FPS (video 19).
It holds 60 FPS targets and GPU-limited 1440p ultra, where the spread from slowest to fastest CPU on an RX 9070 is 10% (videos 66, 79).
Beside an RX 9070 GRE a Ryzen 5 5600X loses about 5% on average to a 9800X3D over 10 games, Baldur's Gate 3 aside (video 300).
Those verdicts are about price; the floor is about what the CPU cannot do, so the 5600 stays out and the cell it filled goes to the 5500X3D.

## Six or eight cores

The user holds that eight cores are the minimum for current games, mainly for latency in competitive, CPU-bound games (2026-11-27).
What the notes measure, eight cores against six of the same generation:

| Pair | Eight cores over six | Source |
|---|---|---|
| 9700X vs 9600X, both locked at 5.4 GHz, Battlefield 6 multiplayer, RTX 5090 | +4% at low settings (1% lows +2.5%), +9% at ultra (1% lows +10%); CPU use 60-65% against 80-85% | video 72 |
| 5800X vs 5600X, both at 4.7 GHz, same test | +5-8%, 1% lows equal to +4% | video 72 |
| 7700X vs 7600X, 1080p suite on an RTX 5090 | +1.8%, 1% lows +3.8%; CS2 -0.6%, 1% lows +0.5% | sheet 14 (computed) |
| 9700X vs 9600X, same suite | +2.8%, 1% lows +5.6%; CS2 +1.2%, 1% lows +4.2% | sheet 14 (computed) |
| 7800X3D vs 7600X3D (the 7800X3D also clocks about 6% higher) | 0% in Final Fantasy XIV and The Last of Us Part II, +7% in Mafia and F1 24, +9-10% in Baldur's Gate 3 and Cyberpunk, +15% in Space Marine 2, +19% in Starfield, +20% in Horizon Zero Dawn (1% lows +23%); under 8% in Siege | videos 02, 43, 186 |
| 7800X3D vs 7500X3D (500 MHz higher clock) | the 7500X3D is 11% behind at medium and 7% at ultra over 12 games; 5% behind in Siege, 8-18% in Marvel Rivals | video 163 |
| 5800X3D vs 5600X3D | +6% at 1080p over 26 configurations, +5% at 1440p, +1% at 4K | video 193 |
| 5700X vs 5600 (the 5700X clocks about 5% higher), 24 games, RX 6950 XT | at most +5% at 1080p, +4% at 1440p, 0% on an RX 6600 XT; Call of Duty: Vanguard up to +25%, Fortnite +4-5%, CS:GO +4% | video 276 |
| 5700X vs 5600 with a Discord call and YouTube running | the eight-core loses 1-5 points less in 1% lows (ACC -5% against -10%, Valhalla -6% against -8%, Halo -9% against -10%); in CS:GO its lead falls from 5% to 1%, and in Siege both end level | video 273 |
| Intel 10th gen at an equal 4.5 GHz, eight against six cores | no gain in Cyberpunk, "a very small" one in Watch Dogs: Legion; four cores lose 17-25% and stutter | video 275 |
| 7900X3D with one CCD off (a simulated 7600X3D) vs 7800X3D | six X3D cores cost about 10-15% in some games; Hitman 3 runs at about 230 FPS on six Zen 4 cores and 240 on eight | video 181 |

- **Two more cores add 2-10% on average** at equal clock, a little more in 1% lows than in the average. The larger X3D gaps come with a clock difference, so the notes do not isolate the cores there.
- **Cache and generation outweigh the cores.** The 7800X3D is 24% over the eight-core 7700X (video 181), and the six-core 7600X is almost 40% over the eight-core 5800X (video 72). In CS2 the six-core 7600 is 145% faster than the six-core 3600, and the 7800X3D leads the 7600 by 11%, about 20% in 1% lows, on an RX 7700 XT (video 274). The six-core 7600X3D is up to 20% over the eight-core 5700X3D (video 282). Six cores with 20 MB of L3 gain 18% in Siege over six with 12 MB (video 275). Over 15 games the 7500X3D leads the 5700X3D on DDR4-3200 by at least 19% at 1080p and 16% at 1440p, and a stock 7500F trails the 5700X3D until its DDR5 timings are tuned (video 316).
- **Competitive games:** CS2 does not scale with the two cores (sheet 14); Siege gives under 8% between the X3D pair (videos 163, 186); Battlefield 6 multiplayer 4-10% (video 72), and in a 33-CPU Battlefield 6 bot match at Overkill the 9800X3D reaches 192 FPS, the 7600X3D 151, the 7600X sits in the 130 FPS group and the 5800X3D gets 124, about a 7500F; the 7800X3D and 5500X3D are not in that test (video 317); Marvel Rivals up to 18% between the 7500X3D and 7800X3D, clock included (video 163).
- **Latency: one test, on 2020 parts.** Gamers Nexus filmed click-to-photon latency at 1,000 FPS on a 240 Hz monitor: in CS:GO with bots the six-core i5-10600K reads 22.45 ms, the eight-core Ryzen 7 3700X 22.37 ms and the four-core Ryzen 3 3300X 22.62 ms; in Fortnite 15.3 against 15.9 ms; in Overwatch 19.33 against 20.7 ms. Every gap is inside the 1.3-5 ms spread except the four-core i3-10100 in Fortnite, about 3 ms behind on slower memory, and the creator's reading is that latency follows frame rate (video 299). The pair differs in architecture, so core count is not isolated, and no note repeats it on Zen 4 or Zen 5. Video 45 ranks the GPU first for latency and shows its CPU charts on screen only; video 240 defines PC latency and compares no CPUs.
- **Background load:** a Discord call plus a 1080p YouTube video costs 4% of a Ryzen 5 5600, with spikes to 9%. Under it the eight-core 5700X keeps 1-5 points more of its 1% lows in four games and gains nothing in CS:GO and Siege (video 273).
- **Where eight cores did pay:** Call of Duty: Vanguard, up to 25%, with the 5600 at 90-95% CPU use and frame times still "excellent"; the creator expects demanding multiplayer games such as Warzone to be where an eight-core starts to make sense, at low settings or with a top GPU (video 276).
- **The six-core part runs closer to full:** 80-85% CPU use on the 9600X against 60-65% on the 9700X in Battlefield 6, with frame times "excellent" on both (video 72).
- **Effect on the builds:** A and C, the builds for competitive and CPU-bound games, already use eight-core X3D chips. Six cores remain in B, where the GPU is the limit, and in D. A non-X3D eight-core is not worth buying: the 7700X costs R$ 1,659.89 and the 9700X R$ 1,829.99 against R$ 1,679.99 for the 7800X3D (sheet 15).
- **The floor stays at six Zen 4 cores** until a note shows them falling short; the user's position and the missing latency test are in [open-items.md](open-items.md).

## Ryzen 5 7500F, 7600, 7600X and 9600X

**7500F vs 7600 vs 9600X (video 19, US$ November 2026, 1080p averages):**

| CPU | Tier | Price | FPS |
|---|---|---|---|
| Ryzen 5 7500F | SS, best FPS per dollar | 120 | about 130 |
| Ryzen 5 7600 | C | 150 | 132 |
| Ryzen 5 7600X | B (bottom) | 170 | 135 |
| Ryzen 5 9600X | A | 170-180 (under 150 on sale) | 145 |

- **Brazil, 2026-11-19 (sheet 02):** the 7500F is not on meupc.net; Ryzen 5 7600 R$ 999.99, 7600X R$ 1,068.99, 9600X R$ 1,111.00, 7600X3D R$ 1,489.99.
  The 9600X costs 11% more than the 7600, inside the "about US$20 more" rule below, but it is Ryzen 9000, the family in the ASRock death reports (video 78): take it only on a non-ASRock board such as the Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89), which every AM5 build here uses.
  With a GPU-bound 1080p/1440p build (video 03), that R$ 590 total is better spent on the GPU (inference).
- **MaxMyBuild CPU value chart (sheet 09, 1080p, scores from Tom's Hardware, 9850X3D = 100):** 7500F 61.0, 7600 63.4, 7600X 67.3, 9600X 72.6, 7600X3D 79.3, 7800X3D 85.6, 9800X3D 97.0.
  In Brazil (own calculation, sheet 02 prices) the 9600X costs R$ 15.30 per point, the 7600 R$ 15.77 and the 7600X R$ 15.88, a 3% spread; the 7600X3D R$ 18.79.
  The 9600X's +14.5% score for +11.1% price agrees with video 19 (about 10% faster); the 7600's score is not in Tom's current table (origin unknown).
  On 2026-11-23 prices (own calculation, sheet 15) the 7600X is the cheapest per point at R$ 15.60, against R$ 16.53 for the 9600X and R$ 18.30 for the 7600; both sit on the same Gigabyte board.
  In the US view the 7600 ranks 58 of 128 only because its US boxed price (US$225.99) sits above the 9600X (US$172.55); the 7500F ranks first.
- The 7600 is "a 7500F with integrated graphics and a stock cooler" (video 19).
  This build uses an aftermarket cooler, so the stock cooler adds nothing; the iGPU helps only for troubleshooting without a GPU (general knowledge).
- The 7500F class shows a small bottleneck with an RX 9070 / RTX 5070 at 1080p, a mild one with an RX 9070 XT, and none at 1440p (video 19).
- The 9600X is about 10% faster than the 7600 and worth it under US$150 (video 19).
- The 9600X is 3-6% faster than the 7600X across 12 games, at US$185 like the 7600 in September 2025; the 7600 includes a box cooler, the 9600X does not (video 44).
- The 7600 draws 88 W all-core (PPT), ties the 7600X at 1080p, and PBO adds 2-4% in productivity and about nothing in games (video 34).
  GN calls the Wraith Stealth box cooler "just not that good" and recommends an aftermarket cooler for PBO or a cramped case (video 34).
- Six cores are enough: in Battlefield 6 multiplayer on an RTX 5090 the 8-core 9700X is only 4-10% ahead of the 6-core 9600X at the same clock, and the 6-core 7600X is almost 40% faster than the 8-core 5800X (video 72). Every pair is in "Six or eight cores".
- Zen 5 adds little for gaming: the 9700X is 3% over the 7700X and the 9950X about 1% over the 7950X (videos 67, 68); HUB's September 2024 pick was the 7700X or 7800X3D over the 9700X (video 60). Windows 11 24H2 lifted the 9700X 7% on average (video 60); Hardware Unboxed cites about +10% for the 9700X and the 7700X alike (video 44).
- PBO on a 9950X adds about 1% in games for 15% more power (video 68), matching the 7600's 2-4% in productivity and about nothing in games (video 34). Leaving PBO off loses nothing in a 40°C room (inference).
- Moving from a single-CCD chip such as a 7600 to a dual-CCD Ryzen 9 can lose a lot of performance without a fresh Windows install; single-CCD and X3D upgrades need only the chipset driver (video 68). Core parking setup applies only to dual-CCD parts (video 67).
- HUB names the 7500F, 7600 and 7600X the best-value gaming CPUs in November 2024 (video 66).
- The 7600X at launch: 4% over the 5800X3D and 19% over the 5600X across 12 games, 93°C in Cinebench on a 360 mm AIO (video 182).
- The 9600X over the 7600X at launch: +1% over 13 games (video 184); JayzTwoCents' own runs show more in single games (video 183). The 9700X is 3% over the 7700X (video 185). The 9950X3D games like a 9800X3D for more money (video 169).
- A Ryzen 5 7600 on its box cooler reaches 98°C; an ARCTIC Freezer 36 holds it at 79°C (video 173).
- Ancient Gameplays (video 151, June 2024, RX 7900 XTX): the 7500F is up to 29% faster than a 5600X on DDR4-3200 across 14 games, and the 7600 non-X is "even better" for "like 20 bucks more". The 5600X leads the Ryzen 5 8400F (16 MB L3) by 33% in CS2, 18% in MW2 and 27% in LoL: skip the 8400F as a cheaper AM5 chip.
- HUB's December 2024 pick for a new build is the Ryzen 5 7600 or the 7500F from AliExpress: almost 20% faster in games than an i5-12400F on DDR5 and almost 30% on DDR4; a full system costs US$890 vs US$730 (20% more), and cost per frame ties at worst (video 85). The 9600X and 9700X were poor gaming buys at that date's prices (video 85); video 19 (November 2026) accepts the 9600X under US$150, so the verdict tracks price.
- GN's 2024 awards: 9800X3D best for gaming (US$480; +26.9% over the 7800X3D in Baldur's Gate 3); 7600X3D most efficient (43 W in Baldur's Gate 3); 5700X3D best upgrade (US$180-230, within 10 points of the 5800X3D); Ryzen 5 5500 "not good enough" (video 86). GN's mid-range award went to the 12700KF (US$190) for mixed use, naming the 5700X3D for gaming only (video 86).
- **Sources disagree on AM4:** HUB calls AM4 and LGA1700 dead platforms in December 2024 (video 85), while videos 31, 33 and 36 treat the 5700X3D as valid after the DDR5 price rise; the dates explain most of it (inference).
- Ryzen 9 5900XT (August 2024): a slightly slower 5950X for US$10 less; the i7-13700K is 34% faster over 13 games; HUB's AM4 gaming order is 5700X3D, 5800X3D, then 5700X (video 91). Not a gaming pick.
- Intel does not change the pick: the 9700X trails the 14700K by 3% across 42 games on 24H2 while the 14700K draws 171 W vs 84 W in Baldur's Gate 3 (video 60); the 265K trails the 14700K by 8% in games and HUB's cost per frame favors the 7700X by 35% (video 38), and GN recommends the 7800X3D or 5700X3D for gaming over it (video 37); the 14700K reaches 284 W all-core (video 39); the 270K Plus is about 3% over the 9700X in games while drawing 35-58% more, and the creator would pay US$80 more for a 7800X3D on AM5 (video 40).
- Z890 boards start at US$190 (ASRock Z890 Pro-A, no Wi-Fi) or US$210-230 with Wi-Fi in January 2025; none overheated with a 285K at 239-289 W (video 46). An ASRock B850M Pro RS cost US$130 ten months later (video 27).

- The Ryzen 5 7600X delivers over 70% of a 9800X3D's performance for under half the price; the 9800X3D costs 67% more per frame (video 03).
- A 9060 XT-class GPU cannot use a top CPU at 1080p ultra or at 1440p (video 03).
- AM5 is officially supported through 2027+ (video 12), which leaves a path to an X3D later.
  LGA1851 is replaced in 2027 (video 19).

## Which X3D

- 7800X3D: top of SS tier, US$330-340, 171 FPS; 9800X3D top of S at about US$420 and 194 FPS (video 19).
- 7800X3D over 7600X3D: 0% (FFXIV), 5.4% (Stellaris), 7.2% (F1 24), 9% (BG3), 19% (Starfield) for US$150-180 more; GN says the 7600X3D gets "most of" the 7800X3D (video 43). The 7800X3D pulls clearly ahead only in CPU-heavy games like Starfield.
- 9800X3D over 7800X3D: +3.4% to +26.9% per game, about 16% in CPU-heavy titles; worth it only near price parity (video 30).
- Upscaling brings the CPU limit back: on an RTX 4090 at 4K with DLSS Balanced the 9800X3D is 17-21% ahead of the 7700X (Space Marine 2 +21%, Hogwarts +33%, ACC over +60%; The Last of Us +1.4%) (video 66). 1440p with upscaling renders near 1080p, so the 1080p CPU gaps apply there (inference). 7800X3D owners need not upgrade (video 66).
- 1080p CPU tests predict ageing: the 5800X3D tied the 5800X at 4K DLSS in 2022 games but was 25% ahead in 2024 games (video 66).
- 7700X3D vs 7800X3D: the 7800X3D is 5% faster single-thread and 7% multi-thread, and the 7700X3D is "very close" in most games; at July 2026 US prices the 7800X3D costs only US$10 more (US$340 vs US$330), and the creator calls the 7700X3D a good buy only at US$299 or less (video 35).
- Gaming power: 7600X3D 34-43 W, 7800X3D 43-69 W, 9800X3D 54-99 W (videos 30, 43); 7700X3D about 80 W vs 140-150 W for the Core Ultra 5 250K Plus (video 35). Lower draw helps in a 40°C room (inference).
- The 7800X3D reads 84°C in Cinebench all-core and holds full gaming speed on the cheapest AM5 boards (video 192); its CS:GO loss to the 7700X (-19%) predates CS2.
- ASRock boards and X3D chips: see [motherboard.md](motherboard.md) before planning an X3D upgrade.

## AM4 X3D

- The 5800X3D matches or beats the 7500X3D in BF6 and ARC Raiders and loses in bandwidth-sensitive games (Spider-Man 2 -17%, Marvel Rivals -11 to 14%) (video 02).
- The 5800X3D is end of life; the 5700X3D is the AM4 option (video 07).
- No upgrade path.
- The 5600X3D matches the 7500F in games for about US$100 more and is an AM4 upgrade only (video 19). It is 14-39% over a 5600X by game and adds only 5% in CS:GO (video 162); the 5800X3D is 6% over it at 1080p and 1% at 4K (video 193).
- **Ryzen 5 5500X3D: sources disagree on its place against the Zen 4 six-cores.** Hardware Unboxed, 14 games (April 2026): 7% behind the 5600X3D, 14% behind the 5800X3D, 13-15% ahead of the 5600X, with the 7500F 4% ahead of it; weak 1% lows in Baldur's Gate 3 and Spider-Man 2 are put down to DDR4 bandwidth; 3.95 GHz all-core; "no sense for new builds" at Australian prices, where the 7500F costs less (video 270). Lock Gamer, 11 games at 1080p on an RTX 5090, DDR4-3600 against DDR5-6000: 5500X3D 208 / 135 FPS (average / 1% low), Ryzen 5 7600 197 / 130, Ryzen 5 5600 180 / 118; the 7600 wins Fortnite (363 / 290 against 325 / 264) and the 5500X3D wins Cyberpunk and Starfield by about 20% (videos 271, 272, one data set).
- **5500X3D against the 7800X3D, one bench (Hardware Unboxed, RTX 5090, 1080p, 12-game average):** 162 / 116 FPS against 233 / 169 at medium (+44% average, +46% 1% low) and 132 / 93 against 181 / 134 at ultra (+37%, +44%). By game the 7800X3D leads by 6% (Borderlands 4 Badass, GPU-bound) to 63% (Marvel Rivals medium), and by 18-20% in The Last of Us Part II (video 02). The CPU costs R$ 203.99 more, but the AM5 platform with 32GB costs R$ 2,409.70 more (table below). No note measures the pair beside an RX 9070 GRE, where the gap shrinks (open item).
  Heat and power: 62°C in games on a 360 mm AIO at about 24°C ambient against 54°C for the 5600, with the system at about 405 W against 385 W (video 272).
  **Which method to follow:** neither test states its memory timings, and the two compare different Zen 4 chips, the 7500F and the 7600. Hardware Unboxed has the larger sample, 14 games at two presets each; Lock Gamer's average over 11 games leans on two cache-heavy titles that the 5500X3D wins by about 20%. Both fit one reading: level with a Zen 4 six-core within 5%, decided by the game list, which meets the floor. Hardware Unboxed's "no sense for new builds" is a price verdict for a market where the 7500F costs less; here the AM4 platform with 16GB is R$ 1,503.98 cheaper than the AM5 one (table below).
- The 5800X3D on DDR4 against a Core i9-12900K: +5% at medium and +1% at ultra over 14 games against the 12900K on DDR5, +25% and +19% against it on DDR4; in Spider-Man 2 with RT the 5800X3D runs at 72 FPS and the 12900K on DDR5 is 31% ahead (video 180).
- 5500X3D (GN, August 2025): level with or slightly above a Ryzen 5 7600 in F1 24 and FFXIV; the 5700X3D is 2-10% ahead, the 5600X3D about 9-11%, the 5800X3D 14-24%, the 9800X3D 37-53%. It runs 3,950 MHz, 50 MHz short of spec. No power or temperature data (video 69).
  **Brazilian price:** about US$240-250 converted at one Brazilian retailer at launch, about US$200 in August 2025 (video 69), vs US$178 on AliExpress in June 2026 (video 36).
  The sources differ on its standing: about a 7600 (video 69) vs the 7600X up to 12% faster at 1080p (video 36); different CPUs, games and memory.
- The 5800X3D (US$350) and Core i7-14700K (US$370) tie on DDR4-3600 at 177 FPS (12-game average); both make sense only for someone who already owns DDR4, not for a new build (video 22).
- Gaming gap to AM5 is near zero: the 5800X3D is 1% behind the 9600X at medium and level at ultra, and the 5700X3D is 5% behind the 5800X3D (video 31, January 2026). A stock 7500F gives 94% of the 5700X3D; a tuned 7500F is up to 8% ahead and the 7600X 10-12% ahead (video 33). The 5700X3D beats the 7600X in Baldur's Gate 3 and trails in Siege (video 32).
- 5800X3D scaling (HUB, August 2025, 4 games): about equal to the 7600X on the 4-game geomean (-3% average, -6% 1% lows on an RTX 5090 at 1080p/1440p); up to almost 30% over a Ryzen 5 5600; 23-30% behind the 9800X3D at 1080p on the 5090. With an RX 9070 or 9060 XT 16GB at 1440p almost every game was GPU limited, so AM4 X3D and a 7600-class CPU give the same FPS at this build's GPU tier; Space Marine 2 stays CPU limited (9800X3D 130 FPS, 5800X3D and 7600X about 90 FPS at 1080p medium on an RTX 5090). The creator rates the 5800X3D/5700X3D fine up to an RTX 5080 or 4090 (video 79).
- The winner flips by game: AM4 X3D in cache-heavy games (BG3, ACC, MSFS), DDR5 in bandwidth-heavy games, and Zen 4 has better 1% lows in several games (videos 31, 33).
- Across generations of X3D the gap is larger: the 7700X3D is 30% ahead of the 5700X3D at 1080p (16-game average on an RX 7900 XTX), but at 1440p the 5700X3D still averages 150 FPS (video 35).
- **5800X3D on DDR4 vs new DDR5 CPUs (video 154, Lock Gamer, July 2026, RTX 5090, 1080p low/medium):** DDR4-3600 on X570 vs a 9600X, 9700X and Core Ultra 7 265K on DDR5-6000. The 5800X3D wins or ties most games (Alan Wake 2 160 / 116 vs 9700X 147 / 111; Battlefield 6 157 / 112 vs 147 / 109; Starfield 10-25% ahead) and loses Fortnite, The Last of Us Part II (265K 177 / 137) and Horizon Forbidden West; the overall gap is 4-6%, which the creator expects to vanish under a GPU limit. Productivity favours AM5 (Cinebench R24 single-thread 40-45% behind).
- **5800X3D vs 7700X (video 153, November 2022, RX 6800, 1080p):** the 7700X on DDR5-6000 only edges the 5800X3D (Far Cry 6 +8 FPS avg, +11 FPS 1% low) and loses Spider-Man; in Hitman 3 its lead grows from +8 FPS on CL36 to +17 FPS on CL32, the same timing sensitivity as videos 145-146. Stock 7700X hit 94.5°C multi-core; a fixed all-core 100 MHz under boost cut 15°C single-core and 14°C multi-core with no loss, a useful tweak for a 40°C room (the 7600 draws far less, inference).
- The creators recommend AM5 for a new build because of the upgrade path (videos 32, 33), and several recommend AM4 only to people who already own AM4 or DDR4 (videos 19, 22, 85, 153, 160), but in June 2026 a cheap AM4 system cost about what the DDR5 alone cost, which makes it "a valid stopgap until RAM prices fall" (video 36).
- B550 boards for a 5700X3D (2020 tests, Ryzen 9 at 140 W): MSI B550M Pro-VDH WiFi (best value) and ASRock B550M Pro4; MSI B550M Bazooka is the coolest cheap board. Avoid the Asus Prime B550M-A (103-109°C) and the Gigabyte B550M DS3H, which the creator rules out for high ambient (video 25). At US$180: B550 Tomahawk, Gaming Edge WiFi, Aorus Pro; the Aorus Elite runs 7-17°C hotter than the Pro (video 26).
  These are 2020 prices and BIOS; a 5700X3D needs a newer BIOS (general knowledge).

## AM4 against AM5 in Brazil

CPU, board and memory on 2026-11-23 (sheet 15):

| Platform | Parts | Total (R$) |
|---|---|---|
| AM5, build C | Ryzen 7 7800X3D 1,679.99 + Gigabyte B850M Gaming X WiFi6E 1,378.89 + 32GB DDR5-5200 CL40 3,878.87 | 6,937.75 |
| AM5, build B | Ryzen 5 7600X 1,049.99 + Gigabyte B850M Gaming X WiFi6E 1,378.89 + 32GB DDR5-5200 CL40 3,878.87 | 6,307.75 |
| AM5 with 16GB | same with 16GB DDR5-5200 2,499.99 | 4,928.87 |
| AM4, 5800X3D | Ryzen 7 5800X3D 1,899.99 + MSI B550M Pro-VDH WiFi 848.90 + 32GB DDR4-3200 2,203.15 | 4,952.04 |
| AM4, build D | Ryzen 5 5500X3D 1,476.00 + MSI B550M Pro-VDH WiFi 848.90 + 32GB DDR4-3200 2,203.15 | 4,528.05 |

- The memory decides it: 32GB of DDR4 costs R$ 1,675.72 less than 32GB of DDR5, so build D's platform costs R$ 1,779.70 less than build B's. With the 32GB floor (the user's rule, 2026-11-27) no build fits R$ 10,000, so the cheapest column is R$ 12,000.
- With 32GB, AM4 saves R$ 1,355.71 against build B's platform for near-equal gaming speed (videos 31, 33, 79); the MSI B550M Pro-VDH WiFi was the best-value B550 in 2020 tests (video 25). The Ryzen 7 5700X3D costs R$ 2,471.00, more than the 5800X3D.
- AM5 keeps the upgrade path (videos 12, 32, 33), and DDR5 bought now carries over to a later X3D; AM4 is "a valid stopgap until RAM prices fall" (video 36).
- **Sources disagree on AM4 for a new build:** against it, videos 19, 22, 85, 153 and 160 (only for people who already own AM4 or DDR4); for it as a stopgap, video 36, and videos 31 and 33 treat the 5700X3D as valid after the DDR5 price rise. The dates and the DDR5 price explain most of it (inference).
- The pick stays AM5 from R$ 15,000 up; AM4 is used only in the cheapest build (build D).
- An AM4 X3D on PCIe 4.0 with a 16GB GPU loses little (video 65); with the 12GB GRE, spill is less likely at 1080p/1440p (inference).
