# 323 · Ancient Gameplays (2020): DDR4 frequency vs latency, 2666 to 3733 MHz on a Ryzen 5 3600

- **Channel:** Ancient Gameplays (Fabio Pisco)
- **Title:** RAM Frequency vs Latency | 2666 vs 3200 vs 3600 vs 3733 MHz | 1080P, 1440P and 4K Benchmarks
- **URL:** https://www.youtube.com/watch?v=P8jqRzTV1kY
- **Date:** 2020-09-29
- **Duration:** 23 min
- **Transcript:** `sources/transcripts/20200929_ram-frequency-vs-latency-2666-vs-3200-vs-3600-vs-3_P8jqRzTV1kY/`
- **Captions:** the video declares no language; the transcript was fetched with `--lang en` (header shows `en`). "b-die" is captioned "by", "bide" and "b-die"; "ada64" is AIDA64.
- **Sponsor:** GVGMall (Windows 10 key, US$17, US$14 with the creator's 20% code; skipped).
- The charts are on screen only: most FPS values are not spoken, so the tables hold the deltas the creator reads out.

## Test setup

- CPU: Ryzen 5 3600 (named in the conclusion).
- GPU: RX 5700 XT (named in the Need for Speed Heat 4K comment).
- Resolutions: 1080p, 1440p, 4K.
- Memory configurations named in the audio: DDR4-2666 CL16, 3200 CL16, 3600 (timings not spoken), 3733 CL16, and 3733 with tuned main timings and sub-timings.
  The full table of configurations and their absolute latency is on screen only.
  The creator says that, apart from 2666 CL16, their absolute latencies are "all really close to each other".
- Capacity, kit model and the exact tuned timings are not spoken.

## Background the creator gives

| Item | Value |
|---|---|
| Intel non-Z boards (B, H series) | memory limited to 2666 or 2933 MHz |
| Ryzen 1st gen memory controller limit | about 3400 MHz |
| Ryzen 2nd gen memory controller limit | about 3600 MHz |
| Ryzen 3rd gen Infinity Fabric ceiling | about 1900 MHz, reached with 3733 MHz memory (AMD's claimed sweet spot) |
| Above 3800 MHz | Infinity Fabric most likely decouples, less performance |
| Absolute latency formula | CL / frequency x 2 x 1000 = ns |
| Best kits (Samsung B-die) | e.g. 3200 CL14 and 4400 CL19 |

Absolute latency from the creator's formula, computed here (not spoken): 2666 CL16 = 12.0 ns, 3200 CL16 = 10.0 ns, 3733 CL16 = 8.6 ns.

## Results (deltas as spoken)

| Game | 1080p | 1440p | 4K |
|---|---|---|---|
| Assassin's Creed Odyssey | 2666 CL16 to 3200 CL16: +6 FPS avg, +3 FPS 1% low; about flat up to 3733 CL16; the only big step is tuning timings and sub-timings | same trend | within margin of error; lower timings give better 1% lows |
| Control | GPU-bound at about 130 FPS avg; slowest to fastest memory about 3 FPS in 1% lows | same | same |
| Far Cry New Dawn | "pretty good bump" from 2666 CL16 to 3200 CL16; 3733 tuned "a huge difference" even over 3200 CL16 (no figure spoken) | same pattern | not worth it at 60 FPS or below |
| Rainbow Six Siege (2020 benchmark) | over 400 FPS, so 5 FPS is 1.25%, margin of error; biggest gap from tuned sub-timings; main timings do not matter | gain gone (GPU-bound) | about 170 FPS, all the same |
| The Division 2 | 1% lows +23 FPS from 2666 CL16 to 3733 tuned; the average moves less than the 1% lows | GPU-bound; below 130 FPS memory does not matter | same |
| CS:GO (workshop benchmark map; 1% lows ignored, the map's smokes load the GPU) | +36 FPS avg from slowest to fastest configuration; no visible gain from tuned sub-timings | same tendency | about 300 FPS, same tendency |
| PUBG | sensitive to frequency and sub-timings, less to main timings; timings matter only above 3600 MHz | GPU-bound, about 9 FPS avg spread; 1% lows +22 FPS from 2666 CL16 to 3200 CL16 | at most 78 FPS avg, memory does not matter as long as dual channel |
| Need for Speed Heat (Resort circuit, gameplay run) | 1% lows rise as latency falls; tuning timings and sub-timings at the same frequency: +10 FPS avg, +5 FPS 1% low | same | GPU-bound, under 60 FPS avg at medium on the RX 5700 XT; within margin of error |

The resolution of the "+10 avg / +5 1% low" Need for Speed result is not stated; it is spoken after the 1080p and 1440p comment.

## Prices (September 2020, US)

| Item | Price |
|---|---|
| DDR4-4400 CL19 kit (B-die) | about US$100 |
| B-die kit over a common 3200 CL16 kit | about US$50 to 60 more, "almost double the price" |

## Creator's conclusions

- On a 60 or 75 Hz monitor, buy a cheap DDR4-3200 CL16 kit: memory barely matters there.
- For a high refresh rate panel, the highest FPS or better 1% lows, buy the fastest kit you can and tune it; he tuned a 4400 CL19 B-die kit down to 3733 MHz with tight timings and sub-timings on the 3600.
- Any kit can be tuned, B-die only goes further; on a new build the US$50-60 B-die premium may be better spent on the GPU or CPU.
- Price to performance: 3200 CL16.

## Relevance to the build

- **Supports build D's DDR4-3200 CL16 kit** as the value pick, from the creator's own conclusion; the gains from faster or tuned memory show up mainly in the 1% lows of CPU-bound games at high FPS.
- Old data: 2020, Ryzen 3000 and an RX 5700 XT, no X3D CPU. An X3D's large cache makes memory matter less (video 168, 2% from 3200 to 3800 on a 5800X3D), so the gaps here are an upper bound for a 5500X3D (inference).
- The biggest gains here come from manual sub-timing tuning, which is outside what the builds assume.
- Related notes: video 314 (DDR4-3200 CL14 vs 4000 CL15 on Ryzen 5000, at most 1%), video 168 (DDR4 speed on a 5800X3D), video 22 (5800X3D on DDR4).
