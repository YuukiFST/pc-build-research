# 51 · Linus Tech Tips: Intel Arc B580 review vs RTX 4060, RX 7600 and RTX 4060 Ti

- **Channel:** Linus Tech Tips (Linus Sebastian)
- **Title:** THE INTEL ARC B580 IS ACTUALLY GREAT & AFFORDABLE
- **URL:** https://www.youtube.com/watch?v=dboPZUcTAW4
- **Date:** 2024-12-12
- **Duration:** 16 min
- **Transcript:** `sources/transcripts/20241212_the-intel-arc-b580-is-actually-great-affordable_dboPZUcTAW4/` (auto-captions, `en-orig`)

## Context and caption notes

- Launch-day review (Intel Arc B-series, "BMG-G21" die, 20 Xe2 cores, 12 GB VRAM).
- The auto-captions print "RTX 4060" as "46" or "460" and "RTX 4060 Ti" as "460 TI"; "F1 23" as "f123" and "F1 24" as "f124"; "XeSS 2" as "xs2", "xss 2" or "xcss 2". The context fixes these names.
- The B580 price is never printed as "$249": the captions give only "49" (in the mock press-conference line) and a bare "249" at the very end. The US$249 MSRP is therefore partly caption-reconstructed; the US$250 RX 7600 and US$300 RTX 4060 prices are stated clearly.
- **Almost every benchmark result is shown only on screen.** The narration gives rankings ("neck and neck", "behind by nearly 15%") but no per-game FPS numbers. The tables below hold every number spoken; no FPS value is invented for the charts.
- No CPU, RAM or OS for the test bench is named in the narration (only that Cyberpunk RT Ultra failed "on CPUs with 3D V-Cache", which implies an X3D test CPU).

## Prices (US$, as stated, December 2024)

| Card | Price (US$) | Note |
|---|---|---|
| Intel Arc B580 | 249 (captions: "49" and "249") | Partly caption-reconstructed, see above |
| RTX 4060 | 300 | "direct competition" |
| RX 7600 | 250 | "direct competition" |
| RTX 4060 Ti 16 GB | 450 | "80% more expensive" than the B580 |
| RX 7700 XT | 400 | |
| Tower budget the B580 fits | 450-700 | "the only choice" for gamers spending this on a tower (LTT claim) |

## Summary numbers stated

| Comparison | Result |
|---|---|
| B580 vs RTX 4060 and RX 7600, 1080p Cyberpunk 2077 | 4060 and 7600 "behind by nearly 15%"; B580 neck and neck with 4060 Ti 16 GB |
| B580 vs previous gen (A-series), overall | +55% generational uplift |
| B580 vs old flagship (A770, implied), overall | more than +20% |
| B580 vs RTX 4060, 1440p, LTT game suite | +20% (Intel promised +10%; varies with game selection) |
| B580 vs RTX 4060 Ti, 1440p | Gap narrowed to "just a few percent" (exact value not spoken) |
| B580 vs RX 6700 XT, 1440p | B580 overtakes it (no percentage) |
| Intel claims, Xe2 vs last gen | +70% performance per Xe core; +50% energy improvement (Intel figures, not LTT tests) |
| Steam users above 1080p | nearly 37% |
| Hardware Unboxed compatibility test cited | 233 of 250 games completely playable |

## Rasterized benchmarks (1080p)

| Game | B580 result as narrated |
|---|---|
| Cyberpunk 2077 | Neck and neck with RTX 4060 Ti 16 GB; RTX 4060 and RX 7600 nearly 15% behind |
| Red Dead Redemption 2 | Larger lead; in line with RX 7700 XT (US$400). Vulkan driver improvements also lifted the last-gen Arc cards |
| The Last of Us Part I | Falls back in line, still beats RTX 4060 and RX 7600 |
| F1 23 | AMD takes the lead |
| Shadow of the Tomb Raider | Barely above RTX 4060 in average FPS, loses in 1% lows; LTT counts it as a loss |
| Returnal | Neck and neck with RTX 4060 Ti and RX 6700 XT; clear loss to RX 7700 XT |
| Atomic Heart | Loses; the most expensive card on the chart wins |
| Overall 1080p | Short of the RTX 4060 Ti; above the 4060 |

No FPS or 1% low values are spoken for any 1080p game.

## Rasterized benchmarks (1440p)

| Game | B580 result as narrated |
|---|---|
| The Last of Us Part I | Holds its chart position; **B580 1% lows beat the RTX 4060 average FPS** |
| Shadow of the Tomb Raider | Large generational leap (no number) |
| Returnal | All Intel cards climb the ranking |
| Red Dead Redemption 2 | Intel "did bloody" well (captions "bloy") |
| Cyberpunk 2077 | Beats the competition; GTX 1060 and GTX 1650 far behind |
| Atomic Heart, F1 23 | "Strong if not mind-blowing" |
| Overall 1440p | +20% over RTX 4060; a few percent below RTX 4060 Ti; above RX 6700 XT |

