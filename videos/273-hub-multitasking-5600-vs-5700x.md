# 273 · Hardware Unboxed: does multitasking hurt gaming FPS? Ryzen 5 5600 vs Ryzen 7 5700X with YouTube and Discord

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Does Multitasking Hurt Gaming FPS? 5600 vs. 5700X: YouTube + Discord Call
- **URL:** https://www.youtube.com/watch?v=Nd9-OtzzFxs
- **Date:** 2022-07-15 (16 min)
- **Transcript:** `sources/transcripts/20220715_does-multitasking-hurt-gaming-fps-5600-vs-5700x-yo_Nd9-OtzzFxs/`
- **Captions:** auto-generated (`en-orig`, unedited)
- **Sponsor:** ASUS ROG anime peripherals (ROG Strix Flare II Animate keyboard with 8,000 Hz polling; ROG Delta S Animate headset with an ESS 9281 quad DAC); not hardware under test.

## Question

Viewers claimed that HUB's earlier 5600 vs 5700X test (video 276, eight cores 5% faster on average) did not reflect real use, because gamers run YouTube and Discord in the background and those need more cores.
This video measures how much CPU those apps use, then reruns games on six and eight Zen 3 cores with the apps running.

## Test setup

| Item | Value |
|---|---|
| CPUs | Ryzen 5 5600 (6 cores) vs Ryzen 7 5700X (8 cores), Zen 3; clocks not stated |
| Memory | 32GB dual-rank dual-channel DDR4-3200 (timings not stated) |
| Board | MSI X570S Carbon Max WiFi |
| GPU | Radeon RX 6950 XT, SAM enabled |
| Resolutions | 1080p and 1440p |
| Main background load | Discord with a few active servers plus an active voice call (noise reduction, echo cancellation and auto gain control on), and a 1080p60 YouTube video playing in Chrome |
| Extra loads (Siege only) | 4K YouTube plus Discord chat; 4K YouTube plus Discord screen sharing |

## Background-load CPU usage on the Ryzen 5 5600 (system otherwise idle)

| Workload | Average CPU use | Spikes |
|---|---|---|
| Discord open, a few active servers, mostly idle | 1-2% | not stated |
| Discord call with all voice processing on | about 2%, "by and large" 2-3% | occasional brief 3-5% |
| Discord screen sharing (stream) | a single core used heavily, "hovering around 11" (the captions do not say whether this is % of the CPU or of the core) | up to 15 |
| 4K60 YouTube in Chrome | 4% | 7-9% |
| 1080p60 YouTube in Chrome | 2%, often 1% | up to 5% |
| Discord call plus 1080p60 YouTube (the main test load) | 4% | up to 9% |

Idle Chrome tabs (10, 20, 30 or more) add little to no CPU use, only memory.

## Results: the hit from the background load

Only percentages are spoken; FPS are on screen only.

| Game (settings) | Resolution | Ryzen 5 5600 | Ryzen 7 5700X | Notes |
|---|---|---|---|---|
| Assetto Corsa Competizione (medium) | 1080p | 1% lows -10% | 1% lows -5% | 1% lows "basically identical" without the load; average margins much the same |
| Assetto Corsa Competizione (medium) | 1440p | -7% | -4% | |
| CS:GO | 1080p | | | 5700X 5% faster without the load, "repeatedly just a percent faster" with it |
| Halo Infinite (lowered settings, mostly GPU-limited) | 1080p | 1% lows -10% | 1% lows -9% | |
| Halo Infinite | 1440p | no more than -5% | no more than -5% | |
| Forza Horizon 5 | both | no drop | no drop | |
| Far Cry 6 (heavily CPU-limited) | both | 1% lows -3-4% at most | same | CPUs similar with and without the load |
| Watch Dogs: Legion | 1080p | | | 5700X lead: +6% average and +5% 1% lows without the load; +7% average and +9% 1% lows with it (a 4-point gain in 1% lows) |
| Watch Dogs: Legion | 1440p | -2-3% | -2-3% | margin between the CPUs "entirely eliminated" |
| Rainbow Six Extraction (medium) | both | no hit | no hit | frame rates identical or virtually identical |
| Assassin's Creed Valhalla | not stated | 1% lows -8% | 1% lows -6% | |
| Rainbow Six Siege, 1080p YouTube + Discord voice | 1080p | 1% lows -3% | 1% lows -3% | the 5700X lost more average FPS |
| Rainbow Six Siege, 4K YouTube | 1080p | similar | similar | the two CPUs ended closer with the load |
| Rainbow Six Siege, 4K YouTube + Discord screen share | not stated | | | both fell to "basically the same level", although the 5700X was up to 9% faster without the load |

## Frame-time, stutter and latency statements

- ACC: "the 5600 is still enabling a perfectly smooth gaming experience"; backed only by the 1% low percentages above.
- Siege: "the gaming experience was identical using either CPU with or without our background applications running"; backed by the 3% 1% low hit on both.
- No frame-time graph, 0.1% low or input-latency figure is spoken.

## Creator's conclusions

- Discord and YouTube use very little of a modern CPU and do not need dedicated cores.
- In Siege the extra load brought the 5700X down to the 5600's level; the creator assumes "some kind of Zen 3 architectural bottleneck" the extra cores cannot overcome (his assumption, not measured).
- Cheaper parts such as the Ryzen 5 5600 "will serve you well and likely be sufficient for years to come".
- Anno, Factorio and Cities: Skylines are CPU-limited but not CPU-intensive: they peg one or two cores and gain from IPC, not core count; the creator expects results like Far Cry 6 and CS:GO (not tested).
- Streaming from the gaming PC: more cores help, but he recommends GPU encoding (NVENC appears the best option) or a second PC.
- "I can't really think of a realistic scenario where the 5700X will still deliver an acceptable game experience but the 5600 would crumble."

## Relevance to the build

- Answers in part the open item on six against eight cores with background load: on Zen 3 with Discord plus YouTube, the eight-core 5700X loses 1-5 points less than the 5600 in some games (ACC, Halo, Valhalla, Watch Dogs) and nothing more in others; in CS:GO and Siege the eight-core lead shrinks under load.
- **Weakens the eight-core position** for the user's realistic background load: the load costs 4% of a six-core CPU, and no game shows the six-core part falling apart.
- Leaves open: PC latency in ms, 0.1% lows, Zen 4 parts (7600X vs 7700X), and CS2, Valorant, Fortnite and Marvel Rivals; CS:GO and Siege are the only competitive titles here.
- The test is from 2022 on Zen 3, which the user rejects as a floor; the core-count result should carry to Zen 4 single-CCD parts (inference, not measured).
- Heavier background work (streaming with CPU encoding) is not measured; the creator only says more cores help there.
