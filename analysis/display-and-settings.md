# Latency, frame pacing, VRR and monitor

How to run a build (limiters, VRR, V-Sync), how to read 1% lows across notes, and the monitor candidates.
No build part is picked here: the builds are PC only.

## Decision

- **Reading the notes:** compare 1% lows only inside one reviewer's chart, never across channels or tools (videos 254, 259).
- **Settings for a Radeon and FreeSync build:** FreeSync on, one limiter, FPS capped a few frames under the maximum refresh (videos 254, 255, 256); no cap below the GPU limit in competitive games (videos 245, 250).
- **Monitor:** not picked. Needs FreeSync with LFC and 144 Hz or more (videos 243, 255); 240 Hz is the esports floor (video 45). Candidates below have no measured VRR data.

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
- Still unmeasured for any candidate: VRR range, LFC and VRR flicker (videos 243, 255), and OLED behaviour in a 40°C room.