No FPS or 1% low values are spoken for any 1440p game.

## Ray-tracing benchmarks

| Game | Res / settings | B580 result as narrated |
|---|---|---|
| Atomic Heart RT | 1080p | Nvidia beats the B580 "in a big way" |
| Returnal RT | 1080p | Catches up to RTX 4060 Ti |
| F1 23 RT | 1080p | Falls back into the pack |
| Overall RT | 1080p | 60+ FPS achievable with some settings tweaks |
| All RT titles | 1440p Ultra | **No card tested breaks 60 FPS average in any title** |
| Returnal RT | 1440p Ultra | Sizable lead over RTX 4060, credited to the extra VRAM |
| F1 23 RT | 1440p Ultra | Lead over RTX 4060 |
| Atomic Heart RT | 1440p Ultra | No win for the B580; RX 7600 far behind |
| Cyberpunk 2077 RT Ultra | — | Not tested: fails to run at Ultra RT on CPUs with 3D V-Cache; Intel is aware and working on it |
| Indiana Jones | — | Not tested (no time); mentioned as a game needing more than 8 GB VRAM / RT |

## Upscaling and frame generation (XeSS 2 vs DLSS)

| Test | Result |
|---|---|
| Cyberpunk 2077, 1440p, highest-quality upscaling | B580 wins on FPS from raw performance. Upscaling uplift: Nvidia +42% (1% lows) and +32% (average); Intel about +20% |
| Cyberpunk 2077, 4K, upscaling | Same trend; B580 wins; RTX 4060 below 30 FPS |
| Cyberpunk 2077, 4K native, low settings | No great frame rates (no number) |
| F1 24, XeSS 2 frame generation | +70% over the upscaled result; about 2x native. Near-identical image to native; tire artifacts come from upscaling, not frame gen |
| F1 24, 4K, XeSS 2 on | Over 100 FPS |

## Productivity

| Test | Result |
|---|---|
| AV1 encode | Clear gain over last gen; slower than Nvidia NVENC. AMD outputs the wrong resolution (1920x1082), a hardware-level issue |
| H.264 encode | B580 fastest, small margins |
| Blender (OptiX) | Nvidia RT-core cards dominate; B580 significantly slower than Intel's last-gen cards (Intel: expected) |
| Stable Diffusion | B580 leads by a big margin |
| Computer vision | B580 loses to RTX 4060, barely |

No scores are spoken for the productivity tests.

## Power and thermals

| Item | Value |
|---|---|
| B580 hotspot, synthetic and gaming | never above **76°C** |
| B580 TDP target | 190 W |
| RX 7600 and RTX 4060 Ti | 165 W (B580 "25 W more") |
| RTX 4060 | 115 W (B580 "75 W more") |
| Power connector | 1x PCIe 8-pin; max 225 W through that connector |
| Transient spikes measured | up to **241 W** (F1) |
| Recommended PSU | 600 W or more |
| Perf per watt | Nvidia "clean victory" (no number) |

- Cooler: new flow-through design over a short PCB.
- Ambient temperature of the test is not stated.

## Creator's conclusions

- The first good budget GPU in over 5 years; no corners cut; 12 GB VRAM.
- For high-refresh 1080p it is a real recommendation, not "the least worst thing", and it is capable at 1440p.
- Requires a motherboard with Resizable BAR support.
- Owners of a higher-tier older card such as an RTX 3060 Ti should not feel compelled to upgrade.
- Drivers: most of the first-generation bugs are fixed, but issues remain (e.g. Cyberpunk RT Ultra on X3D CPUs).
- Risks: AMD and Nvidia launch new generations in early 2025 and may undercut it; US tariffs may hurt pricing.

## Relevance to the build

- At its US$249 MSRP (December 2024), the B580 beat the US$300 RTX 4060 by about 20% at 1440p and by about 15% in 1080p Cyberpunk, with 12 GB vs 8 GB. That made it the value pick in its launch window. Video 41 notes partner B580s at about US$300 and sometimes in the US$400s by March 2025, so check the Brazilian street price.
- 12 GB VRAM shows up in the numbers: TLOU Part I 1440p lows above the 4060's average, and RT leads at 1440p Ultra.
- **CPU overhead is not tested here.** The video uses a single (implied X3D) test CPU. Pairing with a budget CPU is an open question for other videos (inference).
- **Resizable BAR is mandatory:** fine on any AM4 B550 / AM5 board in this repo (general knowledge).
- Hotspot 76°C in a 21-22°C lab is assumed (not stated); at 40°C ambient expect roughly 90-95°C hotspot (inference). Still under typical throttle points, but case airflow matters.
- Power: 190 W TDP with 241 W spikes. A quality 600 W+ PSU covers it; it draws 75 W more than an RTX 4060, which is more heat in a hot room.
- RT and productivity (Blender) favour Nvidia; Stable Diffusion and H.264 favour the B580.
- Data is from December 2024, before RTX 50 / RX 9000; weigh it against newer videos (e.g. video 29, RTX 5060).
