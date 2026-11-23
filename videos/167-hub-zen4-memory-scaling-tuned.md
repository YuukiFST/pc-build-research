# 167 · Hardware Unboxed: Zen 4 memory scaling and manual tuning

- **Channel:** Hardware Unboxed
- **Title:** AMD Ryzen 7000 Series [Zen 4] RAM/Memory Scaling feat. Tuned Memory
- **URL:** https://www.youtube.com/watch?v=MOatIQuQo3s
- **Date:** 2023-02-18 (12 min)
- **Transcript:** `sources/transcripts/20230218_amd-ryzen-7000-series-zen-4-ram-memory-scaling-fea_MOatIQuQo3s/`
- **Captions:** auto-generated (`en-orig`)

## Test setup

- Ryzen 7 7700X, RTX 4090, 1080p, Gigabyte X670 Aorus Master (as captioned), BIOS F8. Tuned timings: Buildzoid's "low effort" single-rank Hynix profile for DDR5-6000.

## Results

| Game | Result |
|---|---|
| Watch Dogs: Legion | Tuned 6000 CL30 +2% over the G.Skill CL30 kit (168 FPS); Corsair CL30 160 (-5%); 6000 CL40 149, about 11% behind; 5600 CL28 tuned +12% (dual rank) and +9% (single); tuned 5200 5% behind 6000; 5200 CL30 -7%; **5200 CL40/CL36 up to 10% behind 5200 CL30 and 14% behind tuned** |
| Hitman 3 | Tuned 5200 to 6000 +3%; stock 6000 kits vary 8% |
| Horizon Zero Dawn | 4800 to tuned 6000 +9%; dual rank +3% |
| Shadow of the Tomb Raider (in game, village) | Tuned +5%; CL40 to CL30 +8%; tuned 5600 within 1% of 6000, tuned 6000 +2.5% over tuned 5200 |
| The Riftbreaker | CL40 to tuned CL30 +9%; 5200 CL40 to tuned 5200 CL30 +17%; dual rank about +4% |
| A Plague Tale: Requiem | CL40 to CL30 +6%; tuned +8%; 5600 CL28 tuned +14%; tuned 5200 +2%, 1% lows +7% |
| Spider-Man Remastered | Tuned 5200 129 FPS, 6000 +9%; 5200 to 6000 CL30 +10%; CL40 to CL30 +12%; 5600 tuned up to +20%; 6000 CL30 almost +20% over a CL36 5200 kit (captioned "cl3650 200") |
| The Callisto Protocol | Tuned +2.5%; 5600 tuned up to +8% |
| **8-game average** | **6000 CL30 +12% over 5200 CL36, up to 20%**; tuning 5600 CL28 +10% |

Prices (US$, February 2023): 5600 CL28 32GB 140; entry 5200 CL40 to a good 6000 kit, about 30 more.

## Creator's conclusions

- Timings matter more than frequency for Zen 4 gaming. A tuned 5200 comes within about 2.5-9% of 6000.

## Relevance to the build

- **Frequency alone is not the fix:** 6000 CL40 loses 6-12% to 6000 CL30, so the cheap 6000 CL38 kit recovers little (inference).
- Tuning an existing 5200 kit's secondary timings by hand is free speed on a 7600; keep active airflow in a 40°C room, since the creator warns DDR5 gets hot.
