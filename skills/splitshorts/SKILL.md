---
name: splitshorts
description: Make split-screen vertical videos (1080x1920) for TikTok, YouTube Shorts and Reels. Use when the user wants a story video on top with a looping muted clip below, or asks for split-screen / Hollowsbar-style layout.
---

# SplitShorts

Create a split-screen vertical video with one command. Audio comes from the top video; the bottom clip loops muted under a thin divider.

## Usage

```bash
python3 splitshorts.py story.mp4 reaction.mp4 -o output.mp4
```

Options: `--top-height 1090` (top panel height), `--divider 26`, `--crf 20`, `--preset veryfast`.

Requires Python 3 and ffmpeg on PATH. Output is 1080x1920, 30fps, H.264 + AAC.
