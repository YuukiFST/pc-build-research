# 283 · Hardware Unboxed: CXMT-based DDR5-6000 CL36 vs DDR5-5200 CL40 vs DDR5-6000 CL26

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Is This The Solution to Crazy DDR5 Prices?
- **URL:** https://www.youtube.com/watch?v=slWZgehFgQA
- **Date:** 2026-02-17 (12 min)
- **Transcript:** `sources/transcripts/20260217_is-this-the-solution-to-crazy-ddr5-prices_slWZgehFgQA/`
- **Captions:** auto-generated (`en-orig`, unedited).
  The X3D CPU is first said as "Ryzen 7 9700X3D" and later as "9800X3D"; this note reads it as the 9800X3D. "Ryzen 7 X" in the Marvel Rivals passage is the 9700X. "AN5" is AM5. The sponsor card is said as "RX 6970 XT".

## Test setup

- CPUs: Ryzen 7 9800X3D and Ryzen 7 9700X (AM5).
- GPU, board and resolutions: not spoken; "all three tested resolutions" are mentioned, 1080p by name.
- Kits (32GB each):

| Kit | Speed / timings | DRAM ICs | Role |
|---|---|---|---|
| Kingbank KFRW (Australia-only heatsink of the Sawblade series) | DDR5-6000 CL36 | CXMT (China) | tested kit |
| G.Skill (premium, low latency) | DDR5-6000 CL26 | not stated | high reference |
| Kingston (entry level) | DDR5-5200 CL40 | not stated | low reference |
| G.Skill Trident Z Neo (HUB's usual AM5 test kit) | DDR5-6000 CL30 | SK Hynix | price reference only |

## Results

| Game | Ryzen 7 9800X3D | Ryzen 7 9700X |
|---|---|---|
| Rainbow Six Siege (very high frame rates) | Kingbank = G.Skill CL26; Kingston also the same | Kingston drops "a few frames"; memory does not limit the CPU |
| Marvel Rivals | Kingbank = G.Skill; Kingston only lower 1% lows at 1080p | Kingbank = G.Skill at all three resolutions, about 10% faster than Kingston 5200 CL40 |
| Horizon Zero Dawn Remastered | Kingbank drops a few frames; Kingston up to 7% slower | Kingbank within 2% of G.Skill; Kingston 8-10% slower |
| Cyberpunk 2077 | DDR5-5200 and 6000 almost identical; Kingbank = G.Skill | Kingbank = G.Skill; up to 17% faster than Kingston 5200 CL40 |

- The FPS bars are on screen only; the narration speaks the gaps above.

## Memory temperature (onboard module sensors, case airflow only)

| Kit | Test | Peak |
|---|---|---|
| Kingbank DDR5-6000 CL36 | Prime95, 1 hour | 60°C |
| G.Skill (same system) | Prime95, 1 hour | 55°C |
| Kingbank with a cheap dual-fan memory cooler from Amazon | same | 41°C, no audible change |

- JEDEC specifies stable operation up to 95°C.
- The creator has seen high-speed DDR5 become unstable above 70°C, and advises keeping modules at or below 60°C and monitoring them with HWiNFO.

## Market and prices

| Item | Figure |
|---|---|
| DRAM market share | SK Hynix about 34%, Samsung 33%, Micron about 26%, the rest 7% |
| CXMT share of global DRAM | 5% |
| G.Skill Trident Z Neo DDR5-6000 CL30 32GB | US$115 in October 2025, US$490 at the video date: 4.3 times in 3 months |
| Consumer DDR5 price rise | "tripling the price in just a few short months" |
| Early CXMT headline | DRAM at US$138 when the average was US$300-400 |
| Kingbank 32GB, Australia | AU$600 cheapest (out of stock), AU$650 cheapest in stock |
| Other brands, 32GB, Australia | at or above AU$700; saving about AU$50 |

- All the cheaper Australian kits use CXMT memory.
- DDR4 production is also phased out, so DDR4 on AM4 or LGA 1700 is "no longer a viable option" on price.

## Creator's conclusions

- CXMT-based DDR5 is good for gaming: buy it if the price is right.
- X3D CPUs barely depend on memory, so any DDR5 works with them.
- With DDR5 this expensive, a cheap fan over the modules is a reasonable investment.

## Relevance to the build

- Bears on `analysis/memory.md`: it is the first test of DDR5-6000 CL36 against DDR5-5200 CL40, the exact pair the analysis lists as untested.
  On the Zen 5 9700X, 5200 CL40 trails 6000 CL36 by 0-17% (Siege a few frames, Marvel Rivals about 10%, Horizon 8-10%, Cyberpunk up to 17%).
  On the 9800X3D it trails by 0-7%.
- Answers in part the open item "DDR5-5200 CL40 against DDR5-6000 CL36 on a Ryzen 5 7600X with an RX 9070-class GPU": the CPUs are a 9700X and a 9800X3D, the GPU and resolutions are not spoken, and the Corsair kit's manual 6000 is not tried.
- The 60°C module peak in a ~21-22°C room supports the analysis note that DDR5 needs airflow at 40°C ambient; a 40°C room could push it toward the 70°C instability point (inference).
- The DDR4 price remark bears on `analysis/memory.md` ("This may tip the balance to AM4"): HUB says DDR4 rose too.
