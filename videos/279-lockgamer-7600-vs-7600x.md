# 279 · Lock Gamer Hardware: Ryzen 5 7600 against the Ryzen 5 7600X

- **Channel:** Lock Gamer Hardware
- **Title:** RYZEN 5 7600 vs 5 7600X: TESTES LADO A LADO EM GAMES, BENCHMARKS, CONSUMO, PREÇO. Qual escolher?
- **URL:** https://www.youtube.com/watch?v=9ZUzui9quvo
- **Date:** 2023-05-31 (18 min)
- **Transcript:** `sources/transcripts/20230531_ryzen-5-7600-vs-5-7600x-testes-lado-a-lado-em-game_9ZUzui9quvo/`
- **Captions:** auto-generated Portuguese (`pt-orig`), translated into English here; the transcript opens with a fragment of the closing remarks.
  The captions garble several game names and numbers, marked below.
- **Related notes:** the 7600X's launch review (video 182), HUB's Ryzen 5 roundup (video 187) and the 7600 vs 7600X power figures (video 34).

## The CPUs (as the creator lists them)

| Item | Ryzen 5 7600 | Ryzen 5 7600X |
|---|---|---|
| Architecture / node | Zen 4, 5 nm | Zen 4, 5 nm |
| Cores / threads | 6 / 12 | 6 / 12 |
| Base clock | 3.8 GHz | 4.7 GHz |
| Boost clock | "a little" lower (no figure spoken) | higher |
| TDP | 65 W | not spoken (higher) |
| Box cooler | Wraith Stealth | none |
| Overclocking | unlocked; PBO available | unlocked |
| Thermal limit | about 95°C, then clocks drop to hold it (both) | |

## Test setup

- Board: B650 AORUS Master (the auto-captions say "b650 e a hora os Master").
- Memory: 32 GB Kingston Fury Renegade DDR5-6000.
- Storage: Kingston Fury Renegade PCIe 4.0 SSD (the auto-captions garble the capacity as "dois telas").
- PSU: Cooler Master V850 Gold V2.
- GPU: RTX 4090.
- Cooler: AORUS Waterforce X 360, 360 mm AIO, on both CPUs (the 7600's box cooler was not used).
- 1080p, Windows 11, Resizable BAR on.
- Power figures are for the whole system.
- Ambient is not stated.

## Productivity

| Test | 7600X | 7600 |
|---|---|---|
| Blender (time) | 2:33 | 2:47 |
| Cinebench R20 single | 757 | 720 |
| Cinebench R20 multi | 6,023 | 5,572 |

## Games, 1080p, RTX 4090 (average / 1% low FPS)

| Game | 7600X | 7600 | Notes |
|---|---|---|---|
| CS:GO | 940 / 272 | 915 / 254 | built-in benchmark |
| Control (the auto-captions say "encontrou") | 240 / 138 | 235 / 134 | the game caps near 240 FPS |
| Cyberpunk 2077 | 164 / 105 | **169 / 111** | repeated runs gave the same result |
| The auto-captions cut the game name ("já em 105") | **291 / 225** | 248 / 192 | repeated several times |
| Far Cry 6 | **146 / 99** | 131 / 86 | |
| GTA V | 177 or 178 | 177 or 178 | technical tie at about the game's 184 FPS limit; the 7600 had slightly better lows (no figures) |
| The auto-captions cut the game name ("embora fora o 760 x 6") | 232 / 164 | 225 / 158 | |
| Red Dead Redemption 2 | the auto-captions cut the average ("1502") | 156 average (as spoken, attribution unclear) | the 7600 had slightly better lows; about 150 FPS for both |
| Spider-Man Remastered | 141 / the auto-captions cut the low ("64") | 138 / 106 | technical tie on lows |
| The auto-captions cut the game name ("Mas normalmente bem 2") | **308 / 195** | 289 / 187 | CPU-heavy game, almost 30 FPS apart |
| Watch Dogs Legion | 137 / 106 | 140 / 104 | technical tie |
| World War Z (as "World warzinho"; Vulkan) | the auto-captions cut the average ("48") / 290 | 394 / 274 | |
| **Average** | 7600X 4% ahead | | the creator later says "about 5%"; single games range from 0 to 10-15% |

## Temperature and power (same 360 mm AIO)

| Measure | 7600X | 7600 |
|---|---|---|
| CPU temperature peak, Cyberpunk 2077 | about 60°C | about 60°C |
| CPU temperature max, Blender | 84°C | 66°C |
| System power peak, Cyberpunk 2077 | 460 W | 415 W |
| System power, Blender | 220 W | 180 W (the auto-captions say "r$ 700") |

## Creator's conclusions

- For gaming, the non-X 7600 is usually the better buy: few games use the 7600X's extra clock, and a GPU weaker than an RTX 4090 erases the 4%.
- For productivity, or when the price gap is very small, the 7600X makes sense.
- The MSRP gap is "much more than 4-5%"; judge by percentage of performance against percentage of price.
- The 7600's box cooler is enough for gaming "unless you live somewhere extremely hot"; a cheap aftermarket cooler fixes it.
- Building new, AM5 gets close to a 5800X3D with a longer-lived platform and DDR5.

## Relevance to the build

- **Answers in part "Ryzen 5 7600X temperature against the 7600":** in games both peak about 60°C on a 360 mm AIO; under Blender the 7600X reaches 84°C against 66°C, and the system draws 40-45 W more (video 279).
  The ambient is not stated, so the high-ambient part stays open.
- This supports the `cpu.md` alternative "Ryzen 5 7600 ... the cooler-running base for a hot room" under all-core load, while showing no gaming temperature gap on a strong cooler.
- **Speed gap:** 4% for the 7600X on an RTX 4090 in 2023 (video 279), above the 2-3% in `cpu.md` from video 187; both are small against build B's GPU-bound play.
- The `cooler.md` reason for build B's dual tower ("the 7600X draws 116 W all-core ... and over 100 W in some games") is not contradicted: this video shows the all-core heat gap, and its gaming peak (60°C) is on a 360 mm AIO, not a tower.
