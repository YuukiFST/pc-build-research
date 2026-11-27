# 309 · Are SSD coolers useless? No heatsink vs motherboard heatsink vs Thermalright HR-10 Pro

- **Channel:** JayzTwoCents
- **Title:** Are SSD Coolers useless?
- **URL:** https://www.youtube.com/watch?v=WPii2w-Q89o
- **Date:** 2025-08-10
- **Duration:** 22 min
- **Series:** "Useless or Genius"
- **Transcript:** `sources/transcripts/20250810_are-ssd-coolers-useless_WPii2w-Q89o/`
- **Caption note:** auto-generated English captions.
  The temperature and speed curves are on charts; only the points the creator reads aloud are recorded.
  The tested SSD's brand and model are never spoken, and neither is the room temperature.
  The passive HR-10's price reads "$1159" in the captions; the creator later rounds it to "11", so the cents are cut.
- **Disclosure:** sponsor segment for World of Warships.
  The creator says he bought the cooler himself on Amazon.

## Coolers and prices

| Cooler | Type | Price (US$, Amazon, 2025-08) |
|---|---|---|
| Thermalright HR-10 2280 Pro Black (tested) | 2 heat pipes, fan (6,000 RPM, run at 100%), Cerakote-type black finish | 25.90 |
| Thermalright HR-10 2280 Pro Silver | Same as Pro, bare metal | 16.90 (US$ 9 less) |
| Thermalright HR-10 2280 (non-Pro) | 2 heat pipes, passive, no fan | about 11 (the auto-captions cut the cents) |

- The fan sits recessed in the centre, so less than 50% of the heatsink gets direct airflow (creator's estimate).
- The creator calls the fan the quietest he has heard, unlike whiny motherboard VRM fans.
- Install difficulty "2 out of 10"; elongated mounting holes let the cooler slide to sandwich the drive.
- A double-sided drive adds about 3 mm of height, which can block some slots.
- Suggested fan direction: blowing from the CPU side down toward the GPU, so it does not draw in GPU exhaust.

## Test setup

| Item | Value |
|---|---|
| Drive | 1 TB, single-sided (NAND and controller on one side); brand and model not spoken |
| Platform | Intel test bench, MSI motherboard, lower M.2 slot in front of the graphics card |
| Airflow | None; fans kept off during the test |
| Load | IOMeter, 32 workers, 100% random write, 1 MB blocks, 15 minutes |
| Configurations | 1) bare drive, no heatsink; 2) MSI unified M.2 cover (a spreader over three slots, one drive installed); 3) Thermalright HR-10 Pro with the fan at 100% |
| Throttle point | "79°" is "technically where the slowdown speed would be" (creator, as far as he knows) |
| Ambient | not stated |

The creator says this is a stress test to generate heat, not a real-world workload.

## Results (controller temperature and write speed)

| Configuration | Start temp | Peak temp | Write speed |
|---|---|---|---|
| No heatsink | just above 50°C | climbs to 90°C, then mid-90s up to 95°C | starts just under 3,300 MB/s, ramps to about 4,500 MB/s, throttles at 85°C down to about 1,200 MB/s and never recovers, not even when the test restarts |
| Motherboard cover (spreader) | about 47°C | spikes at about 80, 85 and 86°C, one per test restart | over 7,000 MB/s while the cache lasts, then about 1,400 MB/s; repeats at each restart |
| Thermalright HR-10 Pro, fan 100% | 29°C | just under 40°C, then about 43, 44 and 44°C; nearly flat | about 7,000 MB/s on cache, same as the motherboard cover; about 1,400 MB/s after the cache |

- NAND temperature follows the same curves with fewer data points.
- The cooler kept the same speeds as the motherboard cover, at a much lower temperature; the creator calls 86°C "too warm for comfort".
- Test drive controller idle at the end: 32°C.

## Real-system readings (the creator's own PC)

| Reading | Value |
|---|---|
| Crucial system drive, idle, under the board's passive heatsink | about 44°C |
| Same drive while loading programs | up to 58°C |
| Heatsink removed, drive idle | 48-49°C, then 51-52°C, then about 54°C and climbing |
| Heatsink put back, no case airflow, GPU fans stopped | fell from 52°C to 43°C within seconds |
| Crucial 2 TB drive SLC cache | 750 GB |

- The creator says Crucial drives have unusually large caches but write slower than other drives once the cache is full.
- A B650 board the channel bought for a NAS had two uncovered M.2 2280 slots; the creator calls it a terrible value.

## Creator's conclusions

- With no heatsink the drive throttled hard; any heatsink or spreader is necessary, especially on the OS drive, which works constantly in the background.
- The motherboard's passive spreader gave the same speeds as the active cooler; the active cooler only lowered the temperature.
- An active cooler makes sense for an uncovered slot or a scratch drive moving big files; cache size, controller and post-cache speed matter more for performance than active versus passive cooling.
- A slot behind the GPU may pull in warm air and raise idle temperature; moving air, even warm, still beats none.
- US$ 16.90 for the silver version is a fair spend; the US$ 9 extra for black is excessive.

## Relevance to the build

- Answers in part the open item on SSD temperatures: an uncovered PCIe drive under a sustained 15-minute random write passed 90°C and throttled to about 1,200 MB/s, while a plain motherboard spreader kept it at 80-86°C with full speed.
  The drive was unnamed and not the Lexar NM790 of `analysis/storage.md`.
- Inference: the 40°C room is about 18°C above a typical lab; added to the spreader's 86°C peak, a heavy write in that room could reach throttle range, so the system drive should sit in a slot with the board's heatsink.
  Normal gaming reads are far lighter than this stress test, as the creator says.
- Leaves open: the NM790's own temperatures and throttle point, a Gen5 drive, and any test at a stated or high ambient.
