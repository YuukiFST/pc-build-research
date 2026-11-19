# 149 · JayzTwoCents: DDR5-7200 vs 6400 vs 4800 for gaming (Intel)

- **Channel:** JayzTwoCents
- **Title:** Stop wasting money on fast Ram!! 7200MHz vs 4800MHz...
- **URL:** https://www.youtube.com/watch?v=W_lbsSFYVvc
- **Date:** 2024-02-21 (18 min)
- **Transcript:** `sources/transcripts/20240221_stop-wasting-money-on-fast-ram-7200mhz-vs-4800mhz_W_lbsSFYVvc/`
- **Captions:** auto-generated (`en-orig`); several numbers in the Borderlands segment are garbled.

## Test setup

- CPU: Core i9-13900K (captioned "139k") with an automatic AI overclock. GPU: RTX 4080 Super.
- Memory, 32GB kits:
  - G.Skill Trident Z5 DDR5-7200 CL34 (XMP).
  - The same Trident kit at JEDEC base speed, DDR5-4800 CL40.
  - Team Group T-Force RGB DDR5-6400 CL38 (different kit, so timings also change).
- Resolutions: 1080p, 1440p, 4K. **No AMD CPU tested.**

## Results

| Test | DDR5-7200 CL34 | DDR5-6400 CL38 | DDR5-4800 CL40 | Note |
|---|---|---|---|---|
| 3DMark Port Royal | 18,676 | 18,545 | 18,598 | margin of error |
| 3DMark Time Spy Extreme | 14,730 | 14,486 | 14,714 | |
| Borderlands, 1080p | 5 FPS behind the 4800 | — | fastest by 5 FPS | figures not spoken |
| Borderlands, 1440p | 194 (as captioned) | 191 | about 1% from the others | captions garbled |
| Borderlands, 4K | not spoken | 103 | not spoken | the captions also say "257" without a clear label |
| Cyberpunk 2077 (no RT), 1080p | a couple of FPS above the 4800 | **204** (fastest) | not spoken | |
| Cyberpunk 2077 (no RT), 1440p / 4K | faster than the 6400 | 126 / 58 | 1 FPS above the 7200 at 1440p; equal at 4K | run-to-run variance 1-2 FPS |
| Cyberpunk 2077 (RT), 1080p | 103 | 103 | 102-103 | margin of error |
| Cyberpunk 2077 (RT), 1440p | 65-66 | 65-66 | 65-66 | captioned as 65 vs 66 |
| Cyberpunk 2077 (RT), 4K | 32 | 32 | 31 | |
| Shadow of the Tomb Raider, 1080p | **308** | about 298 (10 FPS less) | 287 | linear scaling |
| Shadow of the Tomb Raider, 1440p | 261 | 257 | 248 | |
| Shadow of the Tomb Raider, 4K | no difference | no difference | no difference | |
| Shadow of the Tomb Raider (RT), 1080p | 255 | 246 | 239 | |
| Shadow of the Tomb Raider (RT), 1440p | 189 | 188 | 188 | |
| Shadow of the Tomb Raider (RT), 4K | dead even | dead even | dead even | |
| Forza, 1080p | nominal gain over 4800 | 197 | not spoken | |
| Forza, 1440p / 4K | same | 178 / 136 | same | |

## Prices spoken (US, February 2024)

| Item | Price (US$) |
|---|---|
| DDR5-7200 kits | up to 300-400 |
| Kingston Fury DDR5-5200 (one listing) | 230, "a complete ripoff" |
| Slower 32GB kits (around 5200) | about 100 |
| Team Group Vulcan 32GB (cheapest on Newegg at filming) | the captions cut the price ("$5687 199") |
| T-Force Delta RGB DDR5-5600 32GB | about 2 more than the Vulcan |

## Creator's conclusions

- At 1440p or higher you are "very unlikely" to notice any difference between DDR5-7200 and JEDEC 4800.
- Fast RAM shows up only at 1080p with a very fast GPU in high-frame-rate games, a poor-value pairing.
- Spend the saving on a better CPU tier (e.g. Core i5-13400F to 13600K) instead.
- Capacity matters more than speed for heavy editing workloads.

## Relevance to the build

- Intel-only, so it says nothing direct about the Ryzen 5 7600's sensitivity (video 145 covers that).
- Confirms the resolution pattern: Shadow of the Tomb Raider lost 7% at 1080p and 5% at 1440p from 7200 to 4800, and nothing at 4K or once RT made it GPU-bound.
