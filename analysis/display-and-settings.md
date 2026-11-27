# Latency, frame pacing, VRR and monitor

How to run a build (limiters, VRR, V-Sync), how to read 1% lows across notes, and the monitor candidates.
No build part is picked here: the builds are PC only.
The step-by-step version for a user is [`guides/frame-limiter-and-latency.md`](../guides/frame-limiter-and-latency.md).

## Decision

- **Reading the notes:** compare 1% lows only inside one reviewer's chart, never across channels or tools (videos 254, 259).
- **Settings for a Radeon and FreeSync build:** FreeSync on, one limiter, FPS capped a few frames under the maximum refresh (videos 254, 255, 256) and kept well above the VRR floor, since LFC can double the refresh near it (videos 244, 251); in competitive games, cap a few FPS under what the GPU sustains when it runs at full load, or use the game's own latency mode, and leave a CPU-bound game uncapped (videos 245, 250, 325, 332; the disagreement is under Latency); HAGS left on (video 261).
- **Monitor:** not picked. Needs FreeSync with LFC and 144 Hz or more (videos 243, 255); 240 Hz is the esports floor (video 45). Of the candidates only the Gigabyte MO27Q28G has a measured VRR range, 48-280 Hz with LFC (video 302), and every OLED still carries VRR flicker (video 305); the LCD candidates avoid it at a lower refresh rate.

## Latency and competitive play

Video 45 (optimum, June 2026) ranks parts by how much they improve responsiveness: GPU, monitor refresh rate, analog keyboard, mouse, CPU; mousepad, headphones and RAM last.
It speaks the ranking and claims; the latency and FPS charts are on screen only.

- **GPU first:** a faster GPU lowers latency even at low settings and even when the CPU caps the frame rate, because each frame renders faster and the displayed frame is more recent (video 45). This supports spending most of the budget on the GPU.
- **CPU sets the frame-rate ceiling** in CPU-bound esports: in CS2 a Ryzen 5 3600 gains nothing from an RTX 3060 to an RTX 5090, and a 9850X3D with an RTX 5070 beats a 5800X3D or 7500X3D with an RTX 5090 in FPS (video 45). For competitive high-refresh play, the X3D option matters more.
- Bottleneck check: GPU usage below about 90% in a game with no frame cap means the CPU is the limit (video 45).
- **Monitor:** below 240 Hz "you really are missing out"; 360 Hz is the point of diminishing returns; 540 Hz still looks smoother (50% more frames than 360 Hz), though the single-frame latency gain is under 1 ms (video 45). The build has no monitor pick yet.
- **RAM:** "grab a 32 gig 6000 MHz kit and call it a day" on AM5, while ranking RAM last among the upgrades (video 45). The builds use DDR5-5200 CL40 on price ([memory.md](memory.md)).
- Frame generation adds latency: never use it in competitive games (video 49). On RX 9000, Redstone frame generation adds about 4-6 ms end to end (Marvel Rivals 15.7 to 20.1 ms; Cyberpunk 5% highs 48.7 to 60.4 ms at a 60 FPS cap), the same as FSR 3.1 (video 330).
- **Latency modes help only a GPU-bound game:** on an RTX 3080, Reflex cut Fortnite with ray tracing from 103.7 to 52.7 ms but gave nothing with ray tracing off (20.3 against 20.5 ms) (video 320); at esports settings at 400-1,000 FPS, Fortnite 14 ms and Valorant 13 ms did not move (video 321); Reflex saved about 9 ms on an RTX 2060 and 4 ms on an RTX 3070 (video 332); Anti-Lag+ and Reflex cut 11-50% by game when GPU-bound and nothing when CPU-bound (video 326).
- **Anti-Lag on a Radeon:** the 2023 driver-injected Anti-Lag+ was inconsistent (it matched an in-game cap in Fortnite, fell short in Overwatch 2 and Apex), triggered Counter-Strike 2 anti-cheat bans and was disabled by AMD (video 325). Its successor, Anti-Lag 2, is integrated per game; one test gave 15.7 to 14.9 ms in Marvel Rivals, within error (video 330). No note measures it end to end on RDNA 4 (open item).
- **Sources disagree on capping in competitive games:** "do not cap in competitive shooters" (video 250, 2019, citing Battle(non)sense without numbers; video 245 measured pacing, not latency) against measured end-to-end tests: on a GPU-bound RX 7600 an in-game cap a few FPS under the maximum cut latency by a third (Apex, 32.41 ms at 140 FPS) to a half (Overwatch 2, 50.75 ms at 131 FPS) (video 325, LDAT), and in Apex on an RTX 2060 a 120 FPS cap was about 9 ms below uncapped at about 150 FPS (video 332). The rule follows the measured tests: cap under the GPU limit, or use the game's latency mode, when the GPU is at full load; leave a CPU-bound game uncapped, since the cap then costs FPS for nothing (videos 320, 321).
- **Upscaling does not help competitive latency:** DLSS and FSR 1 differ by 1-3 ms at equal frame rates, and under a CPU limit upscaling gains little and can fall below native (video 324, 2021).
- **Refresh rate:** a higher refresh lowers latency and its spread at the same FPS; 144 FPS at 144 Hz beat 360 FPS at 60 Hz, with smaller gains past 240 Hz; 60 FPS at 60 Hz in Fortnite measured 28.9 ms average, 11.5-44.7 ms (video 333, Nvidia-sponsored, LDAT, 200 samples).

