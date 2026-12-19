# SplitShorts

Make split-screen vertical videos (1080x1920) for TikTok, YouTube Shorts and Reels with one command.

The main video goes on top, a second clip loops muted at the bottom, separated by a thin divider. Audio comes from the main video. This is the layout many story/reaction channels use.

## Requirements

- Python 3
- [ffmpeg](https://ffmpeg.org/download.html) on your PATH

## Usage

```bash
python3 splitshorts.py story.mp4 reaction.mp4 -o output.mp4
```

Options:

| Flag | Default | Meaning |
|---|---|---|
| `-o, --output` | `split-output.mp4` | Output file |
| `--top-height` | `1090` | Height of the top panel in pixels |
| `--divider` | `26` | Divider height in pixels |
| `--crf` | `20` | Video quality (lower = better, bigger file) |
| `--preset` | `veryfast` | x264 encoding preset |

## Example

```bash
python3 splitshorts.py my-story.mp4 gameplay.mp4 -o short.mp4 --top-height 1150
```

Output is always 1080x1920, 30fps, H.264 + AAC, ready to upload.

## License

MIT

## Demo

![SplitShorts demo](demo.gif)
