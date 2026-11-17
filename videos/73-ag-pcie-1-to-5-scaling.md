# 73 · PCIe 1.1 vs 2 vs 3 vs 4 vs 5, RX 9070 and RTX 5070, gaming and productivity

- **Channel:** Ancient Gameplays (Fabio)
- **Title:** PCI Express 1 vs 2 vs 3 vs 4 vs 5 - AMD & NVIDIA Productivity & Gaming Benchmarks
- **URL:** https://www.youtube.com/watch?v=FD-LB7dTeLY
- **Date:** 2026-05-24
- **Duration:** 13 min
- **Transcript:** `sources/transcripts/20260524_pci-express-1-vs-2-vs-3-vs-4-vs-5-amd-nvidia-produ_FD-LB7dTeLY/` (fetched with `--lang en`, track `en`)
- **Captions:** the track is labelled `en`, but the text reads as auto-generated (inference from the garbling): "RX 970" for RX 9070, "RTX 570" for RTX 5070 (the creator also says "RTX 5070" correctly in places), "970 XT" for RX 9070 XT, "Ark Raiders" for Arc Raiders, "LTCS" for LTSC, "take off" (probably "path tracing" or "frame gen"; illegible, not resolved).
  The creator's name is not spoken; "Fabio" is general knowledge.

## Test setup

