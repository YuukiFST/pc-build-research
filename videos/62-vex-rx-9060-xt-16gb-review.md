# 62 · Vex: RX 9060 XT 16GB review, ray tracing vs RTX 5060

- **Channel:** Vex
- **Title:** AMD GPUs are Better at RTX Now.. — RX 9060 XT 16GB Review!
- **URL:** https://www.youtube.com/watch?v=DJf0qCHZHs0
- **Date:** 2025-06-13
- **Duration:** 28 min
- **Transcript:** `sources/transcripts/20250613_amd-gpus-are-better-at-rtx-now-rx-9060-xt-16gb-rev_DJf0qCHZHs0/` (fetched with `--lang en`, caption track `en`; the header does not say manual or auto, and the mangled model names below point to auto-generated captions, inference)

## Context and caption notes

- Review of the RX 9060 XT 16GB framed around ray tracing: the creator argues that 8 GB Nvidia cards cannot use the "RTX" feature they are named for.
- Card under test: **Asus Prime RX 9060 XT 16GB**, sent by AMD. AMD declined to send the 8 GB model when the creator asked.
- Main comparison: RTX 5060 8GB. Also RX 7600 XT, RX 7700 XT, RX 9070 XT and RTX 5060 Ti 16GB from his own testing; RTX 5060 Ti 8GB, RTX 5070, RX 9070 and Arc B580 mostly via other channels' charts (Hardware Unboxed, Daniel Owen).
- **Test setup:** PCIe **Gen 4** (his riser cable does not run Gen 5, though the board supports it). The CPU, RAM, driver versions and game settings beyond the ones named per row are **not stated**.
- The captions mangle model names: "960 XT" / "96 XT" / "96 TXT" / "60 XT" / "9660" = RX 9060 XT; "560" / "560 Ti" = RTX 5060 / 5060 Ti; "970 XT" / "97 XT" = RX 9070 XT; "1570 Ti" = most likely "one 5070 Ti" (inference). Context fixes these; other garbled passages are flagged per row.
- Garbled numbers kept as notes, not guessed:
  - 5060 Ti 8GB vs 9060 XT 16GB at 1440p: "There's a 70 there's 8 FPS difference" (illegible gap).
  - The 9060 XT PCIe interface is captioned "x6"; the context contrasts it with the 5060's x8, so it is presumably x16 (inference, the captions do not say 16).
  - "800 balls on the bottom. 800 balls" is noise with no usable number.
- **No temperature, noise or clock figures.** The creator only says "the temperature is under control". Power appears as approximate on-screen readings in two games.

## Card notes (Asus Prime RX 9060 XT 16GB)

| Item | Stated |
|---|---|
| Fans | 3 |
| Heat pipes | 2 ("absolutely massive" card, only two heat pipes) |
| Backplate | Metal, with thermal pads on the back |
| Memory | 16 GB, clamshell (chips on both sides of the PCB) |
| Dual BIOS | Present; no performance difference between the two positions |
| Temperature | "Under control", no number |
| Pricing | Believed to be an MSRP model |
| Bus vs 9070 XT | "Basically half of a 9070 XT" in every metric: bus width, die size; 9070 XT has about twice the memory bandwidth |

## Prices quoted (US$, US market, June 2025)

| Card | Price | Note |
|---|---|---|
| RTX 5060 8GB | 300 | Available at MSRP |
| RTX 5060 Ti 8GB | 380 | At MSRP |
| RTX 5060 Ti 16GB | 430 MSRP | One listing at MSRP; many at 480; "regularly more available at 480" |
| RX 9060 XT 16GB | 350 MSRP | Often sold out; Micro Center had one at 350, two in stock |
| RX 9060 XT 8GB | 300 | "MSRP price" |
| Arc B580 12GB | 250 | 50 less than the RTX 5060 |
| RX 7600 XT | 330 | Last-gen price; 9060 XT is 20 more |
| RX 7700 XT | 450 launch | About 400 for much of its life, as low as 380 |
| RTX 5070 12GB | 550 | |
| RX 9070 XT | 600 | "AMD's $600 graphics card"; on the market "over twice as much" as the 9060 XT 16GB |
| RTX 5070 Ti 16GB | 840 | "Two 9060 XT 16GB for the price of one 5070 Ti" |

