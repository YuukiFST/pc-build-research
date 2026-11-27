# Videos waiting for a transcript

These videos were sent by the user but have no transcript yet, so no note (or only a partial one) exists.
Each has a reserved note number; write the note once the transcript downloads, then remove its row here and its line in the analysis Open items.

| # | Video ID | Channel | Date | Title | Status |
|---|---|---|---|---|---|

## What was tried (2026-11-27)

- 2026-11-27: the user pasted YouTube's transcript-panel text for videos 03, 35, 155, 196, 242, 244, 246-248, 251 and 261; their notes are written and their rows removed. A retry of `--lang en` for 03 and 35 the same day still hit HTTP 429. The same day the panel script (`scripts/yt_panel_transcript.py`) re-read all eleven; its text replaced the pasted files and matches them except for the end-screen cues.
- 2026-11-27: `scripts/yt_panel_transcript.py` read video 308 from the transcript panel while the download still returned 429; no video is pending now.
- Default language: `no-captions` (these videos declare no language).
- `--lang en`: `HTTP Error 429: Too Many Requests`, three rounds with 20-180 s pauses; other videos in the same rounds downloaded, so the captions exist.
- Chrome cookies (`YT_DLP_COOKIES_FROM_BROWSER=chrome`): `Failed to decrypt with DPAPI` (yt-dlp issue 10927, Chrome's app-bound encryption).
- Brave cookies (`YT_DLP_COOKIES_FROM_BROWSER=brave`): `Could not copy Chrome cookie database` (yt-dlp issue 7271) because Brave was open; the user's YouTube login was in a private window, which keeps no cookies on disk.

## How to retry

First choice, the transcript panel (works during a 429):

```bash
python scripts/yt_panel_transcript.py https://www.youtube.com/watch?v=<id>
```

The caption download:

```bash
python3 ~/.claude/skills/youtube-transcript/scripts/yt_transcript.py https://www.youtube.com/watch?v=<id> --lang en --out sources/transcripts
```

- Wait a few hours after a 429 and run one video at a time.
- With cookies: log into YouTube in a normal (not private) Brave window, close Brave fully, and set `YT_DLP_COOKIES_FROM_BROWSER=brave`; or export a `cookies.txt` for youtube.com and set `YT_DLP_COOKIES=<path>`, then delete the file.
- Or paste the transcript from YouTube's "Show transcript" panel, save it to a file and run `python scripts/yt_panel_transcript.py <id> --from-file <file>`.
