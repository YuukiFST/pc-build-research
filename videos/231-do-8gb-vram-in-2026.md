# 231 · Daniel Owen: is 8 GB of VRAM that bad in 2026? (RTX 5060 Ti 8 GB vs 16 GB)

- **Channel:** Daniel Owen
- **Title:** Is 8GB of VRAM actually that bad in 2026?
- **URL:** https://www.youtube.com/watch?v=agOFPSwbaiU
- **Date:** 2026-05-23 (26 min)
- **Transcript:** `sources/transcripts/20260523_is-8gb-of-vram-actually-that-bad-in-2026_agOFPSwbaiU/`
- **Captions:** auto-generated (`en-orig`). The RX 9060 XT is captioned "960 XT" / "9600 XT"; the RTX 5060 Ti as "5600 TI". Only spoken numbers appear below; many FPS and VRAM values are only on screen.
- **Sponsor:** none spoken.
- Related: video 57 (RTX 5050 8 GB vs Arc B580 12 GB), video 229 (RTX 5060 Ti 16 GB vs RTX 5070).

## Test setup

- Cards: two identical PNY RTX 5060 Ti, one 8 GB and one 16 GB, so any difference is VRAM.
- CPU and system not spoken.
- All tests at **1440p** output, the five biggest 2026 releases, at max and reduced presets, native and DLSS Balanced.

## Prices (US, May 2026)

| Card | Lowest price | Note |
|---|---|---|
| RTX 5060 Ti 8 GB | US$ 380 | About MSRP; Nvidia prioritized its supply |
| RTX 5060 Ti 16 GB | US$ 515 | Hit worst by the memory-price rise |
| RX 9060 XT 16 GB | about US$ 440 | About 5% slower than the 5060 Ti (Owen, not tested here) |

## Results, 1440p (average FPS)

| Game | Settings | Upscaling | 5060 Ti 16 GB | 5060 Ti 8 GB | 8 GB outcome |
|---|---|---|---|---|---|
| Resident Evil Requiem | Max + RT High | DLSS Balanced | 75 | 47 | **Broken**: lighting renders wrong (clear in cutscenes); 16 GB +60% |
| Resident Evil Requiem | Max + RT High | Native | not spoken | not spoken | "A bit too much" even for 16 GB |
| Resident Evil Requiem | Max + path tracing | DLSS Balanced | not spoken | not spoken | Broken and terrible FPS on 8 GB; Owen would avoid PT on the 16 GB card too |
| Resident Evil Requiem | Normal preset (medium), RT off | Native | not spoken | not spoken | Fine; 2% gap |
| Resident Evil Requiem | Normal preset, RT off | DLSS Balanced | 110 | 108 | Fine |
| Forza Horizon 6 (built-in benchmark) | Extreme + RT (max) | DLSS Balanced | 70 | 38 | **Stutters**, low FPS |
| Forza Horizon 6 | Extreme + RT | Native | 45 | 27 | 16 GB +67%; too heavy for both |
| Forza Horizon 6 | Extreme, no RT (Owen: really a middle preset, 3-4 notches down) | Native | 81 | 63 | Slightly spiky frame times, usable |
| Forza Horizon 6 | Extreme, no RT | DLSS Balanced | 102 | 73 | Small, infrequent stutters on 8 GB |
| Pragmata | "Quality" (max, with RT, no PT) | Native | about equal (not spoken) | about equal | **Broken** lighting in open areas, extra stutters |
| Pragmata | Quality | DLSS Balanced | 105 | 104 | **Broken** lighting, big stutter on zone change |
| Pragmata | Quality + path tracing | DLSS Balanced | about 50 closed areas, low 40s open | 9% higher than 16 GB | **Broken**: higher FPS on 8 GB is a sign of broken rendering |
| Pragmata | "Balanced" preset (medium), RT off | Native | mid-to-low 90s | mid-to-low 90s | Fine, slightly larger frame-time spike on zone load; 16 GB card allocates over 8 GB |
| Crimson Desert | Max + ray reconstruction | DLSS Balanced | not spoken | not spoken | Neither has the performance; about 7 GB allocated |
| Crimson Desert | Ultra (demanding intro scene) | Native | close to 60 | close to 60 | Fine, under 8 GB |
| Crimson Desert | Ultra | DLSS Balanced | 70 | 70 | Fine |
| Subnautica 2 (early access, UE5) | Epic | Native | low (not spoken) | same | Fine, under 8 GB |
| Subnautica 2 | Epic | DLSS Balanced | close to 60 | close to 60 | Fine |
| Subnautica 2 | Medium | Native | well over 60 | well over 60 | Fine |
| Subnautica 2 | Medium | DLSS Balanced | well over 100 | well over 100 | Fine |

- **8 GB falls short at 1440p in 3 of the 5 biggest 2026 releases (60%)**: Resident Evil Requiem max + RT High (even with DLSS Balanced), Forza Horizon 6 at max + RT and still a little at the no-RT Extreme preset, Pragmata max preset (even with DLSS Balanced) and path tracing.
- 8 GB fine: Crimson Desert (about 7 GB at max) and Subnautica 2 (UE5, under 8 GB at Epic).
- Call of Duty max settings "absolutely" go over 8 GB (spoken, not benchmarked here).
- Realistic 8 GB play: Resident Evil Requiem normal + RT off + DLSS Balanced; Forza Horizon 6 Extreme no RT + DLSS Balanced (about 70 FPS, same as 16 GB at max + RT); Pragmata balanced preset.

## Creator's conclusions

- Cannot "in good conscience" recommend an 8 GB GPU in 2026; games are not designed around 8 GB anymore, and the problems are getting more common.
- Every 2026 game still plays fine on 8 GB at reduced settings, with a visual trade-off (mostly losing RT).
- Running out of VRAM can be invisible on a bar chart: broken lighting, low textures or stutter rather than lower FPS. If an 8 GB card beats the 16 GB one, assume broken rendering.
- Competitive online players: mostly not a big deal.
- If going over 8 GB, the RX 9060 XT 16 GB at US$ 440 is easier than the 5060 Ti 16 GB at US$ 515.

## Comparison with video 57

- **Agrees.** Video 57 found 13 of 19 games over 8 GB at 1080p ultra and called the RTX 5050 "a medium settings card only at 1080p"; video 57 also saw low VRAM show as missing textures rather than FPS loss (Hogwarts Legacy). This video finds the same failure mode (broken lighting at normal FPS) at 1440p with upscaling in 2026 games, and the same advice: avoid 8 GB unless budget forces it, fine for competitive games.
- Difference: this video stresses that every 2026 game remains playable on 8 GB at reduced settings; video 57 framed VRAM limits as something that cannot be "DLSS'd away". Both hold: here too DLSS Balanced did not fix Resident Evil Requiem or Pragmata at max.

## Relevance to the build

- Confirms excluding 8 GB cards. The RX 9060 XT 16 GB (cheaper pick) is the card Owen points to over the 5060 Ti 8 GB.
- No 12 GB data here. For the RX 9070 GRE 12 GB, see videos 229 and 232: 12 GB falls short only in Resident Evil Requiem max + RT High native and Black Ops 7 max RT at 1440p.
- 2026 1440p numbers for the 9060 XT / 5060 Ti 16 GB tier: Resident Evil Requiem max + RT High DLSS Balanced 75 FPS; Forza Horizon 6 max + RT DLSS Balanced 70 FPS; Pragmata max DLSS Balanced 105 FPS; Crimson Desert Ultra native near 60 FPS.
