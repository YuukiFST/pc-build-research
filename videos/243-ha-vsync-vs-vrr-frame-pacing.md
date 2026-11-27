# 243 · Hardware Accent: V-Sync vs VRR, how to see and measure frame pacing

- **Channel:** Hardware Accent
- **Title:** VSync vs VRR: How to See and Measure Frame Pacing
- **URL:** https://www.youtube.com/watch?v=kMaBmdOm_Dw
- **Date:** 2026-10-23 (15 min)
- **Transcript:** `sources/transcripts/20261023_vsync-vs-vrr-how-to-see-and-measure-frame-pacing_kMaBmdOm_Dw/`
- **Captions:** `en` per the transcript header. "staters"/"twitches" are stutters; "Intel Present monitor"/"Intel Present Mon" is Intel PresentMon; "front edge sync" is RTSS Front Edge Sync. Two cap values are garbled (see the VRR table).
- **Sponsor:** none spoken.
- Related: VRR notes from the same channel, videos 245 (VRR swinging under a limiter), 255 (VRR basics) and 256 (limiter latency); VRR notes 244 and 251.

## Test setup

| Item | Value |
|---|---|
| Reference | Digital Foundry video on PS5 VRR stutter (link in his description): smooth camera pan with a controller, standing still |
| Game | not named |
| Resolution | 4K ("doesn't matter") |
| Display | fixed 60 Hz for the V-Sync part; 120 Hz with VRR for the VRR part |
| Overlay | MSI Afterburner/RTSS with Intel PresentMon data added to the RTSS overlay (his config, shared on his Discord) |
| Limiter | RTSS Front Edge Sync (settings shown on screen only) |
| Latency readout | PresentMon display latency, which he says is only part of click-to-photon latency |

- Method: stand in one place and pan the camera smoothly with a controller, so shader compilation and streaming stutter do not interfere. He thinks a mouse cannot pan smoothly enough.

## PS5 VRR (from the Digital Foundry clip, as he recalls it)

| Item | Value |
|---|---|
| Stutter sign | the refresh readout jumps to 120 Hz for a moment |
| VRR turns off below | 48 FPS (he also says "below 40" once; he is unsure) |
| LFC on PS5 | none, as far as he knows |
| 40 FPS mode | needs a 120 Hz display; not offered on 60 Hz (120 / 40 = 3 refreshes per frame) |
| Status | he believes the PS5 issue is now fixed |

- On PC with LFC, 30 FPS stays in the VRR range at 60 Hz or 90 Hz (a multiplier).

## Fixed 60 Hz: no sync vs V-Sync

| Setting | FPS | Result |
|---|---|---|
| V-Sync off, VRR off | a little over 60 | tearing, uneven, "terrible"; frame-time graph looks fairly even |
| V-Sync on | 60, 1% low "so-so" | "twice as smooth"; high latency (triple buffering) |
| V-Sync on, capped at 59 | 59 | one frame shown twice every second, a visible twitch every second; latency "significantly less" (no triple buffering) |
| V-Sync on, capped at 50 | 50 | "a disaster"; PresentMon display graph looks like a comb |
| V-Sync on with dips to about 55 | about 55 | "awful", "like losing half your FPS" |
| Headroom to hold a locked 60 | about 75 FPS capability | needed so it never drops |

- Only PresentMon (built in, or added to RTSS) shows the displayed-frame pattern; most tools do not. With V-Sync on, the tool also knows how the monitor behaves.
- Latency values are on screen only.

## VRR on (120 Hz)

| Setting | FPS | Result |
|---|---|---|
| VRR, cap a little under max refresh | captioned "217", then "116" | VRR stays engaged with margin, no V-Sync needed; whether "217" means 117 is not clear |
| GPU fully loaded | 65-69 | latency higher (value on screen only) |
| Cap at 64 (Front Edge Sync) | 64 | "much, much less lag" |
| Uncapped-ish | a little over 100 | then "cap it at 200" (captioned; likely a garbled value, not confirmed) |
| 100 FPS | 100 | "incredibly smooth" |
| 90 FPS | 90 | his fallback if the PC cannot hold 100 |

- YouTube caps at 60 FPS, so the VRR smoothness does not show in the video.
- He also uses this PresentMon overlay to check that frame generation works properly; he is not a fan of frame generation.

## Creator's conclusions

- V-Sync works only when FPS equals refresh and never dips, which wastes headroom (about 75 FPS of capability for a 60 lock) and adds latency.
- VRR lets any FPS inside the range look smooth; cap a little below max refresh so VRR stays on.
- A capped FPS lowers latency versus a GPU-bound uncapped run.
- A monitor without VRR is "practically useless" to him; VRR flicker that cannot be fixed is common, even on high-end monitors.
- Test pacing yourself with Digital Foundry's smooth-pan method plus PresentMon's displayed-frame graph; he finds PresentMon's 1% low "the most representative".

## Relevance to the build

- Settings for the Radeon + FreeSync build: FreeSync on, V-Sync off, cap a few FPS below max refresh with RTSS Front Edge Sync (exact cap values are garbled here; video 255 and 256 give clearer caps and latency).
- Monitor requirement: VRR (FreeSync) with LFC, checked for VRR flicker in reviews before buying. LFC keeps low FPS in range (he describes 30 FPS shown at 60 or 90 Hz). Without VRR, 60 Hz V-Sync needs about 75 FPS of headroom.
- Reading 1% lows: PresentMon's displayed-frame data is the measure he trusts; fits videos 253 and 254, where the late (display-side) tools show what V-Sync users see.
- No GPU or monitor model is named, and no latency number is spoken.
