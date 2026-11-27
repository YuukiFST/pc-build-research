# 280 · Hardware Unboxed: RX 9070 XT vs RTX 5080 in Battlefield 6, Nvidia driver overhead on a Ryzen 5 7600 and 5600

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Radeon RX 9070 XT vs. GeForce RTX 5080: Battlefield 6, Nvidia Overhead
- **URL:** https://www.youtube.com/watch?v=pbdPNxe7O_I
- **Date:** 2025-08-15 (13 min)
- **Transcript:** `sources/transcripts/20250815_radeon-rx-9070-xt-vs-geforce-rtx-5080-battlefield_pbdPNxe7O_I/`
- **Captions:** auto-generated (`en-orig`, unedited); the RX 9070 XT and 9060 XT appear as "970TXT", "970 XT", "960 XT", fixed from context.
- **Sponsor:** be quiet! Pure Power 13 M (550, 650, 750, 850 and 1,000 W; ATX 3.1; 10-year warranty); not tested.
- **Related:** video 72 uses the same simultaneous-test method in the same beta; videos 01 and 83 cover the overhead in other games.

## Test setup

| Item | Value |
|---|---|
| Game | Battlefield 6 open beta, multiplayer |
| Method | two identical systems tested at the same time in the same match, one player following the other |
| GPUs | RX 9070 XT (US$650 MSRP) vs RTX 5080 (US$1,000 MSRP); later RX 9060 XT 16GB vs RTX 5060 Ti 16GB |
| CPUs | Ryzen 5 7600 (main test); Ryzen 7 9800X3D (4K ultra check); Ryzen 5 5600 with PBO on |
| Ryzen 5 5600 memory | the captions say "DDR5 3600 CL16", which an AM4 Ryzen 5 5600 cannot use; DDR4-3600 CL16 is the likely kit (inference) |
| Ryzen 5 7600 and 9800X3D memory | not stated |
| Presets / resolutions | low and ultra; 1080p, 1440p, 4K |
| Maps | Siege of Cairo, Empire State, Liberation Peak |

The RTX 5080 was picked over the RTX 5070 Ti to "stack the deck in Nvidia's favor": it should always beat the 9070 XT, so any loss shows the overhead.

## Results: Ryzen 5 7600

| Resolution / preset (map) | Result | Notes |
|---|---|---|
| 1080p low (Siege of Cairo) | 9070 XT 5-10% faster, "typically around 5%" | ahead "for all measurable metrics"; without the overhead the 9070 XT "should be at least 10% slower" |
| 1080p ultra | 9070 XT about 10% faster; 1% lows very similar | up to 15% faster on the live frame rate; more brief sharp frame-rate drops on the 5080 |
| 1440p low (Empire State) | 9070 XT almost 10% faster; 1% lows just over 10% better | map may be more CPU-demanding |
| 1440p ultra | almost identical; 5080 about 2% faster | 9070 XT maxed out, 5080 not |
| 4K (low, as the sequence implies) | 5080 5% faster | heavily GPU-limited just shy of 130 FPS; both GPUs over 96% use |
| 4K ultra | 5080 about 12% faster | CPU use falls away |

HUB's review had the 5080 16% faster on average; the 9070 XT has gained about 4% at 4K since.

## Results: Ryzen 7 9800X3D, 4K ultra

| Map | RTX 5080 over RX 9070 XT |
|---|---|
| Empire State | 8% |
| Liberation Peak (less demanding) | 16% |

Other outlets reported the 5080 20% faster at 4K ultra; HUB did not see that.

## Results: Ryzen 5 5600 (PBO on)

| GPU pair | Resolution / preset (map) | Result |
|---|---|---|
| 9070 XT vs 5080 | 1080p low (Empire State) | 9070 XT 7% faster |
| 9070 XT vs 5080 | 1080p low (Siege of Cairo) | 9070 XT about 7% faster |
| 9070 XT vs 5080 | 1080p low (Liberation Peak) | up to 9% |
| 9070 XT vs 5080 | ultra (Liberation Peak; resolution not restated) | 9070 XT 9% faster average; 1% lows favoured the 5080 |
| 9060 XT 16GB vs 5060 Ti 16GB | 1080p low | 9060 XT 8% faster, with higher GPU use |
| 9060 XT 16GB vs 5060 Ti 16GB | 1080p ultra | 9060 XT about 10% faster |
| 9060 XT 16GB vs 5060 Ti 16GB | 1440p ultra | 5060 Ti 6% faster; both comfortably over 90% GPU use, well below 100 FPS |

## CPU-usage and frame-time statements

- "CPU usage often isn't reliable or an accurate metric, whereas GPU usage almost always is"; the CPU "can also be the primary limitation despite overall usage at say 60%", from memory bandwidth, SMT not fully used, or "the workload not utilizing all the physical cores".
- Low settings are not always better for CPU testing: Battlefield 6, like many games, loads the CPU more at higher presets; HUB prefers an RTX 5090 at high settings.
- "In terms of frame time performance, both GPUs were excellent with no hitches to speak of, even after extended gameplay."
- No core-count comparison and no input-latency figure.

## Creator's conclusions

- The GeForce overhead in Battlefield 6 is worst-case about 10%, not the 20-30% seen in some other games.
- Near 60 FPS the overhead rarely matters; when tuning settings for high refresh rates, a Radeon gives more FPS on these CPUs.
- Results depend on the map: GeForce leads on Liberation Peak, while the busier city maps (Siege of Cairo, Empire State) run much closer.
- For players mainly of Battlefield 6, the RX 9070 XT and 9060 XT "look very attractive".

## Relevance to the build

- Answers in part the open item "Nvidia CPU overhead on Zen 4 (7500F, 7600)": on a Ryzen 5 7600 in Battlefield 6 multiplayer the overhead costs a GeForce 5-10% at 1080p and 1440p low, and vanishes at 1440p ultra and 4K; the 7500F and AM4 X3D parts stay untested, and only one game is measured.
- A Ryzen 5 5600 shows the same 7-9% margin as the 7600 here, so in this game the overhead does not grow on the slower CPU.
- Bears on `analysis/gpu.md` and `analysis/cpu-or-gpu-bound.md`: Radeon over GeForce on a six-core CPU at high-refresh settings; at 1440p ultra the pair ties.
- Neutral on the eight-core position: no eight-core CPU is compared; the creator's remark that a CPU can limit at 60% use because "the workload [is] not utilizing all the physical cores" argues against reading CPU use as a need for more cores (his statement, no figure).
- US$ MSRPs, August 2025; Brazilian prices are in `data/prices.tsv`.