- GPUs: **Radeon RX 9070** (captions "RX 970"; recorded as the non-XT because the creator separately names the "970 XT", inference) and **GeForce RTX 5070 12GB** (12 GB VRAM spoken).
- PCIe generations: 1.1, 2.0, 3.0, 4.0, 5.0. The creator does not say how he forced each mode (BIOS setting is the usual method, general knowledge).
- **CPU, motherboard, RAM and lane width are not spoken.** Both cards are x16 parts (general knowledge), so the runs are presumably x16 (inference).
- Resolutions: 1440p and 4K. **No 1080p data.**
- Settings per game are not spoken except Cyberpunk 2077 (path tracing + upscaling + frame generation) and Resident Evil Requiem (DirectStorage, ray tracing and upscaling, per the creator's explanation).
- The video shows charts; the narration speaks almost no FPS values. Every number spoken is in the tables below; per-game FPS are **not in the transcript** and are not guessed.

## Background stated by the creator

| Item | Value as spoken |
|---|---|
| PCIe 1.1 release | 2005 |
| PCIe 5.0 on mainstream boards | end of 2021 |
| Lanes on GPUs | 8 or 16; x8 on lower-tier cards (RX 7600, RTX 4060, RTX 5060) |
| RX 9070 XT | 16 lanes of PCIe 5.0 |
| Bandwidth per generation | doubles each generation: PCIe 4.0 x8 = PCIe 3.0 x16; PCIe 5.0 x8 = PCIe 4.0 x16 |

## Gaming results (1440p and 4K)

Only qualitative calls unless a number is shown.

| Game | Res | RX 9070 | RTX 5070 |
|---|---|---|---|
| The Alters | 1440p | Scales with PCIe; biggest gaps in 1% lows; "inconsistent" results | Scales; biggest gaps in 1% lows |
| The Alters | 4K | PCIe 3, 4, 5 about the same; only PCIe 2 (and below) lower | Same |
| Battlefield 6 | 1440p | PCIe 2 "considerably faster" than 1.1; **PCIe 5 +4% vs PCIe 4** | PCIe 2 "considerably faster" than 1.1; **PCIe 5 +14% vs PCIe 4** |
| Battlefield 6 | 4K | Differences fade after PCIe 3 | Same |
| Resident Evil Requiem | 1440p | PCIe 4 and 5 "much smoother"; 1% lows vary run to run (stutters) | Low 1% lows, blamed on 12 GB VRAM |
| Resident Evil Requiem | 4K | Inconsistent 1% lows | "Decent performance" |
| Arc Raiders | 1440p | All within margin of error except PCIe 1.1 | Same |
| Arc Raiders | 4K | PCIe 1.1 vs 5: "absolutely no difference" | Same |
| Alan Wake 2 | 1440p | Gains mostly in 1% lows | Follows; PCIe 5 "only slightly faster" on average |
| Alan Wake 2 | 4K | Everything except PCIe 1.1 about the same | Same |
| Death Stranding (DirectStorage) | 1440p | Everything except PCIe 1.1 almost the same; slightly better 1% lows on newer gens | Same |
| Death Stranding | 4K | No change; PCIe 1.1 "perfectly usable" | Same |
| Crimson Desert | 1440p | Fine even on PCIe 1.1; PCIe 2.0 loses some 1% low; PCIe 3+ "enough" | Same |
| Crimson Desert | 4K | Same as 1440p | Same |
| Cyberpunk 2077 (PT + upscaling + FG) | 1440p | Bigger average gain after PCIe 3 | Gain mostly in 1% lows |
| Cyberpunk 2077 (PT + upscaling + FG) | 4K | Lower average than the 5070, better 1% lows | Higher average but "considerably lower" 1% lows; creator blames 12 GB VRAM refilled over the bus |

### Average across games (baseline PCIe 3.0)

| Res | RX 9070 | RTX 5070 |
|---|---|---|
| 1440p | Up to **+12%** 1% lows on PCIe 4 and 5 | Up to **+3%** average on PCIe 5; the creator then says "slightly lower averages, which is odd" (which generation is lower is not clear in the narration) |
| 4K | Up to **+9%** 1% lows ("9% more performance") | All within margin of error |
| Both | PCIe 2 and 1.1 below the rest | Same |

## Productivity results

| Test | RX 9070 | RTX 5070 |
|---|---|---|
| SPECviewperf 15, CATIA | Barely changes across gens | **+6%** from PCIe 1.1 to 5 |
| SPECviewperf 15, Maya | **+15%** PCIe 1.1 to 2, **+19%** PCIe 2 to 3, then flat | Flat from about PCIe 3; much smaller differences |
| UL Procyon Computer Vision 2.0 (AI, GPU only) | Gains up to PCIe 5, smaller after PCIe 3 | Same; 5070 "completely demolishing" the 9070 in score (no score spoken) |
| Local LLM text generation | Minimal PCIe gains, almost none after PCIe 3 | Same; 5070 "quite stronger" (no number spoken) |
| Blender, Monster Under the Bed | About **10 s faster** per render than the 5070 | Slower |
| Blender, PCIe effect | "Irrelevant" | "Irrelevant" |

The creator extrapolates the Blender gap: a 10 s video at 60 FPS would render **100 minutes faster** on the RX 9070 (600 frames x 10 s = 6000 s, consistent with a per-frame gap, arithmetic check).

## Sponsor (GVGMall, prices as spoken, US$, 2026-05-24)

| Item | Price |
|---|---|
| Windows 11 key with code (captions "SKG") | US$25 |
| Windows 10 key with code | US$15 |
| Discount code | 30% off |

## Creator's conclusions

- PCIe 3.0 and above give almost the same performance; differences show mostly in 1% lows. Bandwidth is "more than enough" in "like 99% of games".
- Lower FPS output needs less bandwidth, so higher resolutions hide PCIe differences.
- Even PCIe 1.1 and 2.0 are usable in most cases if you are not pushing very high FPS.
- Real cases: a PCIe 4.0 board with an older CPU that only supports PCIe 3.0, or a PCIe 5.0 system with a PCIe 4.0 GPU; both are fine.
- For mid-tier cards like the RTX 5070 and RX 9070, PCIe generation does not matter today; maybe it will when common GPUs approach an RTX 5090. He cites Hardware Unboxed's RTX 5090 test with a 9800X3D as also showing no issues.
- Exception he names himself: the 12 GB RTX 5070 loses 1% lows when VRAM runs out (RE Requiem, Cyberpunk PT at 4K).

## Relevance to the build

- **Agrees with video 65 on the mechanism, disagrees on the stakes.** Here, cards with enough VRAM (16 GB RX 9070) lose at most 9-12% in 1% lows going from PCIe 4/5 down to 3.0. Video 65 shows the 8GB 9060 XT collapsing on PCIe 3.0 once VRAM spills. The two are consistent: PCIe only matters when VRAM runs out, and then it matters a lot. The 12 GB RTX 5070's worse 1% lows here are the same effect at a smaller scale.
- **RX 9070 / 9070 GRE / 9070 XT on an AM4 PCIe 3.0 board:** expect about the same averages and up to 12% lower 1% lows at 1440p vs PCIe 4.0 (RX 9070 data). Acceptable, not free. A B850 board avoids it.
- **AM5 B850, PCIe 4.0 vs 5.0 GPU slot:** for the RX 9070 the gain from 4.0 to 5.0 was 4% at most in the one game with a number (Battlefield 6, 1440p). Not worth paying extra for a 5.0 GPU slot with these cards.
- **Arc B580 (PCIe 4.0 x8) and x8 slot sharing:** not tested here. By the creator's own rule, PCIe 4.0 x8 = PCIe 3.0 x16 bandwidth, and B580 on PCIe 3.0 is x8 at 3.0 = PCIe 2.0 x16 (general knowledge from the doubling rule). This video shows PCIe 2.0 x16 equivalents losing 1% lows in several games, so keep the B580 off PCIe 3.0 boards (inference).
- **RX 9060 XT 16GB (x16):** not tested, but with 16 GB this video suggests PCIe 3.0 costs only 1% lows (inference); video 65 measured the 16GB on PCIe 3.0 directly.
- **Budget boards that drop to x8 when a second slot is used:** an x16 card at PCIe 4.0 x8 behaves like PCIe 3.0 x16, which this video rates as fine for 16 GB cards (inference). For 8GB cards, follow video 65 and avoid it.
- No 1080p data. At 1080p, FPS is higher, so by the creator's own reasoning PCIe differences should be larger than at 1440p (inference, not measured).
- No CPU, board or temperature data; the 40°C ambient adds no constraint from this video. Unknown test CPU limits how far the numbers transfer.
- No hardware prices. The sponsor prices are software keys, not relevant to the build.
