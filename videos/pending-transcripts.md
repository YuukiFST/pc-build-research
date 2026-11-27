# Videos waiting for a transcript

These videos were sent by the user but have no transcript yet, so no note (or only a partial one) exists.
Each has a reserved note number; write the note once the transcript downloads, then remove its row here and its line in the analysis Open items.

| # | Video ID | Channel | Date | Title | Status |
|---|---|---|---|---|---|
| 03 | `PGd7VKud2h0` | Hardware Unboxed | 2026-11-17 | 5800X3D vs. 9800X3D, The "Real-World" Gaming Difference Benchmarked | Note exists from pasted text; official transcript pending |
| 35 | `T-FbG2oW0JA` | Ancient Gameplays | 2026-07-16 | R7 5700X3D vs R7 7700X3D vs Core U5 250K - Productivity & Gaming Benchmarks (1080P & 1440P) | Note exists from pasted text; official transcript pending |
| 155 | `Grq-yoIzRNA` | Ancient Gameplays | not fetched | RX 7800 XT vs RTX 5070 vs RX 9070 | No note |
| 196 | `82bO2SCuvdk` | Hardware Unboxed | 2026-11-26 | Top 5 Best GPUs, November 2026 | No note |
| 242 | `LhjloQ-ORnE` | Hardware Accent | 2026-11-10 | Are We Testing PC Gaming Performance Wrong? | No note |
| 244 | `kfCP0ANSkj8` | Hardware Accent | 2026-10-11 | G-Sync & FreeSync: The Problems Nobody Talks About | No note |
| 246 | `yyvq7Oc6uhQ` | Hardware Accent | 2026-09-27 | Should You Limit Your FPS? Real Latency Testing | No note |
| 247 | `GilGUPfVg8I` | Hardware Accent | 2026-09-02 | Same FPS, Different Smoothness: FPS Limiters Tested | No note |
| 248 | `pKGG9L2apvM` | Hardware Accent | 2026-08-25 | Framepacer vs RTSS vs AMD: Ultimate Frame Pacing & VRR Stability Test | No note |
| 251 | `P61t2kQVkj4` | Hardware Accent | 2026-08-12 | The Problem With VRR Nobody Talks About | No note |
| 261 | `WN00S1KErfA` | Ancient Gameplays | 2026-11-25 | Hardware Accelerated GPU Scheduling ON vs OFF - RX 7000 & 9000 Benchmarks | No note; `--lang en` hit HTTP 429 on 2026-11-27 |
| 308 | `3uG1hGXh5xU` | Linus Tech Tips | 2026-04-08 | Please Stop Buying the Wrong SSD | No note; found on a trusted channel for the SSD open item (DRAM against HMB). `no-captions` without a language, and `--lang en` hit `HTTP Error 429: Too Many Requests` twice on 2026-11-27 |

## What was tried (2026-11-27)

- Default language: `no-captions` (these videos declare no language).
- `--lang en`: `HTTP Error 429: Too Many Requests`, three rounds with 20-180 s pauses; other videos in the same rounds downloaded, so the captions exist.
- Chrome cookies (`YT_DLP_COOKIES_FROM_BROWSER=chrome`): `Failed to decrypt with DPAPI` (yt-dlp issue 10927, Chrome's app-bound encryption).
- Brave cookies (`YT_DLP_COOKIES_FROM_BROWSER=brave`): `Could not copy Chrome cookie database` (yt-dlp issue 7271) because Brave was open; the user's YouTube login was in a private window, which keeps no cookies on disk.

## How to retry

```bash
python3 ~/.claude/skills/youtube-transcript/scripts/yt_transcript.py https://www.youtube.com/watch?v=<id> --lang en --out sources/transcripts
```

- Wait a few hours after a 429 and run one video at a time.
- With cookies: log into YouTube in a normal (not private) Brave window, close Brave fully, and set `YT_DLP_COOKIES_FROM_BROWSER=brave`; or export a `cookies.txt` for youtube.com and set `YT_DLP_COOKIES=<path>`, then delete the file.
- Or paste the transcript from YouTube's "Show transcript" panel.
