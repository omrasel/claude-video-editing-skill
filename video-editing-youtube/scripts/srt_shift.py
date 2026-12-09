#!/usr/bin/env python3
"""Shift all timestamps in an .srt file by a constant offset (seconds).

Usage: python3 srt_shift.py in.srt out.srt +0.35
Use for constant subtitle drift; re-sync properly if drift grows over time.
"""
import re
import sys

TS = re.compile(r"(\d+):(\d+):(\d+),(\d+)")


def shift(match, offset):
    h, m, s, ms = (int(match.group(i)) for i in range(1, 5))
    total = max(0.0, h * 3600 + m * 60 + s + ms / 1000 + offset)
    h, rem = divmod(total, 3600)
    m, rem = divmod(rem, 60)
    s, ms = int(rem), int(round((rem - int(rem)) * 1000))
    return f"{int(h):02d}:{int(m):02d}:{s:02d},{ms:03d}"


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    src, dst, offset = sys.argv[1], sys.argv[2], float(sys.argv[3])
    text = open(src, encoding="utf-8").read()
    open(dst, "w", encoding="utf-8").write(TS.sub(lambda m: shift(m, offset), text))
    print(f"Shifted {src} by {offset:+.2f}s -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
