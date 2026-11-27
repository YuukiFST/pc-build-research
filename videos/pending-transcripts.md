# Videos waiting for a transcript

These videos were sent by the user but have no transcript yet, so no note (or only a partial one) exists.
Each has a reserved note number; write the note once the transcript downloads, then remove its row here and its line in the analysis Open items.

| # | Video ID | Channel | Date | Title | Status |
|---|---|---|---|---|---|
| 308 | `3uG1hGXh5xU` | Linus Tech Tips | 2026-04-08 | Please Stop Buying the Wrong SSD | No note; found on a trusted channel for the SSD open item (DRAM against HMB). `no-captions` without a language, and `--lang en` hit `HTTP Error 429: Too Many Requests` twice on 2026-11-27 |

## What was tried (2026-11-27)

- 2026-11-27: the user pasted YouTube's transcript-panel text for videos 03, 35, 155, 196, 242, 244, 246-248, 251 and 261; their notes are written and their rows removed. A retry of `--lang en` for 03 and 35 the same day still hit HTTP 429.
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
