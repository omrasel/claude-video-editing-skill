#!/usr/bin/env python3
"""QC check for a finished video: probe streams and measure loudness.

Usage: python3 qc_check.py VIDEO.mp4
Requires ffprobe and ffmpeg on PATH. Prints a short report; exit 1 on problems.
"""
import json
import re
import subprocess
import sys


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", path],
        capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def loudness(path):
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af", "loudnorm=print_format=json",
         "-f", "null", "-"],
        capture_output=True, text=True)
    m = re.search(r'\{\s*"input_i".*?\}', out.stderr, re.S)
    return json.loads(m.group(0)) if m else {}


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    path = sys.argv[1]
    info = probe(path)
    fmt = info.get("format", {})
    streams = info.get("streams", [])
    video = next((s for s in streams if s["codec_type"] == "video"), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    problems = []
    print(f"File: {path}")
    print(f"Duration: {float(fmt.get('duration', 0)):.1f}s")
    if video:
        fps = eval(video.get("avg_frame_rate", "0/1")) if "/" in video.get("avg_frame_rate", "") else 0
        print(f"Video: {video['codec_name']} {video['width']}x{video['height']} {fps:.0f}fps")
    else:
        problems.append("no video stream")
    if audio:
        print(f"Audio: {audio['codec_name']} {audio.get('sample_rate')}Hz")
        loud = loudness(path)
        if loud:
            print(f"Loudness: {loud.get('input_i')} LUFS integrated, "
                  f"true peak {loud.get('input_tp')} dBTP (YouTube target ~-14 LUFS)")
    else:
        problems.append("no audio stream")
    for p in problems:
        print(f"PROBLEM: {p}")
    print("QC: " + ("FAIL" if problems else "PASS"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
