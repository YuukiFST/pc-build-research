# 156 · Linus Tech Tips: RX 9070 and RX 9070 XT review

- **Channel:** Linus Tech Tips (Linus Sebastian)
- **Title:** AMD, I Could Kiss You - 9070 and 9070 XT Review
- **URL:** https://www.youtube.com/watch?v=ptp5suRDdQQ
- **Date:** 2025-03-05 (19 min)
- **Transcript:** `sources/transcripts/20250305_amd-i-could-kiss-you-9070-and-9070-xt-review_ptp5suRDdQQ/`
- **Captions:** `en` track fetched with `--lang en` after the default run reported no captions; it may be a machine translation, though the text reads cleanly.

## Context and caption notes

- Launch-day review at MSRP. Almost every benchmark result (FPS, 1% lows, power traces, temperatures) is shown **on screen only**; the narration speaks a handful of percentages and power figures, recorded below.
- The video has **no spoken FPS values, no spoken temperatures, no noise and no clock data**.
- Caption oddities: "F124" is F1 24; "Vulcan" is Vulkan; "Kombuster" is most likely MSI Kombustor (inference).
  "PSC Circuit" is garbled: the recommended PSU resource cannot be identified from the captions.
  "optics rendering" in the Blender section is most likely Nvidia OptiX (inference).
  "70XT" is the 9070 XT.
- Test cards: Sapphire Pulse samples of both RX 9070 and RX 9070 XT, provided by AMD (the creator says "our provided Sapphire Pulse samples").
- The test system (CPU, memory, driver) is not stated in the narration.

## Test setup

| Item | Value |
|---|---|
| Cards tested | RX 9070 XT, RX 9070 (both Sapphire Pulse) |
| Comparisons named | RTX 5070, RTX 5070 Ti, RTX 4070 Super, RX 7900 XTX, RX 7900 GRE, RX 7900 XT, RX 6700 XT, RTX 5080 (AI models) |
| Resolutions | 1440p, 4K, 1080p raster; RT at unstated resolution |
| Thermal/power tests | F1 24 power traces; Kombustor load (power and temperatures, on screen only) |
| Ambient temperature | Not stated |

## Specs and prices (US$, MSRP, March 2025)