## VRAM demo: Cyberpunk 2077 (RX 9060 XT 16GB)

| Setting | VRAM used | FPS effect |
|---|---|---|
| No ray tracing | about 6.3 GB | Baseline (no FPS stated) |
| RT reflections only | almost +2 GB | FPS "cut almost in half" |
| RT reflections + sun/local shadows + RT lighting Ultra | 9.3 GB (+3 GB over baseline) | "Unusable territory" (no FPS stated) |

## Ray tracing: RX 9060 XT 16GB vs RTX 5060 8GB (Vex, PCIe Gen 4)

| Game | Res / settings | 9060 XT vs 5060 (avg) | 1% lows | Absolute FPS stated |
|---|---|---|---|---|
| Assassin's Creed Shadows | 1080p, RT "everywhere" | +27% | not stated | not stated |
| Cyberpunk 2077 | 1080p, RT reflections, native | +59% | +100% | 9060 XT about 60 |
| Cyberpunk 2077 | 1080p, RT reflections, upscaling (about 720p internal) | +64% | +129% | 9060 XT over 90; 5060 below 60 |
| Cyberpunk 2077 | 1440p, upscaling | +210% | not stated | not stated; 5060 stutters (creator blames DLSS 4 Transformer model memory use; older DLSS model "a little better") |
| Cyberpunk 2077 | 1080p, RT Overdrive (path tracing), upscaling | 5060 not tested ("wouldn't even attempt") | | 9060 XT "a little over 30" |
| A Plague Tale: Requiem | 1080p, RT shadows | +17% | not stated | not stated; 5060 not VRAM-limited in this short run |
| Ratchet & Clank: Rift Apart | 1080p, RT High | +74% | not stated | not stated |
| Ratchet & Clank: Rift Apart | 1440p, upscaling | +147% | not stated | 9060 XT 74 |
| Spider-Man: Miles Morales | not stated | gameplay shown, no number | | 5060 visibly struggles (8 GB) |
| Doom: The Dark Ages | 1440p, upscaling (always RT) | 9060 XT ahead, no number | | "Pretty comfortable" on 9060 XT; 5060 not VRAM-limited |
| Black Myth: Wukong | 1080p, upscaling | **-38%** (5060 wins) | -33% | 5060 42 |
| Alan Wake 2 | 1080p, upscaling (about 720p internal) | about even | | Neither above 30 |
| **Average, all RT tests** | 1080p | **+42%** | **+71%** | |
| **Average, all RT tests** | 1440p | **+64%** | **+98%** | |

## PCIe scaling (Hardware Unboxed data shown by Vex, game not named in the captions)

| Card | PCIe Gen 5 | PCIe Gen 4 | PCIe Gen 3 |
|---|---|---|---|
| RX 9060 XT 8GB | about 53 FPS | about 45 FPS | about 32 FPS |
| RX 9060 XT 16GB | | | 68 FPS (above every 8 GB result) |

- Lanes: RTX 5060 is PCIe x8; RX 9060 XT is wider (captioned "x6", see caption notes). On older boards the 5060 gets half the bandwidth once it spills VRAM into system RAM.

## Other comparisons

