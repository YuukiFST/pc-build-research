# Latency, frame pacing, VRR and monitor

How to run a build (limiters, VRR, V-Sync), how to read 1% lows across notes, and the monitor candidates.
No build part is picked here: the builds are PC only.

## Decision

- **Reading the notes:** compare 1% lows only inside one reviewer's chart, never across channels or tools (videos 254, 259).
- **Settings for a Radeon and FreeSync build:** FreeSync on, one limiter, FPS capped a few frames under the maximum refresh (videos 254, 255, 256); no cap below the GPU limit in competitive games (videos 245, 250).
- **Monitor:** not picked. Needs FreeSync with LFC and 144 Hz or more (videos 243, 255); 240 Hz is the esports floor (video 45). Of the candidates only the Gigabyte MO27Q28G has a measured VRR range, 48-280 Hz with LFC (video 302), and every OLED still carries VRR flicker (video 305); the LCD candidates avoid it at a lower refresh rate.

## Latency and competitive play

Video 45 (optimum, June 2026) ranks parts by how much they improve responsiveness: GPU, monitor refresh rate, analog keyboard, mouse, CPU; mousepad, headphones and RAM last.
It speaks the ranking and claims; the latency and FPS charts are on screen only.

- **GPU first:** a faster GPU lowers latency even at low settings and even when the CPU caps the frame rate, because each frame renders faster and the displayed frame is more recent (video 45). This supports spending most of the budget on the GPU.
- **CPU sets the frame-rate ceiling** in CPU-bound esports: in CS2 a Ryzen 5 3600 gains nothing from an RTX 3060 to an RTX 5090, and a 9850X3D with an RTX 5070 beats a 5800X3D or 7500X3D with an RTX 5090 in FPS (video 45). For competitive high-refresh play, the X3D option matters more.
- Bottleneck check: GPU usage below about 90% in a game with no frame cap means the CPU is the limit (video 45).
- **Monitor:** below 240 Hz "you really are missing out"; 360 Hz is the point of diminishing returns; 540 Hz still looks smoother (50% more frames than 360 Hz), though the single-frame latency gain is under 1 ms (video 45). The build has no monitor pick yet.
- **RAM:** "grab a 32 gig 6000 MHz kit and call it a day" on AM5, while ranking RAM last among the upgrades (video 45). The builds use DDR5-5200 CL40 on price ([memory.md](memory.md)).
- Frame generation adds latency: never use it in competitive games (video 49).

## Frame pacing, VRR and FPS limiters

