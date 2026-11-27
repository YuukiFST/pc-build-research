# 289 · Hardware Unboxed: RX 9070 XT roundup update, 16 cards (PowerColor Reaper, Yeston/Grastar Mercury Nova OC)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** The Best Value 9070 XT Is Back! 16 Card Roundup
- **URL:** https://www.youtube.com/watch?v=zQQUfQw5JA8
- **Date:** 2025-09-11 (17 min)
- **Transcript:** `sources/transcripts/20250911_the-best-value-9070-xt-is-back-16-card-roundup_zQQUfQw5JA8/`
- **Captions:** auto-generated (`en-orig`).
- **Updates video 75** ([75-hub-rx-9070-xt-roundup-14-cards.md](75-hub-rx-9070-xt-roundup-14-cards.md)): it adds the PowerColor Reaper and the Yeston/Grastar Mercury Nova OC, and retests a second Gigabyte Gaming OC sample. The other 14 cards' data is carried over from video 75.

## Test setup

- Same method as video 75: thermals after 1 hour looping the F1 25 benchmark at 4K.
- Case: Antec Flux Pro, standard configuration, 360 mm AIO in the top. CPU: Ryzen 7 9800X3D.
- Ambient room temperature held at **21°C** for the whole test.
- Two passes: stock, and noise-normalized (not power-normalized). The noise target in dBA is not spoken.
- Games: the per-card FPS are on screen only; the creator says both new cards "perform as expected based on the board power rating and average clock frequencies".

## Why the Reaper was missing from video 75

- PowerColor stopped making it during the launch demand to focus on higher-end, higher-margin models; other partners said the same.
- Supply caught up in late 2025, as contacts at Computex had predicted, and PowerColor resumed its base (MSRP) cards.

## New models, prices and build (prices September 2025)

| Card | US$ | A$ | Length x height x width (mm) | Weight (g) | Power input | Outputs | Dual BIOS | Notes |
|---|---|---|---|---|---|---|---|---|
| PowerColor Reaper | **700** (US$100 over MSRP; "as cheap as 9070 XTs get") | **1,130**, the cheapest in Australia | 291 x 111 x **40** | the auto-captions cut the number ("95 g"); lighter than the Hellhound and ASRock Steel Legend | 2x 8-pin | 3 DP + 1 HDMI | No | No lighting of any kind; three fans; aluminium backplate with pass-through; the only two-slot 9070 XT the creator has found; 304 W TBP, the only setting |
| Yeston/Grastar Mercury Nova OC | 900 (the most expensive 9070 XT in the US) | 1,400 (more than the Nitro+, Aorus Elite and Red Devil) | 332 x 140 x 68 | 1,535 | 3x 8-pin | 3 DP + 1 HDMI | Yes (switch) | Plastic "3D bionic skeleton" shroud; ARGB with motherboard cable and on/off switch; aluminium backplate with cut-outs; white PCB; no GPU support stand, only an RGB extension cable; 304 W on the default BIOS |

- The Reaper at A$1,130 is at least 20% cheaper than the cheapest RTX 5070 Ti in Australia.
- Typical US 9070 XT price: US$700-750.
- The four 9070 XT power levels: 304, 317, 330 and 340 W.

## Gigabyte Gaming OC, second retail sample

Gigabyte suspected a faulty card after video 75, took the first sample back and bought a new retail one.

| Metric | First sample (video 75) | Second sample | Change spoken |
|---|---|---|---|
| Average GPU temperature | not spoken here | not spoken | +5% (worse) |
| Peak hotspot | **88°C** | **86°C** | -2% |
| Peak memory | not spoken here | **78°C** | +5% |
| Peak VRM | not spoken here | **60°C** | +2°C, +3% |
| Fan speed | — | — | -5% |
| Average core clock | — | — | -2% |

- At most a 5% variance between samples; the first test "was accurate".
- Verdict: the Gaming OC "runs hotter and louder than much of its competition"; it "works fine" and has no major issues, but the creator would not recommend it given better choices for similar money.

## Stock thermals (F1 25 at 4K, 1 h, 21°C ambient)

| Metric | PowerColor Reaper | Mercury Nova OC | Other cards spoken |
|---|---|---|---|
| Average GPU temperature | **61°C** at a fan speed the auto-captions garble ("1,4,400 RPM") | **65°C**, last of 16, at a very low fan speed | — |
| GPU hotspot | **81°C** | not spoken; "a bit underwhelming" | PowerColor Red Devil slightly cooler than the Nova while clocking 7% higher and drawing more power |
| Memory | **82°C** (Samsung) | **82°C** (Samsung) | Most of the best cards use Samsung memory and sit at 74-75°C; the Sapphire Pulse, also Samsung, hit **90°C** |
| VRM | **87°C** ("safe", but much higher than others) | **66°C** | Asus Prime 73°C; Gigabyte Gaming OC 59°C |
| Peak GPU power | among the more conservative | middle of the pack | ASRock Taichi the highest, then the XFX Mercury |

## Noise-normalized thermals

| Metric | PowerColor Reaper | Mercury Nova OC | Notes |
|---|---|---|---|
| Average GPU temperature | 1°C hotter than the Nova (value not spoken) | mid-pack (value not spoken) | — |
| GPU hotspot | **75°C**, matching the Red Devil at lower power | **72°C**, 4°C above the best card (68°C, computed) | — |
| Memory | **74°C** | **68°C**, among the best | — |
| VRM | **78°C**, still a poor result but "very safe" | **56°C**, among the best | — |

## Creator's conclusions

- After 16 cards: no bad RX 9070 XT models; some are less impressive.
- **PowerColor Reaper: "an easy buy".** Among the cheapest, compact, two slots, "cool and quiet", expected to be very popular.
- Mercury Nova OC: solid, quiet, has the essentials, let down by its price; hard to justify over XFX, Sapphire and PowerColor premium models.
- Gigabyte Gaming OC: confirmed weaker than most, still usable.
- Prices were moving in the weeks before filming; the final US and Australian price chart is on screen only.

## Relevance to the build

- **Answers the open item on the PowerColor Reaper:** it was missing from video 75 and is now measured at 21°C ambient: hotspot 81°C, memory 82°C, VRM 87°C stock.
  Its hotspot sits in the 80-85°C middle of video 75 and above the XFX Swift (79°C, the build's pick); its VRM is the hottest figure in either video, 1°C over the Sapphire Pulse's 86°C.
- **40°C room (inference):** adding about 19°C, the Reaper's VRM would reach about 106°C and its hotspot about 100°C; the "avoid for a hot room" line in [gpu.md](../analysis/gpu.md) holds on the VRM, now with a measured number.
- **The unnamed 90°C memory card in video 75 is the Sapphire Pulse**, which strengthens the case against the Pulse XT already noted in gpu.md.
- **Gigabyte Gaming OC RX 9070 XT:** the hottest hotspot of video 75 is now a number, 88°C, and a second retail sample reads 86°C, so the result is the model, not a bad sample.
  This is the RX 9070 XT; the GRE Gaming OC the builds buy is a different card, measured at a 75°C hotspot in video 288.
- Sample-to-sample variation is up to about 5% on one model, which bounds how much any single-sample ranking in video 75 can be trusted (creator's figure).
- Prices are US$ and A$ from September 2025; Brazilian availability of the Reaper and the Nova is not known (inference).
