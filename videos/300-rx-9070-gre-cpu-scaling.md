# 300 · Hardware Canucks: RX 9070 GRE CPU scaling, Ryzen 5 5600X vs Ryzen 7 9800X3D

- **Channel:** Hardware Canucks (Mike)
- **Title:** The RX 9070 GRE Might be Worth It Now - CPU Scaling Review
- **URL:** https://www.youtube.com/watch?v=_JnEgw-vyUQ
- **Date:** 2026-07-12 (13 min)
- **Transcript:** `sources/transcripts/20260712_the-rx-9070-gre-might-be-worth-it-now-cpu-scaling__JnEgw-vyUQ/`
- **Captions:** auto-generated (`en-orig`); the captions read "970" for the RX 9070 and "560 Ti" for the RTX 5060 Ti.
- Related: video 288 (Hardware Unboxed GRE review, at 1440p and 4K).

## Test setup

- CPUs: Ryzen 7 9800X3D and Ryzen 5 5600X (AM4, as a drop-in upgrade case). The AM4 system runs "much tighter memory timings"; memory kits are not spoken.
- GPUs: RX 9070 GRE, RX 9070, RX 9060 XT 16GB, RX 7900 GRE, RX 6700 XT (as an upgrade-from card), RTX 5070, RTX 5060 Ti 16GB and the RTX 5060 series.
- 10 games; those named: Battlefield (title not completed in the captions), Baldur's Gate 3, Counter-Strike 2, Cyberpunk 2077, Space Marine (2), Rainbow Six (Siege), Warhammer (title not completed). The first chart's game and a GPU-bound game are not named.
- **Resolution and presets: not spoken.** Per-game FPS are on screen only; the narration speaks percentages.
- Upscaling or frame generation: not mentioned.

## Prices (July 2026, US$ unless stated)

| Item | Price spoken |
|---|---|
| RX 9070 GRE | **US$550**, AMD's MSRP |
| RX 9060 XT 16GB | about US$100 less than the GRE |
| RX 9070 | about US$30 more than the GRE; "sale price of $580 or so"; "under $600, in some cases substantially less" |
| RTX 5060 Ti 16GB | about the GRE's price |
| Ryzen 5 5600X | about US$180; with a GRE, under US$800 |
| RX 7900 GRE | launched at about US$550 a little over 2 years earlier |
| Canada | RX 9070s hard to find, or hundreds of dollars over the GRE, or poorly reviewed models |

## Per-game findings (spoken)

| Game | CPU scaling | RX 9070 GRE position |
|---|---|---|
| First chart (unnamed) | 5600X and 9800X3D identical across all GPUs, small deltas within error | between the RX 9070 and RX 9060 XT; almost double the RX 6700 XT; closer to the RTX 5070 than the 5060 series; the RX 7900 GRE beats it clearly |
| Battlefield | big 1% low gains with the X3D on GPUs above the RX 9060 XT / RTX 5060 Ti class, the GRE included | — |
| GPU-bound game (unnamed) | no difference between CPUs on any GPU | **+31% over the RX 9060 XT**, **12% behind the RX 9070**; the RTX 5060 Ti 16GB is almost 20% lower |
| Baldur's Gate 3 | plateau on the 5600X: every card except the RX 6700 XT gets the same numbers, the GRE included; the 9800X3D lifts most, not the 9060 XT or 6700 XT; an AM4 X3D would give almost 9800X3D results (creator's claim) | — |
| Counter-Strike 2 | identical; the AM4 system holds a slight edge, likely from tighter memory timings | between the RX 9070 and 9060 XT; behind the Nvidia cards |
| Cyberpunk 2077 | — | better frame rates than the RTX 5060 series |
| Space Marine 2 | CPU limit on the 5600X for the RTX 5070, RX 9070 and RX 7900 GRE | tied with the RTX 5060 cards, all without hitting the 5600X ceiling |
| Rainbow Six Siege | a small X3D gain, mainly in 1% lows on some Nvidia cards; the GRE "immune, for the most part" | — |
| Warhammer | GPU-bound; no CPU difference | between the RX 9070 and 9060 XT 16GB; well ahead of the RTX 5060 Ti |

## 10-game averages

| Metric | Value |
|---|---|
| 9800X3D to 5600X, RX 9070, RTX 5070, RX 7900 GRE | lose about **7-10%** in average and 1% lows |
| 9800X3D to 5600X, RX 9070 GRE | about **5%** (the captions read "790 GRE"; the context is the 9070 GRE) |
| 9800X3D to 5600X, RTX 5060 class | less than 5% |
| Without Baldur's Gate 3 | "nearly indistinguishable" between CPUs, except higher-end cards keep better 1% lows on the 9800X3D |
| RX 9070 GRE vs RX 9060 XT 16GB | about **+33%** |
| RX 9070 vs RX 9070 GRE | about **+23%** |

## Creator's conclusions

- In the US the GRE is "completely overpriced" against an RX 9070 under US$600; he cannot recommend it there.
- In Canada, where the cards above it are "hideously overpriced", it is a good mid-tier option.
- It is a good drop-in upgrade for an older system such as a 5600X: little of its performance is lost.
- Shop with about US$50 of flexibility, and consider the used market; the RX 7900 GRE at the same launch price is "mind-blowing" by comparison.

## Relevance to the build

- **Answers in part** the open item on the GRE against the RX 9060 XT 16GB: a third full suite gives about +33% over 10 games (+31% in one GPU-bound game), close to TechPowerUp's +31-35% (sheet 03) and above Tom's +23-29% and MaxMyBuild's +18-24% ([gpu.md](../analysis/gpu.md)).
  The resolution is not spoken, so it does not settle the 1080p gap the open item asks for.
- **RX 9070 over the GRE: +23%** here. Video 288 has the GRE 16-17% behind, and [games-2026.md](../analysis/games-2026.md) "about 17% less speed" (video 225); both equal about +19-20% for the RX 9070 (computed), so this suite shows a slightly wider gap.
- **Build D (Ryzen 5 5500X3D + GRE):** a Zen 3 six-core without V-Cache costs the GRE about 5% against a 9800X3D, with Baldur's Gate 3 the outlier; the 5500X3D is not tested, and the creator says an AM4 X3D removes the Baldur's Gate 3 limit (not measured here).
  The CPU open item on the 5500X3D beside a GRE at 1080p stays open.
- CS2 shows no CPU scaling between the 5600X and 9800X3D on these GPUs, which fits "CS2 does not scale with the two cores" in [cpu.md](../analysis/cpu.md); the resolution is unknown.
- Prices are US$ from July 2026; the Brazilian gap between the GRE and the RX 9070 (R$ 1,000 in gpu.md) is wider than the US$30-50 here.