| Comparison | Res / mode | Result | Source |
|---|---|---|---|
| RTX 5060 Ti 8GB vs 9060 XT 16GB | 1440p, raster | 5060 Ti 8GB 62 FPS; gap illegible ("a 70 there's 8 FPS difference") | Vex |
| RTX 5060 Ti 16GB vs 9060 XT 16GB | 1080p, RT | 5060 Ti +25% | Vex |
| RTX 5060 Ti 16GB vs 9060 XT 16GB | 1440p native, RT | 5060 Ti +31%; 5060 Ti averages about 35 FPS | Vex |
| Arc B580 12GB vs RTX 5060 | RT | "A lot closer than you might think", average about even; no number | Vex |
| RX 9070 XT vs RTX 5070 | RT | "About neck and neck"; RX 9070 at 59 FPS, "relatively close" to the 5070 | Hardware Unboxed chart |
| RX 9070 XT vs RTX 5070 | Cyberpunk RT Ultra, performance upscaling | 9070 XT +22%; RX 9070 also beats the 5070; 9070 uses almost 10 GB, allocates over 12 GB | Daniel Owen chart |
| RX 9060 XT 16GB vs RX 7600 XT | 1080p raster, average | +39% | Vex |
| RX 9060 XT 16GB vs RX 7600 XT | 1440p raster, average | +43% | Vex |
| RX 9060 XT 16GB vs RX 7600 XT | RT, average | about 2x (100% faster) | Vex |
| RX 9060 XT 16GB vs RX 7700 XT 12GB | raster | about the same | Vex |
| RX 9060 XT 16GB vs RX 7700 XT 12GB | 1080p RT, no upscaling | 9060 XT about +35% | Vex |
| RX 9070 XT vs RX 9060 XT 16GB | 1440p raster, average | 9070 XT +68% | Vex |
| RX 9070 XT vs RX 9060 XT 16GB | 4K raster, average | 9070 XT +82% (creator attributes to memory bandwidth) | Vex |
| RX 9060 XT 16GB vs RTX 5060 | raster | "Pretty significant" uplifts in many games, no number | Vex |

## Power (approximate on-screen readings)

| Game / mode | RX 9060 XT 16GB | RX 7700 XT |
|---|---|---|
| Kingdom Come: Deliverance 2, raster (9060 XT slightly higher FPS) | around 175 W | over 200 W, about 210-215 W much of the time |
| Alan Wake 2, 1080p, RT Medium, quality upscaling | about 175 W | over 220 W much of the time |

## Creator's conclusions

- At US$350 the RX 9060 XT 16GB is "a really good deal" and recommended; it beats the RTX 5060 in RT by 42% (1080p) and 64% (1440p) on average, mostly because 8 GB runs out.
- RT is still not really usable on either card at 1440p; he "wouldn't really recommend" RT on the 9060 XT, but upscaled 1080p RT is playable in several titles.
- With 16 GB on both sides, the RTX 5060 Ti 16GB is 25-31% faster in RT, but costs US$430-480.
- Nvidia's first card with both the VRAM and RT performance to use RT is the RTX 5070 Ti at US$840; the RTX 5070's 12 GB limits it in heavy RT.
- The RX 9060 XT 8GB "poisons the well"; a follow-up video on it is promised.
- Generational gain over the RX 7600 XT is large (+39-43% raster, 2x RT) for US$20 more; it matches the RX 7700 XT in raster at about 35-45 W less.

## Relevance to the build

- Supports the **RX 9060 XT 16GB** as the budget 1440p option: in raster it matches an RX 7700 XT, and it is the 8 GB vs 16 GB difference that decides RT and 1440p results.
- **Board power about 175 W** (raster and RT) is the first power figure for the 9060 XT 16GB in this repo; a quality 550-650 W PSU is ample (inference).
- **No temperature number.** The Asus Prime has only 2 heat pipes on a triple-fan cooler; with 40°C ambient, a model with a heavier cooler is a safer pick until a measured temperature is recorded (inference).
- The **RX 9070 XT** is +68% at 1440p raster for over twice the price (June 2025 US prices): the jump for 1440p high refresh, not a value pick.
- Arc B580 (12 GB, US$250) is about even with the RTX 5060 in RT on average per the creator, with no per-game numbers.
- PCIe lanes matter only when VRAM spills: the 16 GB card on Gen 3 (68 FPS) still beat the 8 GB card on Gen 5 (53 FPS) in the HUB chart. An AM5 board (Gen 4 or Gen 5) is not a constraint here (inference).
- Prices are US launch-period street/MSRP figures from June 2025, not Brazilian prices.
