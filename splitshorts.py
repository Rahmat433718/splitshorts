#!/usr/bin/env python3
"""SplitShorts: make split-screen vertical videos (1080x1920) with ffmpeg.

Top panel: main/story video. Bottom panel: a second clip looped muted.
Audio comes from the top video.
"""
import argparse, shutil, subprocess, sys

def main():
    p = argparse.ArgumentParser(description="Create a split-screen vertical video.")
    p.add_argument("top", help="Main (top) video file; its audio is kept")
    p.add_argument("bottom", help="Bottom video file; looped and muted")
    p.add_argument("-o", "--output", default="split-output.mp4")
    p.add_argument("--top-height", type=int, default=1090, help="Top panel height (default 1090)")
    p.add_argument("--divider", type=int, default=26, help="Divider height in px (default 26)")
    p.add_argument("--crf", type=int, default=20, help="x264 quality, lower is better (default 20)")
    p.add_argument("--preset", default="veryfast")
    a = p.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found. Install it first: https://ffmpeg.org/download.html")
    W, H = 1080, 1920
    bot_h = H - a.top_height - a.divider
    if bot_h <= 0:
        sys.exit("top-height + divider must be less than 1920")
    fc = (f"[0:v]scale={W}:{a.top_height}:force_original_aspect_ratio=increase,"
          f"crop={W}:{a.top_height},setsar=1[top];"
          f"[1:v]scale={W}:{bot_h}:force_original_aspect_ratio=increase,"
          f"crop={W}:{bot_h},setsar=1[bot];"
          f"color=black:s={W}x{a.divider}[div];"
          f"[top][div][bot]vstack=inputs=3,fps=30[v]")
    cmd = ["ffmpeg","-y","-i",a.top,"-stream_loop","-1","-i",a.bottom,
           "-filter_complex",fc,"-map","[v]","-map","0:a",
           "-c:v","libx264","-preset",a.preset,"-crf",str(a.crf),
           "-c:a","aac","-shortest","-movflags","+faststart",a.output]
    print("Running:", " ".join(cmd))
    raise SystemExit(subprocess.call(cmd))

if __name__ == "__main__":
    main()
