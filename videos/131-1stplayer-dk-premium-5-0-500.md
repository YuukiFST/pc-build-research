# 131 · 1STPLAYER DK Premium 5.0 500 W 80 Plus Bronze (TecLab test reposted by 1STPLAYER Brasil)

- **Channel:** 1STPLAYER Brasil (repost of a TecLab test; original TecLab video https://www.youtube.com/watch?v=pEai__s4YOg per the description)
- **Title:** Teste da Fonte FIRST PLAYER DK PREMIUM 5.0 500w 80Plus Bronze - TecLab Team
- **URL:** https://www.youtube.com/watch?v=gnUxivGg1Os
- **Date:** 2021-07-12
- **Duration:** 21:20
- **Format:** edited video (cut from a TecLab live)
- **Test starts at:** 00:02:22, "começou o teste lá 500 Watts" (found in transcript; unboxing before it).
- **Transcript:** `sources/transcripts/20210712_teste-da-fonte-first-player-dk-premium-5-0-500w-80_gnUxivGg1Os/`
- **Caption note:** auto-generated Portuguese. Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript. Several stretches are music only.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 500 W |
| Efficiency rating | 80 Plus Bronze |
| Model | DK Premium 5.0 ("DK 5.0 Premium") |
| Modularity | Non-modular (native cables, inference from the unboxing) |
| Rectifier bridge | No heatsink |
| Accessories | Foam lid, manual in several languages (English, Portuguese, Korean, Chinese, Japanese and others), cable ties, standard screws |
| Weight | Heavy for its class |
| Market | Brand just entering Brazil; several models already in stores (2021) |
| Price, warranty | Not mentioned |
| Sample origin | Sent by the brand (inference from "they sent several models") |

## Test setup

- TecLab load bench, oscilloscope, thermal camera.
- Each step held 10 minutes; TecLab found no difference between 10 and 15 minutes.
- Input 115 V (stated during the overload step).
- Steps: 100% (500 W), 110% (550 W), 120% (about 600 W), then a climb to find shutdown.
- TecLab cut lines: 60 mV on 12 V, 35 mV on minor rails.
- Ambient not spoken.

## Results

| Load | Efficiency | Power factor | 12 V | 12 V ripple | 5 V ripple | 3.3 V ripple | 5VSB ripple | Hot spot |
|---|---|---|---|---|---|---|---|---|
| 500 W (100%) | 83.7% at first, then about 83% (about 1.1 points above Bronze) | 99.9% | worst 12.07 V | 49.7-49.8 mV average | 8.3 mV | 10 mV | 22 mV | 120-124°C; a 131°C reading was taken as the reference |
| 550 W (110%) | about 82% (Bronze level held; the captions also read "81.9") | good | closer to 12 V | 58 mV | — | 11 mV | below cut | 134-135°C |
| about 594-600 W (120%) | 81.3% | — | — | 64 mV | — | — | — | — |
| about 607-648 W | — | — | dropping | jumped from about 70-90 mV to about 400 mV around 620 W | — | — | — | — |
| End | — | — | collapsed | — | — | — | — | Shut off; restarted alive at 550 W |

- Ronaldo's reading: the unit drops voltage as current rises instead of shutting down early; a supervisor (OCP/OPP/OTP) that cuts power before ripple explodes is what TecLab wants. He notes no certifier tests protections.

## Teardown and build quality

- Not opened on camera in this cut. Jackson confirms there is no heatsink on the rectifier bridge.
- Ronaldo's suggestion: a cheap heatsink with thermal interface on the bridge would cut 20-30°C; it might cost 0.1-0.2% efficiency.

## Other topics covered

- Overclocking: each user's choice; a Ryzen with an RX 480/RX 560-class card ("490 / x560" in the captions) can gain performance; more detail promised after the test.
- Units that shut down properly in recent lives: Gigabyte (at 150%), Super Flower, a cheap "Nidus".
- A viewer credits TecLab for improving PSU quality in Brazil.
- Real PCs swing load (520, 430, 300, 200, 400 W); the load bench keeps the worst case constantly.

## Creator's conclusions

- **Approved.** It met its specs with real margin on Bronze efficiency, kept ripple under TecLab's 60 mV cut up to 110% and under ATX to 120%.
- Negatives: high temperature (131-135°C) and no clean shutdown past 120%, where ripple jumped to about 400 mV.
- Request to the brand: add a heatsink on the rectifier bridge and a supervisor to shut down before losing control.
- 1STPLAYER's description thanks TecLab and says it will consider the points raised.

## Relevance to the build

- Inference: 500 W is too small for this build's 250-310 W GPU tier, and fine for a 140-200 W GPU with a Ryzen 5 7600.
- Inference: a 124-135°C hot spot at lab ambient leaves little margin in a 40°C room. The 2021 date also means the current batch may differ.