## Frame pacing, VRR and FPS limiters

Notes 241 to 260 (Hardware Accent, March-November 2026, plus optimum's 2019 video 250) and Ancient Gameplays' HAGS test (video 261) change no part pick; they set how to run the build and how to read 1% lows.
Most of the creator's own measurements are on screen only; the spoken numbers are below. Several tests used an RX 7900 XTX and a 7800X3D (videos 256, 260), so they apply to Radeon.

**Reading 1% lows in this repo:**
- Averages agree across tools; 1% lows do not. The Steam overlay measures at the CPU side, FrameView at the GPU side, RTSS at whatever point is set; CapFrameX takes its graph from RTSS and its numbers from PresentMon (video 254).
  Gaps between tools: 6 FPS in a stable game, about 55 FPS in Cyberpunk 2077, "almost double" in Dead Space (video 259).
- So compare 1% lows only inside one reviewer's chart, never across channels, tools or operating systems (videos 254, 259). The 1% lows quoted from different videos in this file are context, not a ranking.
- Low 1% lows at the same average can come from frames that arrive too early (1% highs), not from slow hardware: CS2 uncapped averaged over 1000 FPS with a 1% low under 500, and an 800 cap raised the 1% low (video 241).
  Uncapped and capped 1% lows are not comparable: Cyberpunk uncapped ran 250-300 FPS with 30-40 FPS 1% lows (video 260).
- Read gaps in milliseconds: 217.4 to 160 FPS is 1.6 ms, 86 to 66.5 FPS is 3.4 ms (video 250); see also video 240.
- RTSS's default frame-start point makes its own cap look perfect; set the calculation point to frame presentation for honest 1% lows (video 258). A flat frame-time graph can still hide VRR refresh swings: check the monitor's live refresh readout (video 245).
  RTSS and Afterburner never show the display-change point: in GTA IV at a 60 FPS Front Edge Sync cap the present-side graph was flat while PresentMon's display-side frame times spiked and the game felt "like 40 FPS" (video 242). FrameView's 1% low tracks the display side and VRR stability (video 247).
- Background load lowers 1% lows: OBS and Chrome or YouTube tabs are the worst, then HWiNFO and many Afterburner sensors (videos 252, 258, 260). Run-to-run variance was about 10 FPS (video 258).
- VRAM overlays disagree (about 9GB in Afterburner vs over 17GB in Windows/Steam at 4K) and do not show what a game needs; only an 8GB vs 16GB version of one card answers that (videos 257, 258), as video 231 does.

**Settings for a Radeon + FreeSync build:**

| Setting | Evidence | Source |
|---|---|---|
| FreeSync on, FPS capped a few frames under the maximum refresh (116 on 120 Hz, about 114 on 144 Hz) | VRR alone measured 20 ms end-to-end; an uncapped 120 on a 144 Hz screen went above 120 Hz | videos 255, 256 |
| Cap offset under the maximum refresh | At least 4 FPS (140 on 144 Hz, 232-236 on 240 Hz) (videos 327, 328), at least 2 frames (video 329), 1-2 FPS (video 332); none measures the offset itself, so the larger offset is the safe one (inference) | videos 327, 328, 329, 332 |
| One limiter only | Stacking RTSS Async and V-Sync gives perfect numbers and "crazy latency" | video 254 |
| Single-player: RTSS | Async with passive waiting off gave the most even 120 FPS (video 260); Front Edge Sync held ±1 Hz at a 58 cap where Async jumped (video 258) and where Async swung 68-119 Hz with frame generation (video 251), at about +4 ms (Battle Nonsense, quoted in video 258) | videos 251, 258, 260, 241 |
| Measured pacing vs latency, Cyberpunk 2077 | 100 FPS cap, FrameView: in-game and Async 1% low 90-94 at 20 ms PC latency, Front Edge Sync about 96 and Framepacer about 97 at 24 ms, FRTC "perfection" at 44 ms (video 248). 120 FPS cap, PresentMon: Async 1% low 112-113, Front Edge Sync one FPS under 120, Special K Normal 117-118 in FrameView at about 36 to 40 ms total, Framepacer 119 (video 247). Click to photon at 120: Front Edge Sync about 3 ms over in-game, Async and Chill (video 246) | videos 246, 247, 248 |
| Latency: RTSS Async 25 ms vs VRR alone 20 ms; Front Edge Sync and Special K Normal add more; Special K low-latency mode is near Async | OSRTT end-to-end tester, RX 7900 XTX | video 256 |
| RTSS Reflex mode | Does not run on a Radeon and falls back to Async (videos 241, 247). Video 256 called it "one of the fastest" on the same RX 7900 XTX, so its number is Async's (inference) | videos 241, 247 |
| In-game limiter | Best latency, worst pacing: ±10 Hz swings at a 120 cap on 144 Hz (video 253); uneven 1% lows (video 260); in CS2 at 120 on 144 Hz it touched over 140 Hz (video 246). Game-dependent: Cyberpunk's own limiter, after an update, matches RTSS Async (videos 247, 248). Competitive play: the lowest click to photon, 17.12 ms in CS2 at 138 FPS (video 246) | videos 246, 247, 248, 253, 260 |
| Driver and external limiters against in-game (Nvidia, 2017-2020) | In-game cap at 142 FPS on 144 Hz: 35.4 ms in Overwatch, 36.11 ms in CS:GO; RTSS in between; Nvidia Inspector's limiter nearly 20 ms more, about V-Sync (video 329). Nvidia's driver limiter matched RTSS, the in-engine one stayed lowest (video 334). Applies to Radeon by analogy only (inference) | videos 329, 334 |
| AMD FRTC | Held 1-2 Hz but latency "as heavy as V-Sync" (video 253); within 1 Hz at 44 ms PC latency vs 20 ms for the in-game limiter at 100 FPS (video 248); global setting only; a fallback for broken VRR (videos 244, 247) | videos 244, 247, 248, 253 |
| Radeon Chill | Same latency with V-Sync on or off (video 256); with both values equal it paces like RTSS Async, matches the in-game limiter's click to photon, and is driver-level, so safe in online games (videos 246, 247, 251) | videos 246, 247, 251, 256 |
| V-Sync | Almost free below the maximum refresh, about 3x the latency at it (video 256); 180 ms at 30 Hz (video 253). On a fixed 60 Hz screen V-Sync is "twice as smooth" as no sync, a locked 60 needs about 75 FPS of headroom, and 50 FPS is "a disaster" (video 243) | videos 243, 253, 256 |
| Competitive games | No cap below the GPU limit; cap only in single-player (videos 245, 250); a faster GPU lowers latency (video 45) | videos 45, 245, 250 |
| Framepacer (paid, early access on Steam) | Ties RTSS Front Edge Sync in 1% low and latency at 100 FPS on a Radeon (video 248) and in click to photon (video 246); held VRR refresh within about 1 FPS (video 249). Not whitelisted by anti-cheat, Steam only, no manual game choice (video 248). The free Front Edge Sync does the same job (inference) | videos 246, 248, 249 |
| Special K | Normal limiter matched or beat Front Edge Sync at about +4 ms total (video 247); one 25 ms click-to-photon result the creator doubts (video 246), against near-Async latency in video 256. Not with RTSS running; single-player only | videos 246, 247, 256 |
| HAGS (Windows hardware-accelerated GPU scheduling) | Keep it on: 11-game average within 3% on an RX 9070 XT and RX 7900 XTX, with PUBG +28% (1440p) and +37% (4K) 1% lows on the 9070 XT; off helped only Resident Evil Requiem's 1% lows and Control Resonant at 4K on the 7900 XTX | video 261 |
| Without VRR | Cap at an integer fraction of refresh: 120/60/40/30 on 120 Hz, 72 or 36 on 144 Hz | video 249 |
| 30 or 40 FPS games | RTSS Front Edge Sync, VRR on, highest refresh mode, controller; 40 FPS is "night and day" over 30 | video 257 |

- Stutter checklist: watch the GPU hotspot, not the edge (60°C edge can be 100°C hotspot, and a repaste fixed a 100°C hotspot), confirm the GPU runs at x16, plug the mouse and keyboard into USB 2.0, and expect VRR stutter with two monitors connected (videos 252, 257). In a 40°C room the hotspot check matters more (inference).
- Fixed refresh without VRR: latency per click at 60 FPS spread from 1 to 33 ms; VRR made it consistent (video 256).
- **LFC inside the VRR range:** on a 48-120 Hz screen, 50 FPS showed 100 Hz, 52 FPS 104 Hz and 55 FPS 110 Hz, 54 FPS swung, and 60 FPS held 60 Hz; below the floor, 45 FPS gave 90 Hz, 30 gave 60 or 90 Hz, and 10-20 gave 80 Hz (videos 244, 251). LFC cannot be turned off on PC. Fixes in order: a stable limiter, a lower maximum refresh (75 or 100 Hz for a 60 FPS target), then VRR off, which costs least on 300 Hz+ monitors (videos 244, 251).
  For the builds: keep the FPS target at about 60 or more on a 48 Hz floor (inference from these readings).
- A cap well under maximum is no guarantee: at 100 FPS on 120 Hz, GTA IV touched 119 Hz and VRR dropped out (video 242).

**Monitor (still not picked):** FreeSync with LFC, so 30 FPS shows as 60 or 90 Hz (videos 243, 255, 257); 144 Hz or more so a 120 FPS cap sits inside the range (video 255); check reviews for VRR flicker, common even on high-end monitors (video 243) and worst on OLED and VA (video 251). The creator found VRR steadiest on cheap narrow-range screens and worst on 300-500 Hz ones (videos 247, 251), and a TV's 240 Hz mode had more click-to-photon latency than its 144 Hz mode at the same FPS (video 246). FreeSync Premium includes LFC (general knowledge). Video 45 still sets 240 Hz as the esports floor.

**Monitor candidates (video 262, Monitors Unboxed buying guide, 2026-10-04; specs and US prices spoken, no measurements):**
- G-Sync Pulsar (360 Hz IPS, clearest motion) is out: it needs an Nvidia GPU and every build here uses a Radeon (video 262).
- Budget QD-OLED: check the panel; the 240 Hz 400-nit panel is worth about 25% less than a 1,000-nit one (video 262). At KaBuM! on 2026-11-27 the limited Gigabyte GO27Q24 was R$ 3,999.99 PIX and the full-brightness 280 Hz MO27Q2A R$ 4,499.99, an 11% gap, so the MO27Q2A is the better buy by that rule (video 262 prices note).
- Mid-range: Gigabyte MO27Q28GR/MO27Q28G 280 Hz tandem W-OLED, about US$450, with a dark gray banding lottery (video 262); the matte MO27Q28G-SA was R$ 4,999.99 PIX at KaBuM!.
- Cheaper: AOC Q27G40XMN (180 Hz VA, 1,152-zone mini LED, US$200, not found at KaBuM!) and Gigabyte M27Q2 QD (210 Hz IPS, about US$160, R$ 1,999.99 PIX at KaBuM!); LCD also avoids OLED burn-in for static apps (video 262).
- **Measured in Monitors Unboxed's reviews:**
  - Gigabyte MO27Q28G (video 302, September 2025): VRR from 48 to 280 Hz with LFC at anti-flicker Off; Medium raises the minimum to 80 Hz and keeps LFC; High raises it to 160 Hz and drops LFC. Gamma follows the refresh rate on W-OLED, so VRR flicker exists, and the modes reduce it without removing it. SDR 368 nits; HDR 377 nits full screen, over 600 at a 10% window and 1,484 at 2%; input lag under 1 ms; 43 W on full white; 3-year burn-in warranty; firmware F05 is "essential"; US$550 at launch.
  - Gigabyte MO27Q2A: not in the roundup itself (video 301). Its 280 Hz full-brightness panel, tested in the Dell AW2725D and the MSI 271QPX28, gives about 250 nits full-screen SDR and over 1,000 nits at a 2% HDR window, against 190-200 and under 450 nits for the 240 Hz limited panel. All 11 models support adaptive sync, "both G-Sync and FreeSync", with range, LFC and flicker unmeasured, and all six brands give a 3-year burn-in warranty.
  - Gigabyte M27Q2 QD (video 303): 200 Hz by default and 210 Hz through an OSD overclock, over DisplayPort only (HDMI 2.0 stops at 144 Hz). One overdrive setting holds about 6 ms from 210 to 120 Hz and 8 ms at 60 Hz without overshoot, so it works across the VRR range; input lag 0.5 ms; 357 nits; no local dimming, "You should not purchase this display for HDR". Expected at about US$260, where the creator would buy the AOC instead.
  - AOC Q27G40XMN (video 304): VRR flicker "improved relative to the previous model, but can still occur during high frame rate fluctuations". 180 Hz at 8-bit over DisplayPort, 144 Hz over HDMI; HDR 1,387 nits full screen; native contrast 4,572:1; best overdrive 7.32 ms; input lag about 1 ms in SDR and nearly 10 ms in HDR. The firmware cannot be updated and early units had bugs; the stand has no height adjustment. US$300 in 2025.
- **OLED VRR flicker is unsolved in November 2026 (video 305):** "If you buy any OLED VRR flicker is a risk", on QD-OLED and W-OLED alike, tandem panels included. Anti-flicker modes raise the usual 48 Hz minimum to about 80-100 Hz and keep LFC, and flicker can return when a game hovers near the new minimum.
- **OLED burn-in and heat:** an MSI 321URX QD-OLED used for static productivity work, about 8,000 hours over 30 months at 200 nits, lost 5% of its brightness (243 to 231 nits) and shows mild burn-in on a white screen; for gaming or mixed use the creator "wouldn't worry about burn-in" (video 306). Monitors put the scaler and the power supply behind the panel, and more brightness means more temperature, which "may make the pixels degrade faster" (video 305, an explanation without a measurement). Neither states its room temperature, so faster wear in a 40°C room is inference.
- Still unmeasured: VRR range and LFC of the MO27Q2A, M27Q2 QD and Q27G40XMN, how strong the flicker is on each, and any OLED at 40°C.
