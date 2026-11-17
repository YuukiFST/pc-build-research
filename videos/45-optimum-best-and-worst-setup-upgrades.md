# 45 · optimum: the best (and worst) setup upgrades for low latency

- **Channel:** optimum
- **Title:** The best (and worst) setup upgrades.
- **URL:** https://www.youtube.com/watch?v=io_3mGrvmak
- **Date:** 2026-06-04
- **Transcript:** `sources/transcripts/20260604_the-best-and-worst-setup-upgrades_io_3mGrvmak/` (the video declares no language; fetched with `--lang en`)

## Context

- An opinion ranking of setup parts by how much they improve responsiveness (end-to-end latency and smoothness), from a competitive-gaming point of view.
- No benchmark tables are spoken; the charts (CS2 CPU/GPU scaling, GPU usage, PC latency) are on screen only, so this note records the ranking, the spoken claims and the few spoken numbers.
- The creator sells his own mouse and has a custom Wooting case and keycap set; he discloses both.

## Ranking (most to least important for responsiveness)

| Rank | Part | Creator's reasoning |
|---|---|---|
| 1 | **GPU** | "Easily the biggest needle mover" for a low-latency setup. Even in esports at the lowest settings, latency keeps falling all the way up to an RTX 5090. |
| 2 | **Monitor** (refresh rate) | Before any input device, you need to see the game at its lowest latency; refresh rate is "by far" the most important spec. |
| 3 | **Keyboard** (analog over mechanical) | The biggest input upgrade: analog switches actuate and reset almost instantly, while mechanical ones actuate about halfway down the travel. |
| 4 | **Mouse** | Matters, but GPU, monitor and keyboard cut more end-to-end latency first. |
| 5 | **CPU** | Sets the frame-rate ceiling (the "exit of a funnel"); matters more the faster the GPU paired with it. |
| 6 | Mousepad | "The most it-depends" item; no single best pad. |
| 7 | Headphones | No responsiveness gain he could find. |
| Back of the list | RAM | "Definitely not worth prioritizing given the ridiculous prices"; past speed tests showed tiny differences. |

## Spoken claims and numbers

### GPU

| Claim | Detail |
|---|---|
| Frame rate above refresh rate still helps | On a 240 Hz monitor, a GPU rendering 360 or 500 FPS shows a more recent frame, so enemies appear sooner and inputs feel closer to real time. |
| Latency keeps improving when CPU-bound | When the CPU caps the frame rate, a faster GPU still renders each frame faster, so PC latency keeps dropping. "Upgrading your GPU, no matter what, always results in a lower latency experience." |

### Monitor

| Refresh rate | Creator's verdict |
|---|---|
| Below 240 Hz | "You really are missing out" on high-refresh benefits |
| 360 Hz | Point of diminishing returns, after testing many monitors |
| About 500 Hz | Individual frames become impossible to tell apart |
| 540-600 Hz | Visible improvement still; the best monitor is "probably 540 Hz OLED" |
| 720 Hz | Tested; "looks mental" |

- The single-frame latency difference between 360 Hz and 540 Hz is under 1 ms, and he agrees it cannot be felt.
- He argues for smoothness instead: 540 vs 360 Hz packs 50% more frames into each second, which you "absolutely" see and feel.

### Keyboard

| Item | Detail |
|---|---|
| Wooting (60) | Top pick for calibration, build quality and features (creator has a sponsored custom case and keycaps) |
| HuntsmanGeek Fun 60 | US$28 (June 2026); "worlds better than any mechanical gaming keyboard"; no glitches in his use |
| Other analog boards | Razer or any "well-tested" analog board gives the same night-and-day jump over mechanical |

### Mouse

- General end game: the lightest mouse you can grip comfortably; he has used mice as light as 14 g and sees no cutoff where lower weight stops helping.
- Heavier mice filter small movements, which can help shaky aim until it improves.

### CPU bottleneck (CS2 chart, values on screen only)

| CPU | What the creator says about GPU scaling |
|---|---|
| Ryzen 5 3600 | No FPS gain at all from an RTX 3060 to an RTX 5090 |
| Ryzen 7 5800X3D | Scales up to about an RTX 4070, then bottlenecked |
| Ryzen 5 7500X3D | Scales further |
| Ryzen 7 9850X3D | Scales further still; with an RTX 5070 it beats the 5800X3D and 7500X3D paired with an RTX 5090 (in FPS) |

- Bottleneck check: in a game with no frame cap, GPU usage below about 90% (read in a tool like Nvidia FrameView) means the CPU is the limit.
- A one- or two-generation CPU upgrade alone does not give a big gain; it matters more as the GPU gets faster.

### Mousepad and headphones

- Mousepads he uses: Razer Atlas Pro (testing), Wallhack SkyPAD 4 (his staple); for tracking games, a glass pad with an arm sleeve.
- Headphones: the HyperX Cloud, which he calls one of the worst headsets he tried, is among the most used by pro players.

### RAM

- On AM5: "grab a 32 gig 6000 MHz kit and call it a day."

## Creator's conclusions

- Spend time and money in this order: GPU, monitor refresh rate, analog keyboard, mouse, CPU; mousepad, headphones and RAM last.
- The common mistake is many mice or mousepads on a weak GPU such as an RTX 3060.

## Relevance to the build

- **GPU first:** supports putting most of the budget in the GPU, as the per-resolution builds already do. For latency, a faster GPU helps even when the CPU caps the frame rate (spoken claim; the latency chart values are not in the audio).
- **CPU for high refresh:** in CS2 the CPU sets the frame-rate ceiling, and an X3D with a mid GPU can beat an older X3D with a top GPU in FPS. This supports the X3D option in the "1440p high refresh" build for competitive players.
- **Monitor is a new gap:** the build has no monitor pick yet. He puts 240 Hz as the floor and 360 Hz as the point of diminishing returns for competitive play. No video in this repo tests monitors yet.
- **RAM:** confirms 32GB DDR5-6000 for AM5 and says not to spend more on memory speed.
- **Peripherals** (keyboard, mouse, pad, headphones) are outside this repo's scope, recorded here because the ranking places them relative to PC parts.
