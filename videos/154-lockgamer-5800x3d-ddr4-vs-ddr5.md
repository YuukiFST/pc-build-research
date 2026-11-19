# 154 · Lock Gamer Hardware: does the Ryzen 7 5800X3D make DDR5 look unnecessary?

- **Channel:** Lock Gamer Hardware
- **Title:** ELE faz o DDR5 parecer DESNECESSÁRIO? RYZEN 7 5800X3D
- **URL:** https://www.youtube.com/watch?v=wzlUBf1PBeU
- **Date:** 2026-07-03 (18 min per the transcript metadata)
- **Transcript:** `sources/transcripts/20260703_ele-faz-o-ddr5-parecer-desnecessario-ryzen-7-5800x_wzlUBf1PBeU/`
- **Captions:** auto-generated Portuguese (`pt-orig`), translated into English here.
- **Sponsor:** GVG Mall software keys (skipped, numbers kept below).

## Question

Is the Ryzen 7 5800X3D on AM4 with DDR4 still a match for current AM5 and Intel parts on DDR5, now that AI demand has pushed DDR5 prices up?
The creator notes AMD is bringing the 5800X3D back as a 10-year anniversary edition (the same chip with a commemorative badge).
AM4 X3D parts (5800X3D, 5700X3D, 5500X3D; the 5600X3D never reached Brazil, per the creator) sold out quickly, and the 5800X3D reached prices above new-generation CPUs.

**This is a platform comparison, not a same-CPU DDR4 vs DDR5 test:** the DDR4 system runs a different CPU on a different board than the DDR5 systems.

## Test setup

| Item | AM4 | AM5 | Intel |
|---|---|---|---|
| CPU | Ryzen 7 5800X3D | Ryzen 5 9600X, Ryzen 7 9700X | Core Ultra 7 265K |
| Board | X570 | X870 | Z890 |
| Memory | 32 GB DDR4-3600 | Corsair Dominator DDR5-6000 | Corsair Dominator DDR5-6000 |

- Memory timings and the DDR5 capacity are not spoken.
- Shared parts: Corsair H150i liquid cooler, Corsair HX1500i PSU, Corsair MP600 4 TB SSD, GeForce RTX 5090.
- Games at 1080p on low or medium presets to keep the GPU from limiting the CPU.
- Power figures are for the whole platform, not the CPU alone.
- No Ryzen 7000 CPU is in the test. The Core Ultra 7 270K Plus and 250K Plus were not available to the creator.

## Productivity