| Item | Value |
|---|---|
| RX 9070 XT MSRP | 599 |
| RX 9070 MSRP | 550 (XT is 50 more, about 9%) |
| RTX 5070 Ti | XT "comes in $150 below the MSRP" of the 5070 Ti; the creator calls that MSRP "an imaginary price that no gamer has ever paid" |
| RX 7900 XTX | "well received at a thousand US dollars" |
| VRAM | 16 GB GDDR6 on both cards |
| Die | Monolithic, TSMC N4C; 92% as many transistors as the 7900 XTX in about two-thirds of the die area |
| DisplayPort | 2.1a at UHBR 13.5 (RTX 50: UHBR 20); 4K 240 Hz needs Display Stream Compression |
| Rated TBP, 9070 XT | 305 W |
| Market claim quoted | "85% of gamers do buy cards under $700" (AMD's claim, repeated by the creator) |
| Upcoming | RX 9060 cards announced for Q2 2025 |

## Raster and ray-tracing results spoken

| Test | Result |
|---|---|
| 1440p raster, 9070 XT vs RTX 5070 Ti | "Nearly matches" the 5070 Ti |
| 1440p raster, 9070 vs RTX 5070 | "Blow-for-blow" across the suite |
| Alan Wake 2, 1440p raster | 9070 beats RTX 5070 by 17% |
| Black Myth: Wukong, 1440p raster | 5070 Ti beats 9070 XT by about 9%; the only definitive AMD loss in the suite |
| Red Dead Redemption 2 (Vulkan) | Both new cards drop in ranking on poor 1% lows despite solid averages (frame-pacing issue) |
| The Last of Us Part One, 4K 1% lows | 9070 leads RTX 5070 by 23%; the 5070's 12 GB VRAM fills and causes hitches |
| 4K overall | 9000 series falls "a bit short of true 60 FPS, 4K ultra"; did not reach AMD's promised margins over the 7900 GRE |
| RT overall | Both new cards beat the 7900 XTX |
| Alan Wake 2 RT | 9070 keeps up with 5070; 5070 Ti "substantially better" than 9070 XT |
| Black Myth: Wukong RT (path traced) | 9000 cards well ahead of 7000 series, "substantially behind" Nvidia |
| F1 24 RT | AMD "looks great"; RTX 5070 beaten by the RTX 4070 Super |
| RT without Wukong | 9070 family "neck and neck" with Nvidia; creator: AMD now one generation behind in RT, not two |
| 1080p raster | Same story; 5070 Ti wins by a small margin |
| FSR 4 vs DLSS | FSR 4 gives a smaller FPS uplift per quality level than DLSS (The Last of Us Part One, Horizon Zero Dawn); AMD frame gen gives a bigger uplift than Nvidia's |
| AI (computer vision, Stable Diffusion, text generation) | RTX 4070 Super leads the 9070 XT; Nvidia wins text generation with every model |
| Video editing, Blender | Premiere Pro and DaVinci Resolve good, not exceptional; Blender about on par with last-gen AMD flagships, far behind Nvidia |
| Encoding | AMD last in quality, especially H.264 at low bitrate; AV1 better for all but AMD still last |

No FPS values are spoken for any game; every chart number is on screen only.

## Power and thermals

| Test | RX 9070 | RX 9070 XT |
|---|---|---|
| F1 24, average power | Lower than RTX 5070 (value on screen only) | 309 W, above its 305 W rated TBP |
| F1 24, transient spikes | Up to 321 W | Up to 426 W |
| Kombustor, average power | Above rated TBP (value on screen only) | Above rated TBP (value on screen only) |
| Kombustor, temperatures incl. hotspot | "Ample thermal headroom" (values on screen only) | Same |
| F1 24, temperatures | "Much cooler" than RTX 5070 and RX 6700 XT (values on screen only) | Same |

- Thermal paste: the Sapphire Pulse cards use PTM7950, which the creator credits for the temperatures.
- The creator recommends sticking with the manufacturer's recommended PSU capacity, given the spikes and the above-TBP averages; AMD lets some partner cards use a higher power budget.

## Creator's conclusions

- The 9070 XT is "a winner" and "the least crap GPU of 2025": at US$599 it nearly matches the 5070 Ti for US$150 less.
- The 9070 at US$550 matches the RTX 5070 in price and performance, so it matches its poor value; nobody will buy it when the XT is "so much better for just 50 more dollars", and AMD will have to cut its price.
- 16 GB on the 9070 beats the 5070's 12 GB at 4K (The Last of Us Part One 1% lows +23%).
- RT: competitive except Black Myth: Wukong; AMD now one generation behind Nvidia.
- FSR 4 image quality is close to DLSS 4 when upscaling to 4K, but game support is limited; AFMF 2.1 "still sucks".
- Productivity, AI and encoding remain behind Nvidia.
- Power draw exceeds rated TBP with large transient spikes, but Sapphire Pulse thermals are well controlled.
- Possibly the best GPU launch of the year, if stock holds.

## Relevance to the build

- **9070 vs 9070 XT gap:** LTT speaks no 9070-vs-XT percentage; it only calls the XT "so much better" for US$50 (about 9%) more at MSRP.
  That agrees in direction with video 41 (XT +9-12%) and video 82 (XT about 12% faster, buy the XT at a 15% or smaller price gap).
  At Brazilian prices on 2026-11-19 (sheet 02) the gap is 8.6% (R$ 5,799.99 vs R$ 6,299.99), inside video 82's rule, so this video supports the RX 9070 XT pick over the RX 9070.
- **Power and the 40°C room:** the 9070 XT averaged 309 W in F1 24, above its 305 W TBP, with spikes to 426 W; the 9070 spiked to 321 W.
  The 309 W average agrees with video 41's 310 W and video 47's "around 300 W".
  The 426 W transient is new evidence for PSU sizing: follow AMD's recommended PSU capacity, as the creator advises.
  The XT puts more heat into a hot room than the 9070; an undervolt reduces it (videos 82, 150).
- **Temperatures:** LTT reports ample headroom on the Sapphire Pulse, but no temperature value is spoken, so the 40°C-room margin cannot be computed from this video.
  Video 75 measured the Pulse 9070 XT at 62°C average GPU temperature at 21°C ambient, the hottest of its 14 cards on that metric; adding about 19°C for a 40°C room gives roughly 81°C average (inference, assumes a linear offset).
- **VRAM:** the 9070's 16 GB vs the RTX 5070's 12 GB shows up at 4K (The Last of Us Part One 1% lows +23%), matching video 41's Cyberpunk 4K RT finding.
  At 1080p/1440p this matters less (inference), but it backs 16 GB over 12 GB for longevity; the RX 9070 GRE 12GB 1440p pick carries the same 12 GB caveat (inference).
- **RT:** agrees with video 41 that Black Myth: Wukong RT is Nvidia territory and other RT titles are close.
- **Frame pacing:** the Red Dead Redemption 2 Vulkan 1% lows issue is launch-driver data (March 2025); later notes (video 80, 2026) are the better reference for current drivers (inference).