Notes 241 to 260 (Hardware Accent, March-November 2026, plus optimum's 2019 video 250) change no part pick; they set how to run the build and how to read 1% lows.
Most of the creator's own measurements are on screen only; the spoken numbers are below. Several tests used an RX 7900 XTX and a 7800X3D (videos 256, 260), so they apply to Radeon.
Videos 242, 244, 246, 247, 248 and 251 still have no transcript (HTTP 429 on 2026-11-27).

**Reading 1% lows in this repo:**
- Averages agree across tools; 1% lows do not. The Steam overlay measures at the CPU side, FrameView at the GPU side, RTSS at whatever point is set; CapFrameX takes its graph from RTSS and its numbers from PresentMon (video 254).
  Gaps between tools: 6 FPS in a stable game, about 55 FPS in Cyberpunk 2077, "almost double" in Dead Space (video 259).
- So compare 1% lows only inside one reviewer's chart, never across channels, tools or operating systems (videos 254, 259). The 1% lows quoted from different videos in this file are context, not a ranking.
- Low 1% lows at the same average can come from frames that arrive too early (1% highs), not from slow hardware: CS2 uncapped averaged over 1000 FPS with a 1% low under 500, and an 800 cap raised the 1% low (video 241).
  Uncapped and capped 1% lows are not comparable: Cyberpunk uncapped ran 250-300 FPS with 30-40 FPS 1% lows (video 260).
- Read gaps in milliseconds: 217.4 to 160 FPS is 1.6 ms, 86 to 66.5 FPS is 3.4 ms (video 250); see also video 240.
- RTSS's default frame-start point makes its own cap look perfect; set the calculation point to frame presentation for honest 1% lows (video 258). A flat frame-time graph can still hide VRR refresh swings: check the monitor's live refresh readout (video 245).
- Background load lowers 1% lows: OBS and Chrome or YouTube tabs are the worst, then HWiNFO and many Afterburner sensors (videos 252, 258, 260). Run-to-run variance was about 10 FPS (video 258).
- VRAM overlays disagree (about 9GB in Afterburner vs over 17GB in Windows/Steam at 4K) and do not show what a game needs; only an 8GB vs 16GB version of one card answers that (videos 257, 258), as video 231 does.

**Settings for a Radeon + FreeSync build:**

| Setting | Evidence | Source |
|---|---|---|
| FreeSync on, FPS capped a few frames under the maximum refresh (116 on 120 Hz, about 114 on 144 Hz) | VRR alone measured 20 ms end-to-end; an uncapped 120 on a 144 Hz screen went above 120 Hz | videos 255, 256 |
| One limiter only | Stacking RTSS Async and V-Sync gives perfect numbers and "crazy latency" | video 254 |
| Single-player: RTSS | Async with passive waiting off gave the most even 120 FPS (video 260); Front Edge Sync held ±1 Hz at a 58 cap where Async jumped (video 258), at about +4 ms (Battle Nonsense, quoted in video 258) | videos 258, 260, 241 |
| Latency: RTSS Async 25 ms vs VRR alone 20 ms; Front Edge Sync and Special K Normal add more; Special K low-latency mode is near Async | OSRTT end-to-end tester, RX 7900 XTX | video 256 |
| RTSS Reflex mode | "One of the fastest" in video 256; falls back to Async on AMD in video 241 | **disagree** |
| In-game limiter | Best latency, worst pacing: ±10 Hz swings at a 120 cap on 144 Hz (video 253); uneven 1% lows (video 260) | videos 253, 260 |
| AMD FRTC | Held 1-2 Hz but latency "as heavy as V-Sync" (video 253) | video 253 |
| Radeon Chill | Same latency with V-Sync on or off | video 256 |
| V-Sync | Almost free below the maximum refresh, about 3x the latency at it (video 256); 180 ms at 30 Hz (video 253). On a fixed 60 Hz screen V-Sync is "twice as smooth" as no sync, a locked 60 needs about 75 FPS of headroom, and 50 FPS is "a disaster" (video 243) | videos 243, 253, 256 |
| Competitive games | No cap below the GPU limit; cap only in single-player (videos 245, 250); a faster GPU lowers latency (video 45) | videos 45, 245, 250 |
| Framepacer (paid, early access on Steam) | Feels "almost identical" to RTSS Front Edge Sync and held VRR refresh within about 1 FPS where an in-game 60 cap was "quite unstable"; no ms spoken; Radeon support not stated | video 249 |
| Without VRR | Cap at an integer fraction of refresh: 120/60/40/30 on 120 Hz, 72 or 36 on 144 Hz | video 249 |
| 30 or 40 FPS games | RTSS Front Edge Sync, VRR on, highest refresh mode, controller; 40 FPS is "night and day" over 30 | video 257 |

- Stutter checklist: watch the GPU hotspot, not the edge (60°C edge can be 100°C hotspot, and a repaste fixed a 100°C hotspot), confirm the GPU runs at x16, plug the mouse and keyboard into USB 2.0, and expect VRR stutter with two monitors connected (videos 252, 257). In a 40°C room the hotspot check matters more (inference).
- Fixed refresh without VRR: latency per click at 60 FPS spread from 1 to 33 ms; VRR made it consistent (video 256).

**Monitor (still not picked):** FreeSync with LFC, so 30 FPS shows as 60 or 90 Hz (videos 243, 255, 257); 144 Hz or more so a 120 FPS cap sits inside the range (video 255); check reviews for VRR flicker, common even on high-end monitors (video 243). FreeSync Premium includes LFC (general knowledge). Video 45 still sets 240 Hz as the esports floor.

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