| Test | Result |
|---|---|
| UL Procyon AI | 5800X3D about 50-60% behind the others; 265K and 9700X highlighted |
| UL Procyon Premiere Pro | 9700X first (8 cores/16 threads vs the 265K's 20 cores/20 threads); spread about 10%; 9700X 10% faster than 5800X3D |
| Blender | 265K 1 min 07 s; 5800X3D 2 min 48 s, "only 20 seconds slower" than the 9600X |
| Cinebench R24 multi-thread | 265K far ahead; 5800X3D nearly tied with the 9600X |
| Cinebench R24 single-thread | 265K ahead; 5800X3D about 40-45% behind the new-generation CPUs |

### Platform power (whole system)

| Workload | 9700X | 265K | 5800X3D | Unattributed |
|---|---|---|---|---|
| Procyon Premiere Pro | about 470 W | 375 W | 410 W | 450 W (spoken between the 9700X and 265K figures; the CPU is not named) |
| Blender | not spoken | 335 W (highest) | not spoken | |
| Gaming average | about 470-480 W for all systems, "tiny" difference | | | |

- The Procyon AI power figures are on screen only ("consumption was ok").

## Gaming, 1080p, RTX 5090 (average / 1% low FPS where spoken)

| Game (preset) | 5800X3D | Others |
|---|---|---|
| Alan Wake 2 (low) | **160 / 116** (best) | 9700X 147 / 111; 5800X3D about 10% ahead |
| Battlefield 6 | **157 / 112** (best average) | 9700X 147 / 109; 265K has the most stable lows (numbers not spoken); all within about 10% |
| Counter-Strike 2 | ties the 9700X on average | 5800X3D about 25% ahead of all on 1% lows |
| Cyberpunk 2077 (medium, no RT) | about 200 average | others about 160 average, 100-105 lows; 5800X3D 20-25% ahead |
| Fortnite (medium) | 412 / 326, behind the newer AMD CPUs | 265K lower average but best lows |
| Horizon Forbidden West (medium) | same average as the 265K, worse lows | 9600X 159 / 107 (low for it); others 5-10% ahead of the 5800X3D |
| Indiana Jones and the Great Circle (medium) | best 1% lows by a good margin | averages within 10-12 FPS |
| Starfield | **117 / 93** (best) | 10-25% behind the 5800X3D; 9700X ahead of the 9600X; 265K about equal to the 9700X |
| Star Wars Outlaws | 1% low 62, average close to the new CPUs | 265K best |
| The Last of Us Part II | on par with the new-generation CPUs | 265K 177 / 137 (best) |

- Most bars beyond the spoken figures are on screen only.
- Summary spoken by the creator: averages and lows across the CPUs differ by 4-6% overall; elsewhere he says the 8-10% difference disappears once a normal GPU is the limit.

## Temperature

- The 5800X3D runs "a bit hotter" than the newer CPUs on the same cooler (first-generation 3D V-Cache sits on top of the cores); no °C figure is spoken.
- None of the tested CPUs ships with a box cooler.

## Prices spoken

| Item | Price |
|---|---|
| Ryzen 7 5800X3D | last time the creator saw it in stock, "almost double or more than double" the price of a Ryzen 5 9600X (no R$ figure) |
| DDR5 memory | "very expensive" since the AI demand surge; no figure |
| Sponsor: Windows 11 Pro key (code LOCK) | about US$ 26 |
| Sponsor: Office 2016 Pro key (code LOCK) | about US$ 29 |

## Creator's conclusions

- The 5800X3D aged very well: on DDR4-3600 it delivers new-generation gaming performance and feeds an RTX 5090 at 1080p.
- With a real GPU limit the CPUs are effectively level; the choice comes down to price and availability.
- Building from scratch: AM5 offers about 10 more years of upgrades (the creator's estimate from AM4's life); Intel LGA 1851 is good value now but a dead-end platform; a 5800X3D only makes sense at whatever price it can be found.
- At almost double the 9600X price, the 5800X3D's premium may be enough to pay for a DDR5 kit; the creator asks viewers to post full platform prices.
- AMD's limited AM4 X3D supply may be deliberate, since the 5800X3D competes with AMD's own DDR5 platform.

## Relevance to the build

- **AM4 X3D + DDR4 vs AM5 + DDR5:** a 5800X3D on DDR4-3600 matched or beat a 9600X and 9700X on DDR5-6000 in most of 10 games at 1080p on an RTX 5090, and won 1% lows in CS2, Cyberpunk 2077 and Indiana Jones (video 154).
  This supports the AM4 alternative (Ryzen 7 5700X3D + B550 + DDR4, about R$ 495 cheaper on CPU+board+RAM, sheet 02) on gaming performance.
  The 5700X3D is a slower-clocked 5800X3D (general knowledge); video 31 covers both chips.
- **No Ryzen 5 7600 data:** the closest AM5 part is the 9600X, which the 5800X3D beat in most games; the 7600 is slower than the 9600X (general knowledge), so it would sit at or below the 9600X here (inference).
- **GPU-bound reality:** at the build's 1080p/1440p with an RX 9060 XT 16GB or RX 9070 GRE, the creator expects the 4-10% CPU gap to vanish (video 154).
- **Productivity favours AM5:** the 5800X3D trails by 10% in Premiere, about 50-60% in Procyon AI and 40-45% in single-thread Cinebench (video 154).
- **Cheap vs fast memory:** the test only uses DDR5-6000, so it says nothing direct about DDR5-5200 CL40 vs 6000 CL30.
  It does show the X3D cache makes DDR4-3600 enough for top gaming results, consistent with video 145's finding that X3D CPUs gain only about 4% from faster memory.
- **Platform life and heat:** AM5 keeps the upgrade path (creator's estimate about 10 years); the 5800X3D runs a little hotter on the same cooler, with no °C figure, which matters in a 40°C room (video 154).
