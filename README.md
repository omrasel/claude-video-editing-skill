# Video Editing for YouTube — Claude Skill

A Claude skill that edits and builds YouTube videos end to end: slideshow
story videos, talking-head cleanup, synced subtitles, vertical Shorts,
motion titles, thumbnails and upload packs.

Built around local **ffmpeg + Whisper**, with a reference map of ten
open-source video repos (Ghost Editor, FFmpeg Skill, Claude Shorts,
MotionClone, Motion Skills, yt-dlp, Whisper, Awesome Claude Video Skills,
Three.js Skills, HyperFrames) — what each one does, its licence, and when
it is worth adding. Most of those tools need Claude Code (paid plan); the
core workflow in this skill works without them.

## Install in Claude

1. Download `video-editing-youtube.zip` from this repo.
2. In Claude, go to **Customize → Skills** and upload the zip.
3. Ask Claude to make or edit a video; the skill triggers automatically.

## What's inside

- `video-editing-youtube/SKILL.md` — the workflow Claude follows
- `video-editing-youtube/references/repos.md` — the ten-repo map
- `video-editing-youtube/references/shorts-rubric.md` — Shorts scoring
- `video-editing-youtube/scripts/qc_check.py` — probe + loudness QC report
- `video-editing-youtube/scripts/srt_shift.py` — constant subtitle offset fix

## Extra features beyond the repos

Hook check for the first 3 seconds, silence map before cutting, thumbnail
A/B variants, batch render manifest, loudness/QC report on every output,
and a complete upload pack (titles, description with credits, tags,
pinned comment) delivered with each video.

## Rules baked in

Only your own or properly licensed media; music credits kept in the
description; no facial depiction of the Prophet ﷺ or the Companions in
Islamic-history videos; generated images never presented as real photos;
no passwords/OTPs for any tool.

## Licence

MIT — see `LICENSE`. Referenced repos keep their own licences; check each
repo before installing it. MotionClone has no declared licence (research
code, testing only).
