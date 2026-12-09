---
name: video-editing-youtube
description: Edit and build YouTube videos end to end — slideshow story videos, talking-head cleanup, subtitles, Shorts, motion titles, thumbnails and upload packs — using ffmpeg, Whisper and optional Claude Code video tools. Use when the user asks to make, edit, caption, cut, reframe or package a video for YouTube, Shorts or Reels.
---

# Video Editing for YouTube

Build the finished video, not just a plan. Work locally with ffmpeg first; add
specialist tools only when they clearly improve the result. Never claim a step
is done until the output file has been probed and frames have been checked.

## Choose the route

1. **Slideshow story video** (stills + narration): one still per scene, slow
   Ken Burns zoom alternating direction, crossfades, narration timed per scene.
2. **Talking-head video**: remove silences and failed takes, keep the best take
   of each line, add captions and a clean title. See `references/repos.md`
   (Ghost Editor) when Claude Code is available.
3. **Long video to Shorts**: score self-contained moments with the rubric in
   `references/shorts-rubric.md`; cut 1080x1920, large animated captions,
   under 60 seconds. Never stretch a weak moment into a Short.
4. **Motion/title video**: animated titles, lower thirds and simple motion
   graphics as code (HyperFrames / Motion Skills) when available; otherwise
   ffmpeg drawtext/zoompan titles.

## Default output spec

- Long video: 1920x1080, 30fps, H.264 + AAC, narration loudness-normalised
  (target about -14 LUFS integrated for YouTube).
- Shorts/Reels: 1080x1920, 30fps, captions inside the safe area.
- Thumbnail: 1280x720, readable at small size, one idea, 3-5 words maximum.
- Keep a build script beside the assets so one change (new narration, swapped
  scene, re-synced subtitles) rebuilds the whole video in one run.

## Subtitles and captions

- Transcribe the final narration audio (Whisper or equivalent), never time
  subtitles from the script alone.
- Burn subtitles into the video and also save the synced `.srt`.
- Spot-check subtitle sync at the start, middle and end; drift shows at the
  end first. Use `scripts/srt_shift.py` for constant offset fixes.
- Caption style: short lines, high contrast, no more than two lines on screen.

## Extra features

- **Silence map**: list long silences before cutting so pauses that carry
  meaning are kept.
- **Hook check**: the first 3 seconds must state or show the payoff; if not,
  propose a stronger opening line or frame.
- **Thumbnail A/B**: prepare two thumbnail variants (different face/object and
  different 3-word text) and say which one to test first.
- **Upload pack**: title options, description (with every music/media credit),
  tags, pinned-comment draft and end-screen suggestion, delivered with the video.
- **Batch queue**: when several videos share a format, render them from one
  manifest (scene list, narration, music, thumbnail text) instead of one-off
  commands.
- **Loudness + QC report**: run `scripts/qc_check.py` on every output and
  report duration, resolution, fps, audio stream and loudness before delivery.

## Tools and repos

`references/repos.md` maps ten open-source video repos (Ghost Editor, FFmpeg
Skill, Claude Shorts, MotionClone, Motion Skills, yt-dlp, Whisper, Awesome
Claude Video Skills, Three.js Skills, HyperFrames) to the job each one does,
with install notes, licences and safety warnings. Most need Claude Code
(paid plan); on a free plan, use the ffmpeg/Whisper route in this skill.
Do not copy code from a repo whose licence does not allow it — link and
reference instead. MotionClone is research code with no declared licence:
testing only, not commercial use.

## Content and safety rules

- Use only the user's own or properly licensed media. Download tools (yt-dlp)
  are for the user's own uploads and licensed references, not for reusing
  other creators' videos.
- Islamic-history videos: no facial depiction of the Prophet ﷺ or the
  Companions — silhouettes, back views, hands and places only. Frame-check
  every still and clip; a clip that turns to a face partway through is not
  usable as-is.
- Never present a generated image as a real photo of a real person or place.
- Music: record track, artist, licence and the exact credit line in the upload
  pack, and keep that credit in the YouTube description.
- Never ask for or accept passwords, OTPs or banking details for any tool.

## Verify before delivery

- Probe the finished file and extract frames from start, middle and end.
- Check the opening seconds: title, first subtitle, audio level.
- Confirm thumbnail size and readability.
- Deliver video + thumbnail + upload pack together, and say plainly what is
  still draft (for example draft narration that needs replacing).
